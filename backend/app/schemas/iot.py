from datetime import datetime
from typing import Any, Dict, Literal, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TelemetriaPayloadIn(BaseModel):
    """Payload de telemetria enviado pelo dispositivo ESP32 via MQTT ou HTTP."""

    device_id: str = Field(..., min_length=1, max_length=64)
    placa: str = Field(..., min_length=1, max_length=10)
    velocidade_kmh: float = Field(..., ge=0)
    temperatura_c: float
    umidade_pct: Optional[float] = Field(default=None, ge=0, le=100)
    distancia_obstaculo_cm: Optional[float] = Field(default=None, ge=0)
    bateria_v: Optional[float] = Field(default=None, ge=0)
    impacto_detectado: bool = False
    ignicao_bloqueada: bool = False
    buzzer_ativo: bool = False
    rssi_dbm: Optional[int] = None
    delta_km: float = Field(default=0.0, ge=0)
    uptime_s: int = Field(default=0, ge=0)


class TelemetriaItemOut(BaseModel):
    """Registro persistido de telemetria IoT retornado pela API."""

    model_config = ConfigDict(from_attributes=True)

    id_telemetria: int
    device_id: str
    placa: str
    velocidade_kmh: float
    temperatura_c: float
    umidade_pct: Optional[float] = None
    distancia_obstaculo_cm: Optional[float] = None
    bateria_v: Optional[float] = None
    impacto_detectado: bool = False
    ignicao_bloqueada: bool = False
    buzzer_ativo: bool = False
    rssi_dbm: Optional[int] = None
    delta_km: float = 0.0
    uptime_s: int = 0
    recebido_em: datetime


class DispositivoIotOut(BaseModel):
    """Estado atual e metadados de um dispositivo IoT embarcado."""

    model_config = ConfigDict(from_attributes=True)

    id_dispositivo: int
    device_id: str
    id_veiculo: Optional[UUID] = None
    placa: str
    firmware_versao: str = "1.0.0"
    status_conexao: str = "offline"
    ignicao_bloqueada: bool = False
    buzzer_ativo: bool = False
    rssi_dbm: Optional[int] = None
    ultimo_heartbeat: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class AlertaComandoOut(BaseModel):
    """Evento de alerta de telemetria ou comando remoto enviado ao dispositivo."""

    model_config = ConfigDict(from_attributes=True)

    id_evento: int
    tipo_evento: Literal["ALERTA", "COMANDO"]
    device_id: str
    placa: str
    categoria: str
    severidade: str = "INFO"
    mensagem: str
    payload: Dict[str, Any] = Field(default_factory=dict)
    status_execucao: str = "PENDENTE"
    comando_id: Optional[str] = None
    criado_em: datetime
    resolvido_em: Optional[datetime] = None


class ComandoRemotoIn(BaseModel):
    """Solicitação de comando remoto bidirecional para o dispositivo IoT."""

    acao: Literal[
        "BLOQUEAR_IGNICAO",
        "LIBERAR_IGNICAO",
        "ATIVAR_BUZZER",
        "DESATIVAR_BUZZER",
        "PING",
    ]
    origem: str = Field(default="DASHBOARD_GESTOR", min_length=1, max_length=60)


class IotStatusOut(BaseModel):
    """Resumo operacional do barramento MQTT e dos dispositivos IoT monitorados."""

    broker_host: str
    broker_port: int
    topic_prefix: str
    mqtt_connected: bool
    storage_mode: str
    total_dispositivos: int
    dispositivos_online: int
    alertas_ativos: int
