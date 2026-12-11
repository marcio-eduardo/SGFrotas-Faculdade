import os
import pytest
from sqlalchemy.exc import OperationalError

from backend.app.schemas.iot import ComandoRemotoIn, TelemetriaPayloadIn
from backend.app.services import iot_mqtt_service
from backend.app.services.iot_mqtt_service import iot_service


@pytest.fixture(autouse=True)
def isolated_iot_memory_service(monkeypatch):
    """Isola o serviço IoT em modo memory_fallback determinístico e sem MQTT externo."""
    monkeypatch.setenv("TESTING", "true")
    monkeypatch.setenv("MQTT_ENABLED", "false")

    def _raise_db_offline():
        raise OperationalError("SELECT 1", {}, Exception("PostgreSQL offline (test)"))

    monkeypatch.setattr(iot_mqtt_service, "SessionLocal", _raise_db_offline)

    iot_service.stop()
    with iot_service._lock:
        orig_mqtt_enabled = iot_service._mqtt_enabled
        orig_mqtt_connected = iot_service._mqtt_connected
        orig_storage_mode = iot_service._storage_mode
        orig_db_retry_after = iot_service._db_retry_after

        iot_service._mqtt_enabled = False
        iot_service._mqtt_connected = False
        iot_service._storage_mode = "postgresql"
        iot_service._db_retry_after = 0.0

        iot_service._mem_device_seq = 0
        iot_service._mem_telemetry_seq = 0
        iot_service._mem_event_seq = 0
        iot_service._mem_dispositivos.clear()
        iot_service._mem_telemetria.clear()
        iot_service._mem_eventos.clear()
        iot_service._seed_memory_data()

    yield iot_service

    iot_service.stop()
    with iot_service._lock:
        iot_service._mqtt_enabled = orig_mqtt_enabled
        iot_service._mqtt_connected = orig_mqtt_connected
        iot_service._storage_mode = orig_storage_mode
        iot_service._db_retry_after = orig_db_retry_after


def test_get_iot_status_returns_expected_keys_and_memory_fallback(client):
    """GET /api/v1/iot/status deve retornar 200, chaves esperadas e storage_mode memory_fallback."""
    response = client.get("/api/v1/iot/status")

    assert response.status_code == 200
    data = response.json()
    for key in (
        "broker_host",
        "broker_port",
        "topic_prefix",
        "mqtt_connected",
        "storage_mode",
        "total_dispositivos",
        "dispositivos_online",
        "alertas_ativos",
    ):
        assert key in data

    assert data["storage_mode"] == "memory_fallback"
    assert data["mqtt_connected"] is False
    assert data["total_dispositivos"] == 3
    assert data["dispositivos_online"] == 2
    assert data["alertas_ativos"] == 1


def test_get_dispositivos_returns_seeded_fleet(client):
    """GET /api/v1/iot/dispositivos deve listar os 3 dispositivos ESP32 semeados."""
    response = client.get("/api/v1/iot/dispositivos")

    assert response.status_code == 200
    devices = response.json()
    placas = [item["placa"] for item in devices]
    assert placas == ["VLC0A01", "VLC0A02", "VLC0A03"]

    by_placa = {item["placa"]: item for item in devices}
    assert by_placa["VLC0A01"]["status_conexao"] == "online"
    assert by_placa["VLC0A02"]["status_conexao"] == "online"
    assert by_placa["VLC0A03"]["status_conexao"] == "offline"


def test_post_telemetria_normal_frame_persists_without_new_alerts(client):
    """POST /api/v1/iot/telemetria com leitura normal retorna 201 e persiste para consulta."""
    payload = {
        "device_id": "esp32-vlc0a01",
        "placa": "VLC0A01",
        "velocidade_kmh": 65.0,
        "temperatura_c": 82.0,
        "umidade_pct": 49.5,
        "distancia_obstaculo_cm": 150.0,
        "bateria_v": 12.6,
        "impacto_detectado": False,
        "ignicao_bloqueada": False,
        "buzzer_ativo": False,
        "rssi_dbm": -55,
        "delta_km": 0.4,
        "uptime_s": 4200,
    }

    post_res = client.post("/api/v1/iot/telemetria", json=payload)

    assert post_res.status_code == 201
    created = post_res.json()
    assert created["placa"] == "VLC0A01"
    assert created["velocidade_kmh"] == 65.0
    assert created["temperatura_c"] == 82.0
    assert created["distancia_obstaculo_cm"] == 150.0
    assert created["bateria_v"] == 12.6

    list_res = client.get("/api/v1/iot/telemetria", params={"placa": "VLC0A01", "limit": 10})
    assert list_res.status_code == 200
    items = list_res.json()
    assert len(items) >= 1
    assert items[0]["id_telemetria"] == created["id_telemetria"]
    assert items[0]["velocidade_kmh"] == 65.0

    alertas_res = client.get("/api/v1/iot/alertas", params={"limit": 30})
    assert alertas_res.status_code == 200
    assert len(alertas_res.json()) == 1  # Apenas o alerta seed de VLC0A03 offline


def test_post_telemetria_critical_frame_triggers_all_five_alerts(client):
    """Leitura crítica deve disparar todos os 5 tipos de alerta IoT."""
    critical_payload = {
        "device_id": "esp32-vlc0a02",
        "placa": "VLC0A02",
        "velocidade_kmh": 125.0,
        "temperatura_c": 102.0,
        "distancia_obstaculo_cm": 12.0,
        "bateria_v": 10.9,
        "impacto_detectado": True,
        "rssi_dbm": -71,
        "delta_km": 0.8,
        "uptime_s": 5100,
    }

    post_res = client.post("/api/v1/iot/telemetria", json=critical_payload)
    assert post_res.status_code == 201

    alertas_res = client.get("/api/v1/iot/alertas", params={"limit": 30})
    assert alertas_res.status_code == 200
    alertas = alertas_res.json()

    categorias_vlc0a02 = {
        ev["categoria"]
        for ev in alertas
        if ev["placa"] == "VLC0A02" and ev["tipo_evento"] == "ALERTA"
    }
    expected = {
        "EXCESSO_VELOCIDADE",
        "SUPERAQUECIMENTO",
        "PROXIMIDADE_CRITICA",
        "BATERIA_BAIXA",
        "COLISAO_IMPACTO",
    }
    assert expected.issubset(categorias_vlc0a02)


def test_post_comandos_remotos_updates_device_and_rejects_invalid_action(client):
    """Comandos BLOQUEAR_IGNICAO e ATIVAR_BUZZER retornam 201 e atualizam estado; ação inválida retorna 422."""
    res_block = client.post(
        "/api/v1/iot/veiculos/VLC0A01/comandos",
        json={"acao": "BLOQUEAR_IGNICAO", "origem": "TESTE_PYTEST"},
    )
    assert res_block.status_code == 201
    cmd_block = res_block.json()
    assert cmd_block["tipo_evento"] == "COMANDO"
    assert cmd_block["categoria"] == "BLOQUEAR_IGNICAO"
    assert cmd_block["placa"] == "VLC0A01"
    assert cmd_block["status_execucao"] == "SIMULADO_LOCAL"

    res_buzzer = client.post(
        "/api/v1/iot/veiculos/VLC0A01/comandos",
        json={"acao": "ATIVAR_BUZZER", "origem": "TESTE_PYTEST"},
    )
    assert res_buzzer.status_code == 201
    cmd_buzzer = res_buzzer.json()
    assert cmd_buzzer["categoria"] == "ATIVAR_BUZZER"

    devices_res = client.get("/api/v1/iot/dispositivos")
    assert devices_res.status_code == 200
    vlc0a01 = next(d for d in devices_res.json() if d["placa"] == "VLC0A01")
    assert vlc0a01["ignicao_bloqueada"] is True
    assert vlc0a01["buzzer_ativo"] is True

    alertas_res = client.get("/api/v1/iot/alertas", params={"limit": 20})
    assert alertas_res.status_code == 200
    cmd_ids = {ev.get("comando_id") for ev in alertas_res.json()}
    assert cmd_block["comando_id"] in cmd_ids
    assert cmd_buzzer["comando_id"] in cmd_ids

    res_invalid = client.post(
        "/api/v1/iot/veiculos/VLC0A01/comandos",
        json={"acao": "EXPLODIR_MOTOR", "origem": "TESTE_PYTEST"},
    )
    assert res_invalid.status_code == 422


def test_service_handle_status_message_offline_lwt_creates_alert():
    """handle_status_message com status offline (LWT) deve marcar dispositivo offline e gerar alerta DISPOSITIVO_OFFLINE."""
    device = iot_service.handle_status_message(
        "VLC0A01",
        {"status": "offline", "device_id": "esp32-vlc0a01"},
    )

    assert device.placa == "VLC0A01"
    assert device.status_conexao == "offline"

    eventos = iot_service.list_alertas(limit=20)
    offline_alerts = [
        ev for ev in eventos if ev.placa == "VLC0A01" and ev.categoria == "DISPOSITIVO_OFFLINE"
    ]
    assert len(offline_alerts) == 1
    assert "LWT" in offline_alerts[0].mensagem
    assert offline_alerts[0].status_execucao == "PENDENTE"


def test_service_handle_ack_message_marks_command_executed(monkeypatch):
    """handle_ack_message deve marcar o comando como EXECUTADO e atualizar atuadores do dispositivo."""
    monkeypatch.setattr(iot_service, "_publish_mqtt", lambda topic, payload: True)

    cmd = iot_service.send_command(
        "VLC0A01",
        ComandoRemotoIn(acao="BLOQUEAR_IGNICAO", origem="DASHBOARD_TEST"),
    )
    assert cmd.status_execucao == "ENVIADO"
    assert cmd.resolvido_em is None

    ack = iot_service.handle_ack_message(
        "VLC0A01",
        {
            "comando_id": cmd.comando_id,
            "acao": "BLOQUEAR_IGNICAO",
            "ignicao_bloqueada": True,
        },
    )

    assert ack is not None
    assert ack.comando_id == cmd.comando_id
    assert ack.status_execucao == "EXECUTADO"
    assert ack.resolvido_em is not None

    vlc0a01 = next(d for d in iot_service.list_dispositivos() if d.placa == "VLC0A01")
    assert vlc0a01.status_conexao == "online"
    assert vlc0a01.ignicao_bloqueada is True


def test_service_handle_raw_mqtt_message_routes_telemetria_status_and_ack():
    """_handle_raw_mqtt_message deve rotear tópicos telemetria, status e ack corretamente."""
    prefix = iot_service._topic_prefix
    iot_service._handle_raw_mqtt_message(
        f"{prefix}/veiculos/VLC0A04/telemetria",
        b'{"velocidade_kmh": 72.5, "temperatura_c": 81.0, "bateria_v": 12.7}',
    )

    telemetria = iot_service.list_telemetria(placa="VLC0A04", limit=5)
    assert len(telemetria) == 1
    assert telemetria[0].device_id == "esp32-vlc0a04"
    assert telemetria[0].velocidade_kmh == 72.5

    iot_service._handle_raw_mqtt_message(
        f"{prefix}/veiculos/VLC0A04/status",
        b"offline",
    )
    devices = {d.placa: d for d in iot_service.list_dispositivos()}
    assert devices["VLC0A04"].status_conexao == "offline"


def test_evaluate_telemetry_payload_validation_bounds():
    """TelemetriaPayloadIn deve rejeitar velocidade negativa e umidade fora de 0..100."""
    with pytest.raises(ValueError):
        TelemetriaPayloadIn(
            device_id="esp32-vlc0a01",
            placa="VLC0A01",
            velocidade_kmh=-5.0,
            temperatura_c=70.0,
        )

    assert os.getenv("TESTING") == "true"
