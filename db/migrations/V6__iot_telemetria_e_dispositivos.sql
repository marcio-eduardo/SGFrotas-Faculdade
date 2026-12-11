-- =====================================================================
-- Migration V6: Telemetria IoT, Dispositivos ESP32 e Comandos/Alertas
-- Sistema: SGFrotas IoT (VeloceTech Serviços Técnicos & Conectividade S.A.)
-- Database: PostgreSQL 15+ (Schema public)
-- =====================================================================

-- =====================================================================
-- 1. DISPOSITIVOS IOT EMBARCADOS (ESP32 / MQTT)
-- =====================================================================

CREATE TABLE IF NOT EXISTS tb_iot_dispositivos (
    id_dispositivo SERIAL PRIMARY KEY,
    device_id VARCHAR(64) UNIQUE NOT NULL,
    id_veiculo UUID REFERENCES tb_frota_veiculos(id_veiculo) ON DELETE SET NULL,
    placa VARCHAR(10) NOT NULL,
    firmware_versao VARCHAR(30) DEFAULT '1.0.0',
    status_conexao VARCHAR(20) DEFAULT 'offline',
    ignicao_bloqueada BOOLEAN DEFAULT FALSE,
    buzzer_ativo BOOLEAN DEFAULT FALSE,
    rssi_dbm INT,
    ultimo_heartbeat TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT clock_timestamp(),
    updated_at TIMESTAMPTZ DEFAULT clock_timestamp()
);

CREATE INDEX IF NOT EXISTS idx_iot_dispositivos_placa ON tb_iot_dispositivos(placa);
CREATE INDEX IF NOT EXISTS idx_iot_dispositivos_veiculo ON tb_iot_dispositivos(id_veiculo);
CREATE INDEX IF NOT EXISTS idx_iot_dispositivos_status ON tb_iot_dispositivos(status_conexao);

-- =====================================================================
-- 2. SÉRIE TEMPORAL DE TELEMETRIA IOT
-- =====================================================================

CREATE TABLE IF NOT EXISTS tb_iot_telemetria (
    id_telemetria BIGSERIAL PRIMARY KEY,
    device_id VARCHAR(64) NOT NULL,
    placa VARCHAR(10) NOT NULL,
    velocidade_kmh NUMERIC(6,2) NOT NULL,
    temperatura_c NUMERIC(5,2) NOT NULL,
    umidade_pct NUMERIC(5,2),
    distancia_obstaculo_cm NUMERIC(7,2),
    bateria_v NUMERIC(5,2),
    impacto_detectado BOOLEAN DEFAULT FALSE,
    ignicao_bloqueada BOOLEAN DEFAULT FALSE,
    buzzer_ativo BOOLEAN DEFAULT FALSE,
    rssi_dbm INT,
    delta_km NUMERIC(8,3) DEFAULT 0,
    uptime_s INT DEFAULT 0,
    recebido_em TIMESTAMPTZ DEFAULT clock_timestamp()
);

CREATE INDEX IF NOT EXISTS idx_iot_telemetria_placa_recebido
    ON tb_iot_telemetria(placa, recebido_em DESC);
CREATE INDEX IF NOT EXISTS idx_iot_telemetria_device_recebido
    ON tb_iot_telemetria(device_id, recebido_em DESC);

-- =====================================================================
-- 3. HISTÓRICO DE ALERTAS E COMANDOS REMOTOS BIDIRECIONAIS
-- =====================================================================

CREATE TABLE IF NOT EXISTS tb_iot_comandos_alertas (
    id_evento BIGSERIAL PRIMARY KEY,
    tipo_evento VARCHAR(20) NOT NULL
        CHECK (tipo_evento IN ('ALERTA', 'COMANDO')),
    device_id VARCHAR(64) NOT NULL,
    placa VARCHAR(10) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    severidade VARCHAR(20) DEFAULT 'INFO',
    mensagem TEXT NOT NULL,
    payload JSONB DEFAULT '{}'::jsonb,
    status_execucao VARCHAR(30) DEFAULT 'PENDENTE',
    comando_id VARCHAR(64),
    criado_em TIMESTAMPTZ DEFAULT clock_timestamp(),
    resolvido_em TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_iot_eventos_device_criado
    ON tb_iot_comandos_alertas(device_id, criado_em DESC);
CREATE INDEX IF NOT EXISTS idx_iot_eventos_placa_criado
    ON tb_iot_comandos_alertas(placa, criado_em DESC);
CREATE INDEX IF NOT EXISTS idx_iot_eventos_tipo_status
    ON tb_iot_comandos_alertas(tipo_evento, status_execucao);

-- =====================================================================
-- 4. CARGA INICIAL SINTÉTICA DE DISPOSITIVOS IOT (VLC0A01..VLC0A03)
-- =====================================================================

INSERT INTO tb_iot_dispositivos (
    device_id, id_veiculo, placa, firmware_versao, status_conexao, ignicao_bloqueada, buzzer_ativo
) VALUES
(
    'esp32-vlc0a01',
    (SELECT id_veiculo FROM tb_frota_veiculos WHERE placa = 'VLC0A01' LIMIT 1),
    'VLC0A01',
    '1.0.0',
    'offline',
    FALSE,
    FALSE
),
(
    'esp32-vlc0a02',
    (SELECT id_veiculo FROM tb_frota_veiculos WHERE placa = 'VLC0A02' LIMIT 1),
    'VLC0A02',
    '1.0.0',
    'offline',
    FALSE,
    FALSE
),
(
    'esp32-vlc0a03',
    (SELECT id_veiculo FROM tb_frota_veiculos WHERE placa = 'VLC0A03' LIMIT 1),
    'VLC0A03',
    '1.0.0',
    'offline',
    FALSE,
    FALSE
)
ON CONFLICT (device_id) DO NOTHING;
