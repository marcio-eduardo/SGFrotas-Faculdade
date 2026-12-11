#!/usr/bin/env python3
"""Simulador CLI de telemetria veicular SGFrotas IoT (HTTP REST ou MQTT 3.1.1).

Funciona imediatamente apenas com a stdlib do Python e utiliza ``httpx`` ou
``paho-mqtt`` automaticamente quando disponíveis no ambiente.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import socket
import struct
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, Optional, Tuple

try:
    import httpx
except ImportError:
    httpx = None  # type: ignore[assignment]

try:
    import paho.mqtt.client as paho_mqtt
except ImportError:
    paho_mqtt = None  # type: ignore[assignment]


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


def _read_connack(sock: socket.socket) -> Tuple[int, int]:
    header = _recv_exact(sock, 2)
    if not header or ((header[0] >> 4) & 0x0F) != 2:
        raise ConnectionError("Resposta CONNACK inválida do broker MQTT.")
    body = _recv_exact(sock, header[1])
    if not body or len(body) < 2:
        raise ConnectionError("Payload CONNACK incompleto.")
    return body[0], body[1]


class StdlibMqttPublisher:
    """Publicador MQTT 3.1.1 minimalista em stdlib socket."""

    def __init__(self, broker: str, port: int, client_id: str, keepalive: int = 30) -> None:
        self.broker = broker
        self.port = port
        self.client_id = client_id
        self.keepalive = keepalive
        self._sock: Optional[socket.socket] = None

    def connect(self, timeout: float = 5.0) -> None:
        sock = socket.create_connection((self.broker, self.port), timeout=timeout)
        sock.settimeout(timeout)
        var_header = _encode_utf8("MQTT") + bytes([0x04, 0x02]) + struct.pack("!H", self.keepalive)
        payload = _encode_utf8(self.client_id)
        body = var_header + payload
        packet = b"\x10" + _encode_remaining_length(len(body)) + body
        sock.sendall(packet)
        _, return_code = _read_connack(sock)
        if return_code != 0:
            sock.close()
            raise ConnectionError(f"Broker MQTT recusou conexão (código {return_code}).")
        self._sock = sock

    def publish(self, topic: str, payload: bytes) -> None:
        if self._sock is None:
            raise OSError("Cliente MQTT não está conectado.")
        body = _encode_utf8(topic) + payload
        packet = b"\x30" + _encode_remaining_length(len(body)) + body
        self._sock.sendall(packet)

    def close(self) -> None:
        if self._sock is None:
            return
        try:
            self._sock.sendall(b"\xe0\x00")
        except OSError:
            pass
        try:
            self._sock.close()
        except OSError:
            pass
        self._sock = None


def build_telemetry_frame(
    placa: str,
    device_id: str,
    step: int,
    total_steps: int,
    interval: float,
    trigger_alert: bool,
) -> Dict[str, Any]:
    """Gera um frame de telemetria realista, com pico e recuperação se --trigger-alert."""
    phase = "NORMAL"
    velocidade = 62.0 + 8.0 * math.sin(step * 0.7) + random.uniform(-2.0, 2.0)
    temperatura = 79.0 + 3.0 * math.sin(step * 0.5) + random.uniform(-0.8, 0.8)
    umidade = 48.0 + random.uniform(-3.0, 3.0)
    distancia = 165.0 + random.uniform(-25.0, 35.0)
    bateria = 12.6 + random.uniform(-0.1, 0.1)
    impacto = False

    if trigger_alert:
        spike_start = max(1, total_steps // 3) if total_steps >= 3 else 0
        spike_end = max(spike_start + 1, (2 * total_steps) // 3) if total_steps >= 3 else 1
        if spike_start <= step < spike_end:
            phase = "ALERTA_CRITICO"
            velocidade = 124.5 + random.uniform(0.0, 6.0)
            temperatura = 101.5 + random.uniform(0.0, 3.5)
            distancia = 16.0 + random.uniform(-3.0, 4.0)
            bateria = 11.1 + random.uniform(-0.2, 0.1)
            impacto = step == spike_start
        elif step >= spike_end:
            phase = "RECUPERACAO"
            velocidade = 58.0 + random.uniform(-3.0, 3.0)
            temperatura = 83.0 + random.uniform(-1.5, 1.5)
            distancia = 180.0 + random.uniform(-10.0, 20.0)
            bateria = 12.4 + random.uniform(-0.05, 0.1)

    velocidade = max(0.0, round(velocidade, 2))
    delta_km = round((velocidade / 3600.0) * max(interval, 0.1), 4)

    return {
        "phase": phase,
        "payload": {
            "device_id": device_id,
            "placa": placa,
            "velocidade_kmh": velocidade,
            "temperatura_c": round(temperatura, 2),
            "umidade_pct": round(max(0.0, min(100.0, umidade)), 1),
            "distancia_obstaculo_cm": round(max(1.0, distancia), 1),
            "bateria_v": round(max(0.0, bateria), 2),
            "impacto_detectado": impacto,
            "ignicao_bloqueada": False,
            "buzzer_ativo": phase == "ALERTA_CRITICO",
            "rssi_dbm": random.randint(-72, -52),
            "delta_km": delta_km,
            "uptime_s": int((step + 1) * max(interval, 1.0)) + 1200,
        },
    }


def send_http_telemetry(url: str, payload: Dict[str, Any], timeout: float = 5.0) -> int:
    """Envia payload JSON via POST usando httpx (se disponível) ou urllib.request."""
    if httpx is not None:
        resp = httpx.post(url, json=payload, timeout=timeout)
        resp.raise_for_status()
        return resp.status_code

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status


def _connect_paho(broker: str, port: int, client_id: str) -> Any:
    if hasattr(paho_mqtt, "CallbackAPIVersion"):
        client = paho_mqtt.Client(
            callback_api_version=paho_mqtt.CallbackAPIVersion.VERSION2,
            client_id=client_id,
        )
    else:
        client = paho_mqtt.Client(client_id=client_id)
    client.connect(broker, port, keepalive=30)
    client.loop_start()
    return client


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simulador de telemetria veicular SGFrotas IoT (HTTP ou MQTT 3.1.1)."
    )
    parser.add_argument(
        "--mode",
        choices=("http", "mqtt"),
        default="http",
        help="Transporte de envio: 'http' (REST API) ou 'mqtt' (broker MQTT 3.1.1).",
    )
    parser.add_argument(
        "--placa",
        default="VLC0A01",
        help="Placa do veículo simulado (padrão: VLC0A01).",
    )
    parser.add_argument(
        "--device-id",
        default=None,
        help="Identificador do dispositivo ESP32 (padrão: esp32-<placa>).",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=2.0,
        help="Intervalo em segundos entre cada envio (padrão: 2.0).",
    )
    parser.add_argument(
        "--steps",
        type=int,
        default=10,
        help="Quantidade de frames de telemetria a enviar (padrão: 10).",
    )
    parser.add_argument(
        "--trigger-alert",
        action="store_true",
        help="Simula pico crítico de velocidade/temperatura/proximidade seguido de recuperação.",
    )
    parser.add_argument(
        "--url",
        default="http://127.0.0.1:8000/api/v1/iot/telemetria",
        help="Endpoint HTTP de ingestão (usado em --mode http).",
    )
    parser.add_argument(
        "--broker",
        default="broker.hivemq.com",
        help="Host do broker MQTT (usado em --mode mqtt).",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=1883,
        help="Porta TCP do broker MQTT (padrão: 1883).",
    )
    parser.add_argument(
        "--topic-prefix",
        default="sgfrotas/iot/velocetech",
        help="Prefixo de tópico MQTT (padrão: sgfrotas/iot/velocetech).",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv)
    placa = args.placa.strip().upper()
    device_id = (args.device_id or f"esp32-{placa.lower()}").strip()
    steps = max(1, args.steps)
    interval = max(0.0, args.interval)
    prefix = args.topic_prefix.strip("/")
    telemetry_topic = f"{prefix}/veiculos/{placa}/telemetria"
    status_topic = f"{prefix}/veiculos/{placa}/status"

    mqtt_pub: Optional[StdlibMqttPublisher] = None
    paho_client: Optional[Any] = None

    print(
        f"[SGFrotas Sim] mode={args.mode} placa={placa} device={device_id} "
        f"steps={steps} interval={interval}s trigger_alert={args.trigger_alert}"
    )

    try:
        if args.mode == "mqtt":
            client_id = f"sgfrotas-sim-{placa.lower()}-{random.randint(1000, 9999)}"
            online_bytes = json.dumps(
                {"status": "online", "device_id": device_id, "firmware_versao": "1.2.0-sim"}
            ).encode("utf-8")
            if paho_mqtt is not None:
                paho_client = _connect_paho(args.broker, args.port, client_id)
                paho_client.publish(status_topic, online_bytes, qos=0)
                print(f"[MQTT paho] Conectado em {args.broker}:{args.port} -> {telemetry_topic}")
            else:
                mqtt_pub = StdlibMqttPublisher(args.broker, args.port, client_id)
                mqtt_pub.connect()
                mqtt_pub.publish(status_topic, online_bytes)
                print(f"[MQTT stdlib 3.1.1] Conectado em {args.broker}:{args.port} -> {telemetry_topic}")

        for step in range(steps):
            frame = build_telemetry_frame(
                placa=placa,
                device_id=device_id,
                step=step,
                total_steps=steps,
                interval=interval,
                trigger_alert=args.trigger_alert,
            )
            payload = frame["payload"]
            phase = frame["phase"]

            if args.mode == "http":
                status_code = send_http_telemetry(args.url, payload)
                delivery = f"HTTP {status_code}"
            else:
                raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                if paho_client is not None:
                    info = paho_client.publish(telemetry_topic, raw, qos=0)
                    if info.rc != 0:
                        raise RuntimeError(f"Falha ao publicar via paho-mqtt (rc={info.rc}).")
                elif mqtt_pub is not None:
                    mqtt_pub.publish(telemetry_topic, raw)
                delivery = "MQTT OK"

            print(
                f"[{step + 1}/{steps}] [{phase}] {delivery} | "
                f"vel={payload['velocidade_kmh']} km/h | temp={payload['temperatura_c']} C | "
                f"dist={payload['distancia_obstaculo_cm']} cm | bat={payload['bateria_v']} V | "
                f"impacto={payload['impacto_detectado']}"
            )

            if step < steps - 1 and interval > 0:
                time.sleep(interval)

    except (OSError, urllib.error.URLError, Exception) as exc:
        print(f"[SGFrotas Sim] Erro durante simulação ({args.mode}): {exc}", file=sys.stderr)
        return 1
    finally:
        if paho_client is not None:
            try:
                paho_client.loop_stop()
                paho_client.disconnect()
            except Exception:
                pass
        if mqtt_pub is not None:
            mqtt_pub.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
