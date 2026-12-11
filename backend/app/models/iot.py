from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    desc,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import relationship

from backend.app.core.database import Base


class IotDispositivo(Base):
    """Dispositivo IoT (ESP32) embarcado e vinculado a um veículo da frota."""

    __tablename__ = "tb_iot_dispositivos"

    id_dispositivo = Column(Integer, primary_key=True, index=True)
    device_id = Column(String(64), unique=True, nullable=False, index=True)
    id_veiculo = Column(
        UUID(as_uuid=True),
        ForeignKey("tb_frota_veiculos.id_veiculo", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    placa = Column(String(10), nullable=False, index=True)
    firmware_versao = Column(String(30), default="1.0.0", server_default=text("'1.0.0'"))
    status_conexao = Column(String(20), default="offline", server_default=text("'offline'"), index=True)
    ignicao_bloqueada = Column(Boolean, default=False, server_default=text("false"))
    buzzer_ativo = Column(Boolean, default=False, server_default=text("false"))
    rssi_dbm = Column(Integer, nullable=True)
    ultimo_heartbeat = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=text("clock_timestamp()"))
    updated_at = Column(DateTime(timezone=True), server_default=text("clock_timestamp()"))

    veiculo = relationship("Veiculo", foreign_keys=[id_veiculo])


class IotTelemetria(Base):
    """Série temporal de leituras de telemetria enviadas pelos dispositivos IoT."""

    __tablename__ = "tb_iot_telemetria"
    __table_args__ = (
        Index("idx_iot_telemetria_placa_recebido", "placa", desc("recebido_em")),
        Index("idx_iot_telemetria_device_recebido", "device_id", desc("recebido_em")),
    )

    id_telemetria = Column(BigInteger, primary_key=True, index=True)
    device_id = Column(String(64), nullable=False)
    placa = Column(String(10), nullable=False)
    velocidade_kmh = Column(Numeric(6, 2), nullable=False)
    temperatura_c = Column(Numeric(5, 2), nullable=False)
    umidade_pct = Column(Numeric(5, 2), nullable=True)
    distancia_obstaculo_cm = Column(Numeric(7, 2), nullable=True)
    bateria_v = Column(Numeric(5, 2), nullable=True)
    impacto_detectado = Column(Boolean, default=False, server_default=text("false"))
    ignicao_bloqueada = Column(Boolean, default=False, server_default=text("false"))
    buzzer_ativo = Column(Boolean, default=False, server_default=text("false"))
    rssi_dbm = Column(Integer, nullable=True)
    delta_km = Column(Numeric(8, 3), default=0, server_default=text("0"))
    uptime_s = Column(Integer, default=0, server_default=text("0"))
    recebido_em = Column(DateTime(timezone=True), server_default=text("clock_timestamp()"))


class IotComandoAlerta(Base):
    """Registro de alertas de telemetria e comandos remotos enviados aos dispositivos."""

    __tablename__ = "tb_iot_comandos_alertas"
    __table_args__ = (
        CheckConstraint(
            "tipo_evento IN ('ALERTA', 'COMANDO')",
            name="ck_iot_comandos_alertas_tipo_evento",
        ),
        Index("idx_iot_eventos_device_criado", "device_id", desc("criado_em")),
        Index("idx_iot_eventos_placa_criado", "placa", desc("criado_em")),
        Index("idx_iot_eventos_tipo_status", "tipo_evento", "status_execucao"),
    )

    id_evento = Column(BigInteger, primary_key=True, index=True)
    tipo_evento = Column(String(20), nullable=False)
    device_id = Column(String(64), nullable=False)
    placa = Column(String(10), nullable=False)
    categoria = Column(String(50), nullable=False)
    severidade = Column(String(20), default="INFO", server_default=text("'INFO'"))
    mensagem = Column(Text, nullable=False)
    payload = Column(JSONB, default=dict, server_default=text("'{}'::jsonb"))
    status_execucao = Column(String(30), default="PENDENTE", server_default=text("'PENDENTE'"))
    comando_id = Column(String(64), nullable=True)
    criado_em = Column(DateTime(timezone=True), server_default=text("clock_timestamp()"))
    resolvido_em = Column(DateTime(timezone=True), nullable=True)
