import asyncio
import json
import logging
import os
import socket
import struct
import threading
import time
import uuid
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Any, Callable, Dict, List, Optional, Tuple, TypeVar

from sqlalchemy import desc
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from backend.app.core.database import SessionLocal, sanitize_db_error
from backend.app.models.iot import IotComandoAlerta, IotDispositivo, IotTelemetria
from backend.app.models.veiculo import Veiculo
from backend.app.schemas.iot import (
    AlertaComandoOut,
    ComandoRemotoIn,
    DispositivoIotOut,
    IotStatusOut,
    TelemetriaItemOut,
    TelemetriaPayloadIn,
)

try:
    import paho.mqtt.client as paho_mqtt
except ImportError:
    paho_mqtt = None

logger = logging.getLogger(__name__)

T = TypeVar("T")

_ACTION_DEVICE_STATES: Dict[str, Dict[str, bool]] = {
    "BLOQUEAR_IGNICAO": {"ignicao_bloqueada": True},
    "LIBERAR_IGNICAO": {"ignicao_bloqueada": False},
    "ATIVAR_BUZZER": {"buzzer_ativo": True},
    "DESATIVAR_BUZZER": {"buzzer_ativo": False},
}


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def _is_truthy_env(name: str) -> bool:
    return os.getenv(name, "").strip().lower() in ("1", "true", "yes")


def _encode_remaining_length(length: int) -> bytes:
    encoded = bytearray()
    while True:
        digit = length % 128
        length //= 128
        if length > 0:
            digit |= 0x80
        encoded.append(digit)
        if length == 0:
            break
    return bytes(encoded)


def _encode_utf8(value: str) -> bytes:
    raw = value.encode("utf-8")
    return struct.pack("!H", len(raw)) + raw


def _recv_exact(sock: socket.socket, size: int) -> Optional[bytes]:
    chunks = bytearray()
    while len(chunks) < size:
        data = sock.recv(size - len(chunks))
        if not data:
            return None
        chunks.extend(data)
    return bytes(chunks)


def _read_packet(sock: socket.socket) -> Optional[Tuple[int, int, bytes]]:
    first = sock.recv(1)
    if not first:
        return None
    header_byte = first[0]
    packet_type = (header_byte >> 4) & 0x0F
    flags = header_byte & 0x0F

    multiplier = 1
    remaining_length = 0
    for _ in range(4):
        nxt = sock.recv(1)
        if not nxt:
            return None
        encoded_byte = nxt[0]
        remaining_length += (encoded_byte & 127) * multiplier
        if (encoded_byte & 128) == 0:
            break
        multiplier *= 128

    payload = _recv_exact(sock, remaining_length) if remaining_length > 0 else b""
    if payload is None:
        return None
    return packet_type, flags, payload


class _StdlibMqttClient:
    """Cliente MQTT 3.1.1 puro em stdlib socket para operação sem dependências externas."""

    def __init__(
        self,
        client_id: str,
        on_message: Callable[[str, bytes], None],
        keepalive: int = 30,
    ) -> None:
        self._client_id = client_id
        self._on_message = on_message
        self._keepalive = keepalive
        self._sock: Optional[socket.socket] = None
        self._send_lock = threading.Lock()
        self._packet_id = 0
        self.connected = False

    def _next_packet_id(self) -> int:
        self._packet_id = (self._packet_id % 65535) + 1
        return self._packet_id

    def _send_packet(self, packet_type: int, flags: int, body: bytes) -> None:
        header = bytes([((packet_type & 0x0F) << 4) | (flags & 0x0F)])
        frame = header + _encode_remaining_length(len(body)) + body
        with self._send_lock:
            if not self._sock:
                raise OSError("MQTT socket is not connected")
            self._sock.sendall(frame)

    def connect(self, host: str, port: int, timeout: float = 2.5) -> None:
        sock = socket.create_connection((host, port), timeout=timeout)
        sock.settimeout(timeout)
        self._sock = sock

        var_header = _encode_utf8("MQTT") + bytes([0x04, 0x02]) + struct.pack("!H", self._keepalive)
        payload = _encode_utf8(self._client_id)
        self._send_packet(1, 0, var_header + payload)

        packet = _read_packet(sock)
        if not packet or packet[0] != 2 or len(packet[2]) < 2 or packet[2][1] != 0:
            raise ConnectionError("MQTT CONNACK rejected or invalid")

        sock.settimeout(1.0)
        self.connected = True

    def subscribe(self, topics: List[str], qos: int = 0) -> None:
        packet_id = self._next_packet_id()
        body = bytearray(struct.pack("!H", packet_id))
        for topic in topics:
            body.extend(_encode_utf8(topic))
            body.append(qos)
        self._send_packet(8, 0x02, bytes(body))

    def publish(self, topic: str, payload: bytes, qos: int = 0, retain: bool = False) -> bool:
        if not self.connected or not self._sock:
            return False
        try:
            flags = (qos << 1) | (1 if retain else 0)
            body = bytearray(_encode_utf8(topic))
            if qos > 0:
                body.extend(struct.pack("!H", self._next_packet_id()))
            body.extend(payload)
            self._send_packet(3, flags, bytes(body))
            return True
        except OSError:
            self.connected = False
            return False

    def loop_until_stop(self, stop_event: threading.Event) -> None:
        last_activity = time.monotonic()
        ping_interval = max(5.0, self._keepalive * 0.6)

        while not stop_event.is_set() and self.connected and self._sock:
            try:
                packet = _read_packet(self._sock)
                if packet is None:
                    break
                last_activity = time.monotonic()
                packet_type, flags, body = packet
                if packet_type == 3:
                    self._handle_publish(flags, body)
            except socket.timeout:
                if time.monotonic() - last_activity >= ping_interval:
                    try:
                        self._send_packet(12, 0, b"")
                        last_activity = time.monotonic()
                    except OSError:
                        break
            except OSError:
                break

        self.connected = False

    def _handle_publish(self, flags: int, body: bytes) -> None:
        if len(body) < 2:
            return
        topic_len = struct.unpack("!H", body[:2])[0]
        idx = 2 + topic_len
        if idx > len(body):
            return
        topic = body[2:idx].decode("utf-8", errors="replace")
        qos = (flags >> 1) & 0x03
        if qos > 0:
            if idx + 2 > len(body):
                return
            packet_id = struct.unpack("!H", body[idx : idx + 2])[0]
            idx += 2
            if qos == 1:
                try:
                    self._send_packet(4, 0, struct.pack("!H", packet_id))
                except OSError:
                    pass
        payload = body[idx:]
        self._on_message(topic, payload)

    def disconnect(self) -> None:
        self.connected = False
        sock = self._sock
        self._sock = None
        if not sock:
            return
        try:
            with self._send_lock:
                sock.sendall(b"\xe0\x00")
        except OSError:
            pass
        try:
            sock.close()
        except OSError:
            pass


def _evaluate_alert_rules(payload: TelemetriaPayloadIn) -> List[Dict[str, Any]]:
    alerts: List[Dict[str, Any]] = []
    if payload.velocidade_kmh > 110:
        alerts.append(
            {
                "categoria": "EXCESSO_VELOCIDADE",
                "severidade": "CRITICO",
                "mensagem": f"Excesso de velocidade detectado: {payload.velocidade_kmh:.1f} km/h (limite 110 km/h).",
                "payload": {"velocidade_kmh": payload.velocidade_kmh, "limite_kmh": 110},
            }
        )
    if payload.temperatura_c > 95:
        alerts.append(
            {
                "categoria": "SUPERAQUECIMENTO",
                "severidade": "CRITICO",
                "mensagem": f"Superaquecimento detectado: {payload.temperatura_c:.1f} °C (limite 95 °C).",
                "payload": {"temperatura_c": payload.temperatura_c, "limite_c": 95},
            }
        )
    if payload.distancia_obstaculo_cm is not None and payload.distancia_obstaculo_cm < 25:
        alerts.append(
            {
                "categoria": "PROXIMIDADE_CRITICA",
                "severidade": "ALERTA",
                "mensagem": f"Obstáculo em proximidade crítica: {payload.distancia_obstaculo_cm:.1f} cm.",
                "payload": {"distancia_obstaculo_cm": payload.distancia_obstaculo_cm, "limite_cm": 25},
            }
        )
    if payload.bateria_v is not None and payload.bateria_v < 11.4:
        alerts.append(
            {
                "categoria": "BATERIA_BAIXA",
                "severidade": "ALERTA",
                "mensagem": f"Tensão de bateria baixa: {payload.bateria_v:.2f} V (mínimo 11.4 V).",
                "payload": {"bateria_v": payload.bateria_v, "minimo_v": 11.4},
            }
        )
    if payload.impacto_detectado:
        alerts.append(
            {
                "categoria": "COLISAO_IMPACTO",
                "severidade": "CRITICO",
                "mensagem": "Impacto ou colisão detectado pelo sensor embarcado.",
                "payload": {"impacto_detectado": True, "velocidade_kmh": payload.velocidade_kmh},
            }
        )
    return alerts


class IotService:
    """Serviço IoT thread-safe com barramento MQTT 3.1.1 e fallback resiliente PostgreSQL -> Memória."""

    _instance: Optional["IotService"] = None
    _singleton_lock = threading.Lock()

    def __new__(cls) -> "IotService":
        with cls._singleton_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self) -> None:
        if self._initialized:
            return
        self._initialized = True

        self._lock = threading.RLock()
        self._sse_lock = threading.Lock()
        self._mqtt_lock = threading.Lock()

        self._broker_host = settings.MQTT_BROKER_HOST
        self._broker_port = settings.MQTT_BROKER_PORT
        self._topic_prefix = settings.MQTT_TOPIC_PREFIX.strip("/")
        self._client_id = settings.MQTT_CLIENT_ID
        self._mqtt_enabled = settings.MQTT_ENABLED

        self._storage_mode = "postgresql"
        self._db_retry_after = 0.0

        self._mqtt_connected = False
        self._stop_event = threading.Event()
        self._mqtt_thread: Optional[threading.Thread] = None
        self._stdlib_client: Optional[_StdlibMqttClient] = None
        self._paho_client: Optional[Any] = None

        self._sse_subscribers: List[Tuple[Optional[asyncio.AbstractEventLoop], asyncio.Queue]] = []

        self._mem_device_seq = 0
        self._mem_telemetry_seq = 0
        self._mem_event_seq = 0
        self._mem_dispositivos: Dict[str, Dict[str, Any]] = {}
        self._mem_telemetria: List[Dict[str, Any]] = []
        self._mem_eventos: List[Dict[str, Any]] = []
        self._seed_memory_data()

    def _seed_memory_data(self) -> None:
        now = _utcnow()
        seeds = [
            {
                "device_id": "esp32-vlc0a01",
                "placa": "VLC0A01",
                "firmware_versao": "1.2.0",
                "status_conexao": "online",
                "ignicao_bloqueada": False,
                "buzzer_ativo": False,
                "rssi_dbm": -58,
                "ultimo_heartbeat": now - timedelta(seconds=15),
                "velocidade_kmh": 62.4,
                "temperatura_c": 78.5,
                "umidade_pct": 48.0,
                "distancia_obstaculo_cm": 185.0,
                "bateria_v": 12.6,
            },
            {
                "device_id": "esp32-vlc0a02",
                "placa": "VLC0A02",
                "firmware_versao": "1.2.0",
                "status_conexao": "online",
                "ignicao_bloqueada": False,
                "buzzer_ativo": False,
                "rssi_dbm": -64,
                "ultimo_heartbeat": now - timedelta(seconds=35),
                "velocidade_kmh": 44.0,
                "temperatura_c": 74.2,
                "umidade_pct": 52.0,
                "distancia_obstaculo_cm": 240.0,
                "bateria_v": 12.4,
            },
            {
                "device_id": "esp32-vlc0a03",
                "placa": "VLC0A03",
                "firmware_versao": "1.1.8",
                "status_conexao": "offline",
                "ignicao_bloqueada": False,
                "buzzer_ativo": False,
                "rssi_dbm": -82,
                "ultimo_heartbeat": now - timedelta(minutes=12),
                "velocidade_kmh": 0.0,
                "temperatura_c": 36.1,
                "umidade_pct": 61.0,
                "distancia_obstaculo_cm": 320.0,
                "bateria_v": 11.9,
            },
        ]

        for idx, item in enumerate(seeds, start=1):
            self._mem_device_seq = idx
            self._mem_dispositivos[item["placa"]] = {
                "id_dispositivo": idx,
                "device_id": item["device_id"],
                "id_veiculo": None,
                "placa": item["placa"],
                "firmware_versao": item["firmware_versao"],
                "status_conexao": item["status_conexao"],
                "ignicao_bloqueada": item["ignicao_bloqueada"],
                "buzzer_ativo": item["buzzer_ativo"],
                "rssi_dbm": item["rssi_dbm"],
                "ultimo_heartbeat": item["ultimo_heartbeat"],
                "created_at": now - timedelta(hours=2),
                "updated_at": item["ultimo_heartbeat"],
            }

            self._mem_telemetry_seq = idx
            self._mem_telemetria.append(
                {
                    "id_telemetria": idx,
                    "device_id": item["device_id"],
                    "placa": item["placa"],
                    "velocidade_kmh": item["velocidade_kmh"],
                    "temperatura_c": item["temperatura_c"],
                    "umidade_pct": item["umidade_pct"],
                    "distancia_obstaculo_cm": item["distancia_obstaculo_cm"],
                    "bateria_v": item["bateria_v"],
                    "impacto_detectado": False,
                    "ignicao_bloqueada": False,
                    "buzzer_ativo": False,
                    "rssi_dbm": item["rssi_dbm"],
                    "delta_km": 0.25 if item["velocidade_kmh"] > 0 else 0.0,
                    "uptime_s": 3600 + idx * 180,
                    "recebido_em": item["ultimo_heartbeat"],
                }
            )

        self._mem_event_seq = 1
        self._mem_eventos.append(
            {
                "id_evento": 1,
                "tipo_evento": "ALERTA",
                "device_id": "esp32-vlc0a03",
                "placa": "VLC0A03",
                "categoria": "DISPOSITIVO_OFFLINE",
                "severidade": "ALERTA",
                "mensagem": "Dispositivo esp32-vlc0a03 sem heartbeat recente (offline).",
                "payload": {"status": "offline"},
                "status_execucao": "PENDENTE",
                "comando_id": None,
                "criado_em": now - timedelta(minutes=12),
                "resolvido_em": None,
            }
        )

    def _run_with_fallback(self, pg_fn: Callable[[Session], T], mem_fn: Callable[[], T]) -> T:
        now_mono = time.monotonic()
        if now_mono < self._db_retry_after:
            with self._lock:
                self._storage_mode = "memory_fallback"
                return mem_fn()

        db: Optional[Session] = None
        try:
            db = SessionLocal()
            result = pg_fn(db)
            db.commit()
            with self._lock:
                self._storage_mode = "postgresql"
            return result
        except (SQLAlchemyError, Exception) as exc:
            if db is not None:
                try:
                    db.rollback()
                except Exception:
                    pass
            logger.warning("PostgreSQL IoT indisponível (%s). Usando memory_fallback.", sanitize_db_error(exc))
            with self._lock:
                self._storage_mode = "memory_fallback"
                self._db_retry_after = time.monotonic() + 30.0
                return mem_fn()
        finally:
            if db is not None:
                try:
                    db.close()
                except Exception:
                    pass

    # ------------------------------------------------------------------
    # Ciclo de vida MQTT (Paho quando disponível, stdlib 3.1.1 fallback)
    # ------------------------------------------------------------------

    def start(self) -> None:
        if not self._mqtt_enabled or _is_truthy_env("TESTING"):
            return
        with self._mqtt_lock:
            if self._mqtt_thread and self._mqtt_thread.is_alive():
                return
            self._stop_event.clear()
            self._mqtt_thread = threading.Thread(
                target=self._mqtt_worker,
                name="sgfrotas-mqtt-listener",
                daemon=True,
            )
            self._mqtt_thread.start()

    def stop(self) -> None:
        self._stop_event.set()
        with self._mqtt_lock:
            self._mqtt_connected = False
            if self._stdlib_client is not None:
                self._stdlib_client.disconnect()
                self._stdlib_client = None
            if self._paho_client is not None:
                try:
                    self._paho_client.disconnect()
                except Exception:
                    pass
                self._paho_client = None
            thread = self._mqtt_thread
            self._mqtt_thread = None

        if thread and thread.is_alive():
            thread.join(timeout=1.5)

    def _subscription_topics(self) -> List[str]:
        return [
            f"{self._topic_prefix}/veiculos/+/telemetria",
            f"{self._topic_prefix}/veiculos/+/status",
            f"{self._topic_prefix}/veiculos/+/ack",
        ]

    def _mqtt_worker(self) -> None:
        backoff = 5.0
        while not self._stop_event.is_set():
            try:
                if paho_mqtt is not None:
                    self._run_paho_session()
                else:
                    self._run_stdlib_session()
                backoff = 5.0
            except Exception as exc:
                logger.debug("Conexão MQTT indisponível (%s).", exc)
                with self._mqtt_lock:
                    self._mqtt_connected = False

            if self._stop_event.is_set():
                break
            self._stop_event.wait(backoff)
            backoff = min(backoff * 2.0, 30.0)

    def _run_stdlib_session(self) -> None:
        client_id = f"{self._client_id}-{os.getpid()}"
        client = _StdlibMqttClient(
            client_id=client_id,
            on_message=self._handle_raw_mqtt_message,
            keepalive=30,
        )
        with self._mqtt_lock:
            self._stdlib_client = client
        try:
            client.connect(self._broker_host, self._broker_port, timeout=2.5)
            client.subscribe(self._subscription_topics(), qos=0)
            with self._mqtt_lock:
                self._mqtt_connected = True
            logger.info("MQTT (stdlib 3.1.1) conectado em %s:%s", self._broker_host, self._broker_port)
            client.loop_until_stop(self._stop_event)
        finally:
            client.disconnect()
            with self._mqtt_lock:
                self._mqtt_connected = False
                if self._stdlib_client is client:
                    self._stdlib_client = None

    def _run_paho_session(self) -> None:
        client_id = f"{self._client_id}-{os.getpid()}"
        if hasattr(paho_mqtt, "CallbackAPIVersion"):
            client = paho_mqtt.Client(
                callback_api_version=paho_mqtt.CallbackAPIVersion.VERSION2,
                client_id=client_id,
            )

            def on_connect(c, userdata, flags, reason_code, properties=None):
                ok = int(getattr(reason_code, "value", reason_code)) == 0
                with self._mqtt_lock:
                    self._mqtt_connected = ok
                if ok:
                    for topic in self._subscription_topics():
                        c.subscribe(topic, qos=0)

            def on_disconnect(c, userdata, disconnect_flags, reason_code, properties=None):
                with self._mqtt_lock:
                    self._mqtt_connected = False
        else:
            client = paho_mqtt.Client(client_id=client_id)

            def on_connect(c, userdata, flags, rc):
                with self._mqtt_lock:
                    self._mqtt_connected = rc == 0
                if rc == 0:
                    for topic in self._subscription_topics():
                        c.subscribe(topic, qos=0)

            def on_disconnect(c, userdata, rc):
                with self._mqtt_lock:
                    self._mqtt_connected = False

        def on_message(c, userdata, msg):
            self._handle_raw_mqtt_message(msg.topic, msg.payload)

        client.on_connect = on_connect
        client.on_disconnect = on_disconnect
        client.on_message = on_message

        with self._mqtt_lock:
            self._paho_client = client
        try:
            client.connect(self._broker_host, self._broker_port, keepalive=30)
            client.loop_start()
            while not self._stop_event.is_set():
                self._stop_event.wait(0.5)
        finally:
            try:
                client.loop_stop()
                client.disconnect()
            except Exception:
                pass
            with self._mqtt_lock:
                self._mqtt_connected = False
                if self._paho_client is client:
                    self._paho_client = None

    def _publish_mqtt(self, topic: str, payload: Dict[str, Any]) -> bool:
        encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        with self._mqtt_lock:
            if not self._mqtt_connected:
                return False
            if self._paho_client is not None:
                try:
                    info = self._paho_client.publish(topic, encoded, qos=0)
                    return info.rc == 0
                except Exception:
                    return False
            if self._stdlib_client is not None:
                return self._stdlib_client.publish(topic, encoded, qos=0)
        return False

    def _handle_raw_mqtt_message(self, topic: str, payload_bytes: bytes) -> None:
        try:
            expected_base = f"{self._topic_prefix}/veiculos/"
            if not topic.startswith(expected_base):
                return
            rest = topic[len(expected_base) :]
            parts = rest.split("/")
            if len(parts) != 2:
                return
            placa = parts[0].strip().upper()
            kind = parts[1].strip().lower()
            raw_text = payload_bytes.decode("utf-8", errors="replace").strip()

            if kind == "telemetria":
                data = json.loads(raw_text)
                if isinstance(data, dict):
                    data.setdefault("placa", placa)
                    data.setdefault("device_id", f"esp32-{placa.lower()}")
                    parsed = TelemetriaPayloadIn(**data)
                    self.ingest_telemetry(parsed)
            elif kind == "status":
                try:
                    data = json.loads(raw_text)
                    if not isinstance(data, dict):
                        data = {"status": str(data)}
                except ValueError:
                    data = {"status": raw_text}
                self.handle_status_message(placa, data)
            elif kind == "ack":
                data = json.loads(raw_text)
                if isinstance(data, dict):
                    self.handle_ack_message(placa, data)
        except Exception as exc:
            logger.warning("Erro ao processar mensagem MQTT no tópico %s: %s", topic, exc)

    # ------------------------------------------------------------------
    # SSE Pub/Sub
    # ------------------------------------------------------------------

    def subscribe_sse(self) -> asyncio.Queue:
        queue: asyncio.Queue = asyncio.Queue(maxsize=100)
        try:
            loop: Optional[asyncio.AbstractEventLoop] = asyncio.get_running_loop()
        except RuntimeError:
            loop = None
        with self._sse_lock:
            self._sse_subscribers.append((loop, queue))
        return queue

    def unsubscribe_sse(self, queue: asyncio.Queue) -> None:
        with self._sse_lock:
            self._sse_subscribers = [
                (loop, q) for (loop, q) in self._sse_subscribers if q is not queue
            ]

    @staticmethod
    def _enqueue_sse(queue: asyncio.Queue, event: Dict[str, Any]) -> None:
        if queue.full():
            try:
                queue.get_nowait()
            except asyncio.QueueEmpty:
                pass
        try:
            queue.put_nowait(event)
        except asyncio.QueueFull:
            pass

    def _broadcast_sse(self, event_type: str, data: Any) -> None:
        event = {"event": event_type, "data": data}
        try:
            current_loop = asyncio.get_running_loop()
        except RuntimeError:
            current_loop = None

        with self._sse_lock:
            subscribers = list(self._sse_subscribers)

        for loop, queue in subscribers:
            if loop is None or loop is current_loop:
                self._enqueue_sse(queue, event)
            else:
                try:
                    loop.call_soon_threadsafe(self._enqueue_sse, queue, event)
                except RuntimeError:
                    pass

    # ------------------------------------------------------------------
    # Operações de Domínio IoT
    # ------------------------------------------------------------------

    def _upsert_device_pg(
        self,
        db: Session,
        device_id: str,
        placa: str,
        now: datetime,
        status_conexao: str = "online",
        rssi_dbm: Optional[int] = None,
        ignicao_bloqueada: Optional[bool] = None,
        buzzer_ativo: Optional[bool] = None,
        firmware_versao: Optional[str] = None,
        update_heartbeat: bool = True,
    ) -> IotDispositivo:
        device = (
            db.query(IotDispositivo)
            .filter((IotDispositivo.device_id == device_id) | (IotDispositivo.placa == placa))
            .first()
        )
        if device is None:
            veiculo = db.query(Veiculo).filter(Veiculo.placa == placa).first()
            device = IotDispositivo(
                device_id=device_id,
                id_veiculo=veiculo.id_veiculo if veiculo else None,
                placa=placa,
                firmware_versao=firmware_versao or "1.0.0",
                status_conexao=status_conexao,
                ignicao_bloqueada=bool(ignicao_bloqueada) if ignicao_bloqueada is not None else False,
                buzzer_ativo=bool(buzzer_ativo) if buzzer_ativo is not None else False,
                rssi_dbm=rssi_dbm,
                ultimo_heartbeat=now if update_heartbeat else None,
                created_at=now,
                updated_at=now,
            )
            db.add(device)
            db.flush()
            return device

        device.device_id = device_id
        device.placa = placa
        device.status_conexao = status_conexao
        device.updated_at = now
        if update_heartbeat:
            device.ultimo_heartbeat = now
        if rssi_dbm is not None:
            device.rssi_dbm = rssi_dbm
        if ignicao_bloqueada is not None:
            device.ignicao_bloqueada = ignicao_bloqueada
        if buzzer_ativo is not None:
            device.buzzer_ativo = buzzer_ativo
        if firmware_versao is not None:
            device.firmware_versao = firmware_versao
        if device.id_veiculo is None:
            veiculo = db.query(Veiculo).filter(Veiculo.placa == placa).first()
            if veiculo:
                device.id_veiculo = veiculo.id_veiculo
        db.flush()
        return device

    def _upsert_device_mem(
        self,
        device_id: str,
        placa: str,
        now: datetime,
        status_conexao: str = "online",
        rssi_dbm: Optional[int] = None,
        ignicao_bloqueada: Optional[bool] = None,
        buzzer_ativo: Optional[bool] = None,
        firmware_versao: Optional[str] = None,
        update_heartbeat: bool = True,
    ) -> Dict[str, Any]:
        device = self._mem_dispositivos.get(placa)
        if device is None:
            self._mem_device_seq += 1
            device = {
                "id_dispositivo": self._mem_device_seq,
                "device_id": device_id,
                "id_veiculo": None,
                "placa": placa,
                "firmware_versao": firmware_versao or "1.0.0",
                "status_conexao": status_conexao,
                "ignicao_bloqueada": bool(ignicao_bloqueada) if ignicao_bloqueada is not None else False,
                "buzzer_ativo": bool(buzzer_ativo) if buzzer_ativo is not None else False,
                "rssi_dbm": rssi_dbm,
                "ultimo_heartbeat": now if update_heartbeat else None,
                "created_at": now,
                "updated_at": now,
            }
            self._mem_dispositivos[placa] = device
            return device

        device["device_id"] = device_id
        device["status_conexao"] = status_conexao
        device["updated_at"] = now
        if update_heartbeat:
            device["ultimo_heartbeat"] = now
        if rssi_dbm is not None:
            device["rssi_dbm"] = rssi_dbm
        if ignicao_bloqueada is not None:
            device["ignicao_bloqueada"] = ignicao_bloqueada
        if buzzer_ativo is not None:
            device["buzzer_ativo"] = buzzer_ativo
        if firmware_versao is not None:
            device["firmware_versao"] = firmware_versao
        return device

    def ingest_telemetry(self, payload: TelemetriaPayloadIn) -> TelemetriaItemOut:
        placa = payload.placa.strip().upper()
        device_id = payload.device_id.strip()
        now = _utcnow()
        alert_specs = _evaluate_alert_rules(payload)
        created_alerts: List[AlertaComandoOut] = []

        def pg_op(db: Session) -> TelemetriaItemOut:
            created_alerts.clear()
            self._upsert_device_pg(
                db=db,
                device_id=device_id,
                placa=placa,
                now=now,
                status_conexao="online",
                rssi_dbm=payload.rssi_dbm,
                ignicao_bloqueada=payload.ignicao_bloqueada,
                buzzer_ativo=payload.buzzer_ativo,
            )

            telemetria = IotTelemetria(
                device_id=device_id,
                placa=placa,
                velocidade_kmh=Decimal(str(payload.velocidade_kmh)),
                temperatura_c=Decimal(str(payload.temperatura_c)),
                umidade_pct=Decimal(str(payload.umidade_pct)) if payload.umidade_pct is not None else None,
                distancia_obstaculo_cm=(
                    Decimal(str(payload.distancia_obstaculo_cm))
                    if payload.distancia_obstaculo_cm is not None
                    else None
                ),
                bateria_v=Decimal(str(payload.bateria_v)) if payload.bateria_v is not None else None,
                impacto_detectado=payload.impacto_detectado,
                ignicao_bloqueada=payload.ignicao_bloqueada,
                buzzer_ativo=payload.buzzer_ativo,
                rssi_dbm=payload.rssi_dbm,
                delta_km=Decimal(str(payload.delta_km)),
                uptime_s=payload.uptime_s,
                recebido_em=now,
            )
            db.add(telemetria)

            if payload.delta_km > 0:
                veiculo = db.query(Veiculo).filter(Veiculo.placa == placa).first()
                if veiculo is not None:
                    atual = veiculo.hodometro_atual or Decimal("0.00")
                    veiculo.hodometro_atual = atual + Decimal(str(payload.delta_km))

            alert_rows: List[IotComandoAlerta] = []
            for spec in alert_specs:
                evento = IotComandoAlerta(
                    tipo_evento="ALERTA",
                    device_id=device_id,
                    placa=placa,
                    categoria=spec["categoria"],
                    severidade=spec["severidade"],
                    mensagem=spec["mensagem"],
                    payload=spec["payload"],
                    status_execucao="PENDENTE",
                    criado_em=now,
                )
                db.add(evento)
                alert_rows.append(evento)

            db.flush()
            for row in alert_rows:
                created_alerts.append(AlertaComandoOut.model_validate(row))
            return TelemetriaItemOut.model_validate(telemetria)

        def mem_op() -> TelemetriaItemOut:
            created_alerts.clear()
            self._upsert_device_mem(
                device_id=device_id,
                placa=placa,
                now=now,
                status_conexao="online",
                rssi_dbm=payload.rssi_dbm,
                ignicao_bloqueada=payload.ignicao_bloqueada,
                buzzer_ativo=payload.buzzer_ativo,
            )

            self._mem_telemetry_seq += 1
            record = {
                "id_telemetria": self._mem_telemetry_seq,
                "device_id": device_id,
                "placa": placa,
                "velocidade_kmh": payload.velocidade_kmh,
                "temperatura_c": payload.temperatura_c,
                "umidade_pct": payload.umidade_pct,
                "distancia_obstaculo_cm": payload.distancia_obstaculo_cm,
                "bateria_v": payload.bateria_v,
                "impacto_detectado": payload.impacto_detectado,
                "ignicao_bloqueada": payload.ignicao_bloqueada,
                "buzzer_ativo": payload.buzzer_ativo,
                "rssi_dbm": payload.rssi_dbm,
                "delta_km": payload.delta_km,
                "uptime_s": payload.uptime_s,
                "recebido_em": now,
            }
            self._mem_telemetria.append(record)
            if len(self._mem_telemetria) > 2000:
                self._mem_telemetria = self._mem_telemetria[-2000:]

            for spec in alert_specs:
                self._mem_event_seq += 1
                evento = {
                    "id_evento": self._mem_event_seq,
                    "tipo_evento": "ALERTA",
                    "device_id": device_id,
                    "placa": placa,
                    "categoria": spec["categoria"],
                    "severidade": spec["severidade"],
                    "mensagem": spec["mensagem"],
                    "payload": spec["payload"],
                    "status_execucao": "PENDENTE",
                    "comando_id": None,
                    "criado_em": now,
                    "resolvido_em": None,
                }
                self._mem_eventos.append(evento)
                created_alerts.append(AlertaComandoOut.model_validate(evento))

            if len(self._mem_eventos) > 1000:
                self._mem_eventos = self._mem_eventos[-1000:]

            return TelemetriaItemOut.model_validate(record)

        result = self._run_with_fallback(pg_op, mem_op)
        self._broadcast_sse("telemetria", result.model_dump(mode="json"))
        for alert in created_alerts:
            self._broadcast_sse("alerta", alert.model_dump(mode="json"))
        return result

    def handle_status_message(self, placa: str, data: Dict[str, Any]) -> DispositivoIotOut:
        placa_norm = placa.strip().upper()
        status_raw = str(data.get("status", data.get("status_conexao", "offline"))).strip().lower()
        status_conexao = "online" if status_raw == "online" else "offline"
        device_id = str(data.get("device_id") or f"esp32-{placa_norm.lower()}").strip()
        rssi_dbm = data.get("rssi_dbm")
        firmware = data.get("firmware_versao")
        now = _utcnow()
        offline_alert: List[AlertaComandoOut] = []

        def pg_op(db: Session) -> DispositivoIotOut:
            offline_alert.clear()
            device = self._upsert_device_pg(
                db=db,
                device_id=device_id,
                placa=placa_norm,
                now=now,
                status_conexao=status_conexao,
                rssi_dbm=int(rssi_dbm) if rssi_dbm is not None else None,
                firmware_versao=str(firmware) if firmware else None,
                update_heartbeat=(status_conexao == "online"),
            )
            if status_conexao == "offline":
                evento = IotComandoAlerta(
                    tipo_evento="ALERTA",
                    device_id=device.device_id,
                    placa=placa_norm,
                    categoria="DISPOSITIVO_OFFLINE",
                    severidade="ALERTA",
                    mensagem=f"Dispositivo {device.device_id} reportou status offline (LWT).",
                    payload=data,
                    status_execucao="PENDENTE",
                    criado_em=now,
                )
                db.add(evento)
                db.flush()
                offline_alert.append(AlertaComandoOut.model_validate(evento))
            return DispositivoIotOut.model_validate(device)

        def mem_op() -> DispositivoIotOut:
            offline_alert.clear()
            device = self._upsert_device_mem(
                device_id=device_id,
                placa=placa_norm,
                now=now,
                status_conexao=status_conexao,
                rssi_dbm=int(rssi_dbm) if rssi_dbm is not None else None,
                firmware_versao=str(firmware) if firmware else None,
                update_heartbeat=(status_conexao == "online"),
            )
            if status_conexao == "offline":
                self._mem_event_seq += 1
                evento = {
                    "id_evento": self._mem_event_seq,
                    "tipo_evento": "ALERTA",
                    "device_id": device["device_id"],
                    "placa": placa_norm,
                    "categoria": "DISPOSITIVO_OFFLINE",
                    "severidade": "ALERTA",
                    "mensagem": f"Dispositivo {device['device_id']} reportou status offline (LWT).",
                    "payload": data,
                    "status_execucao": "PENDENTE",
                    "comando_id": None,
                    "criado_em": now,
                    "resolvido_em": None,
                }
                self._mem_eventos.append(evento)
                offline_alert.append(AlertaComandoOut.model_validate(evento))
            return DispositivoIotOut.model_validate(device)

        result = self._run_with_fallback(pg_op, mem_op)
        self._broadcast_sse("status", result.model_dump(mode="json"))
        for alert in offline_alert:
            self._broadcast_sse("alerta", alert.model_dump(mode="json"))
        return result

    def handle_ack_message(self, placa: str, data: Dict[str, Any]) -> Optional[AlertaComandoOut]:
        placa_norm = placa.strip().upper()
        comando_id = data.get("comando_id")
        acao = str(data.get("acao", "")).strip().upper()
        now = _utcnow()

        state_updates = dict(_ACTION_DEVICE_STATES.get(acao, {}))
        if "ignicao_bloqueada" in data and isinstance(data["ignicao_bloqueada"], bool):
            state_updates["ignicao_bloqueada"] = data["ignicao_bloqueada"]
        if "buzzer_ativo" in data and isinstance(data["buzzer_ativo"], bool):
            state_updates["buzzer_ativo"] = data["buzzer_ativo"]

        def pg_op(db: Session) -> Optional[AlertaComandoOut]:
            device = db.query(IotDispositivo).filter(IotDispositivo.placa == placa_norm).first()
            if device is not None:
                device.status_conexao = "online"
                device.ultimo_heartbeat = now
                device.updated_at = now
                for field, value in state_updates.items():
                    setattr(device, field, value)

            query = db.query(IotComandoAlerta).filter(
                IotComandoAlerta.placa == placa_norm,
                IotComandoAlerta.tipo_evento == "COMANDO",
            )
            if comando_id:
                cmd_row = query.filter(IotComandoAlerta.comando_id == str(comando_id)).first()
            else:
                cmd_row = query.order_by(desc(IotComandoAlerta.criado_em)).first()

            if cmd_row is None:
                db.flush()
                return None

            cmd_row.status_execucao = "EXECUTADO"
            cmd_row.resolvido_em = now
            db.flush()
            return AlertaComandoOut.model_validate(cmd_row)

        def mem_op() -> Optional[AlertaComandoOut]:
            device = self._mem_dispositivos.get(placa_norm)
            if device is not None:
                device["status_conexao"] = "online"
                device["ultimo_heartbeat"] = now
                device["updated_at"] = now
                for field, value in state_updates.items():
                    device[field] = value

            target = None
            for ev in reversed(self._mem_eventos):
                if ev["placa"] != placa_norm or ev["tipo_evento"] != "COMANDO":
                    continue
                if comando_id and ev.get("comando_id") != str(comando_id):
                    continue
                target = ev
                break

            if target is None:
                return None

            target["status_execucao"] = "EXECUTADO"
            target["resolvido_em"] = now
            return AlertaComandoOut.model_validate(target)

        ack_out = self._run_with_fallback(pg_op, mem_op)
        if ack_out is not None:
            self._broadcast_sse("ack", ack_out.model_dump(mode="json"))
        return ack_out

    def send_command(self, placa: str, cmd: ComandoRemotoIn) -> AlertaComandoOut:
        placa_norm = placa.strip().upper()
        comando_id = str(uuid.uuid4())
        now = _utcnow()
        topic = f"{self._topic_prefix}/veiculos/{placa_norm}/comandos"
        mqtt_payload = {"comando_id": comando_id, "acao": cmd.acao, "origem": cmd.origem}

        published = self._publish_mqtt(topic, mqtt_payload)
        status_execucao = "ENVIADO" if published else "SIMULADO_LOCAL"
        state_updates = _ACTION_DEVICE_STATES.get(cmd.acao, {}) if not published else {}
        mensagem = f"Comando remoto {cmd.acao} ({status_execucao}) enviado por {cmd.origem}."

        def pg_op(db: Session) -> AlertaComandoOut:
            device = db.query(IotDispositivo).filter(IotDispositivo.placa == placa_norm).first()
            if device is None:
                device = self._upsert_device_pg(
                    db=db,
                    device_id=f"esp32-{placa_norm.lower()}",
                    placa=placa_norm,
                    now=now,
                    status_conexao="offline" if not published else "online",
                    update_heartbeat=False,
                )
            for field, value in state_updates.items():
                setattr(device, field, value)
            if state_updates:
                device.updated_at = now

            evento = IotComandoAlerta(
                tipo_evento="COMANDO",
                device_id=device.device_id,
                placa=placa_norm,
                categoria=cmd.acao,
                severidade="INFO",
                mensagem=mensagem,
                payload={"acao": cmd.acao, "origem": cmd.origem, "topic": topic},
                status_execucao=status_execucao,
                comando_id=comando_id,
                criado_em=now,
                resolvido_em=now if status_execucao == "SIMULADO_LOCAL" else None,
            )
            db.add(evento)
            db.flush()
            return AlertaComandoOut.model_validate(evento)

        def mem_op() -> AlertaComandoOut:
            device = self._mem_dispositivos.get(placa_norm)
            if device is None:
                device = self._upsert_device_mem(
                    device_id=f"esp32-{placa_norm.lower()}",
                    placa=placa_norm,
                    now=now,
                    status_conexao="offline" if not published else "online",
                    update_heartbeat=False,
                )
            for field, value in state_updates.items():
                device[field] = value
            if state_updates:
                device["updated_at"] = now

            self._mem_event_seq += 1
            evento = {
                "id_evento": self._mem_event_seq,
                "tipo_evento": "COMANDO",
                "device_id": device["device_id"],
                "placa": placa_norm,
                "categoria": cmd.acao,
                "severidade": "INFO",
                "mensagem": mensagem,
                "payload": {"acao": cmd.acao, "origem": cmd.origem, "topic": topic},
                "status_execucao": status_execucao,
                "comando_id": comando_id,
                "criado_em": now,
                "resolvido_em": now if status_execucao == "SIMULADO_LOCAL" else None,
            }
            self._mem_eventos.append(evento)
            if len(self._mem_eventos) > 1000:
                self._mem_eventos = self._mem_eventos[-1000:]
            return AlertaComandoOut.model_validate(evento)

        result = self._run_with_fallback(pg_op, mem_op)
        self._broadcast_sse("comando", result.model_dump(mode="json"))
        return result

    # ------------------------------------------------------------------
    # Consultas
    # ------------------------------------------------------------------

    def get_status(self) -> IotStatusOut:
        def pg_op(db: Session) -> Tuple[int, int, int]:
            total = db.query(IotDispositivo).count()
            online = (
                db.query(IotDispositivo)
                .filter(IotDispositivo.status_conexao == "online")
                .count()
            )
            alertas = (
                db.query(IotComandoAlerta)
                .filter(
                    IotComandoAlerta.tipo_evento == "ALERTA",
                    IotComandoAlerta.resolvido_em.is_(None),
                )
                .count()
            )
            return total, online, alertas

        def mem_op() -> Tuple[int, int, int]:
            total = len(self._mem_dispositivos)
            online = sum(
                1 for d in self._mem_dispositivos.values() if d["status_conexao"] == "online"
            )
            alertas = sum(
                1
                for ev in self._mem_eventos
                if ev["tipo_evento"] == "ALERTA" and ev.get("resolvido_em") is None
            )
            return total, online, alertas

        total, online, alertas = self._run_with_fallback(pg_op, mem_op)
        with self._mqtt_lock:
            mqtt_connected = self._mqtt_connected
        with self._lock:
            storage_mode = self._storage_mode

        return IotStatusOut(
            broker_host=self._broker_host,
            broker_port=self._broker_port,
            topic_prefix=self._topic_prefix,
            mqtt_connected=mqtt_connected,
            storage_mode=storage_mode,
            total_dispositivos=total,
            dispositivos_online=online,
            alertas_ativos=alertas,
        )

    def list_dispositivos(self) -> List[DispositivoIotOut]:
        def pg_op(db: Session) -> List[DispositivoIotOut]:
            rows = db.query(IotDispositivo).order_by(IotDispositivo.placa.asc()).all()
            return [DispositivoIotOut.model_validate(row) for row in rows]

        def mem_op() -> List[DispositivoIotOut]:
            rows = sorted(self._mem_dispositivos.values(), key=lambda d: d["placa"])
            return [DispositivoIotOut.model_validate(row) for row in rows]

        return self._run_with_fallback(pg_op, mem_op)

    def list_telemetria(
        self, placa: Optional[str] = None, limit: int = 40
    ) -> List[TelemetriaItemOut]:
        placa_norm = placa.strip().upper() if placa else None

        def pg_op(db: Session) -> List[TelemetriaItemOut]:
            query = db.query(IotTelemetria)
            if placa_norm:
                query = query.filter(IotTelemetria.placa == placa_norm)
            rows = (
                query.order_by(desc(IotTelemetria.recebido_em), desc(IotTelemetria.id_telemetria))
                .limit(limit)
                .all()
            )
            return [TelemetriaItemOut.model_validate(row) for row in rows]

        def mem_op() -> List[TelemetriaItemOut]:
            items = self._mem_telemetria
            if placa_norm:
                items = [item for item in items if item["placa"] == placa_norm]
            ordered = sorted(
                items,
                key=lambda item: (item["recebido_em"], item["id_telemetria"]),
                reverse=True,
            )[:limit]
            return [TelemetriaItemOut.model_validate(item) for item in ordered]

        return self._run_with_fallback(pg_op, mem_op)

    def list_alertas(self, limit: int = 30) -> List[AlertaComandoOut]:
        def pg_op(db: Session) -> List[AlertaComandoOut]:
            rows = (
                db.query(IotComandoAlerta)
                .order_by(desc(IotComandoAlerta.criado_em), desc(IotComandoAlerta.id_evento))
                .limit(limit)
                .all()
            )
            return [AlertaComandoOut.model_validate(row) for row in rows]

        def mem_op() -> List[AlertaComandoOut]:
            ordered = sorted(
                self._mem_eventos,
                key=lambda ev: (ev["criado_em"], ev["id_evento"]),
                reverse=True,
            )[:limit]
            return [AlertaComandoOut.model_validate(ev) for ev in ordered]

        return self._run_with_fallback(pg_op, mem_op)


iot_service = IotService()
