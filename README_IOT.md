# SGFrotas IoT — Telemetria Veicular, *Failsafe* Local e Atuação Remota (ESP32 + MQTT + FastAPI + React)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Internet das Coisas (`2026.2`)  
> **Aluno Responsável:** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  

Plataforma IoT integrada ao **SGFrotas** (cenário VeloceTech Serviços Técnicos & Conectividade S.A.) para monitoramento contínuo de veículos em campo via **ESP32 (Wokwi Web / PlatformIO)**, mensageria bidirecional **MQTT 3.1.1**, persistência **PostgreSQL (`Migration V6`)** com *fallback* resiliente em memória, streaming **SSE** em tempo real e painel de controle no **Dashboard React**.

---

## Arquitetura Resumida

```mermaid
flowchart LR
    ESP["ESP32 DevKit v4 (Wokwi)<br/>DHT22, HC-SR04, 2x Potenciômetro,<br/>Botão Impacto, Relé, Buzzer, OLED, LEDs"] -->|"Wi-Fi + MQTT JSON<br/>Telemetria (3s) + LWT + ACK"| MQTT["Broker MQTT<br/>broker.hivemq.com:1883<br/>sgfrotas/iot/velocetech"]
    MQTT -->|"Subscrição Wildcard"| API["FastAPI + IotService<br/>/api/v1/iot/*"]
    API -->|"Comandos QoS 0/1"| MQTT
    API -->|"V6 (ou memory_fallback)"| DB[("PostgreSQL / Cache Resiliente")]
    API -->|"REST + SSE (/iot/stream)"| UI["Dashboard React + Tailwind<br/>(TelemetriaIotPage)"]
```

---

## Pinagem do Hardware Simulado (`firmware/diagram.json`)

| Componente | Modelo Wokwi | Pino(s) ESP32 | Função |
|---|---|---|---|
| Temperatura / Umidade | `wokwi-dht22` | `GPIO 15` (`3V3`) | Leitura de temperatura (°C) e umidade (%) a cada 2 s |
| Sensor Ultrassônico | `wokwi-hc-sr04` | `TRIG GPIO 5`, `ECHO GPIO 18` (`5V`) | Distância de obstáculo em cm |
| Potenciômetro Velocidade | `wokwi-potentiometer` | `GPIO 34` (ADC1) | Simula velocidade de `0` a `140 km/h` |
| Potenciômetro Bateria | `wokwi-potentiometer` | `GPIO 35` (ADC1) | Simula tensão da bateria de `10,5` a `14,4 V` |
| Botão de Impacto | `wokwi-pushbutton` | `GPIO 19` (`INPUT_PULLUP`) | Simula colisão/impacto (debounce 50 ms, trava por 10 s) |
| Módulo Relé (Ignição) | `wokwi-relay-module` | `GPIO 26` (`5V`) | Bloqueio/liberação remota de ignição (zera `delta_km`) |
| Buzzer | `wokwi-buzzer` | `GPIO 25` | Alerta sonoro intermitente (`2000 Hz`) por comando ou *failsafe* |
| Display OLED I2C | `board-ssd1306` | `SDA GPIO 21`, `SCL GPIO 22` (`0x3C`) | Exibe placa, Wi-Fi, MQTT, ignição, leituras e alertas |
| LED Vermelho (Bloqueio) | `wokwi-led` + `220 Ω` | `GPIO 27` | Indica ignição bloqueada |
| LED Verde (MQTT) | `wokwi-led` + `220 Ω` | `GPIO 14` | Indica conexão ativa com o broker MQTT |

---

## Quick Start (Execução Local Completa)

### 1. Pré-requisitos
- **Python 3.11+**
- **Node.js 18+** e `npm`
- *(Opcional)* PostgreSQL/Supabase configurado em `.env` (a partir de `.env.example`). **Sem `.env`, o backend entra automaticamente em `memory_fallback`** com 3 dispositivos pré-carregados (`VLC0A01`, `VLC0A02`, `VLC0A03`).

### 2. Backend FastAPI (`/api/v1/iot/*`)

```powershell
# Na raiz do repositório
copy .env.example .env   # opcional: ajuste se usar PostgreSQL/Supabase
pip install -r backend\requirements.txt
python backend\run.py
```

- API disponível em: `http://localhost:8000`
- Documentação Swagger: `http://localhost:8000/docs`
- Status IoT/MQTT: `http://localhost:8000/api/v1/iot/status`

### 3. Frontend Vite + React (`TelemetriaIotPage`)

Em outro terminal:

```powershell
npm install
npm run dev
```

- Acesse `http://localhost:5174` e abra a aba **Telemetria IoT** no menu lateral.
- Confirme o indicador **`SSE Tempo Real Ativo`** (caso o SSE seja bloqueado por proxy, há fallback automático para *polling* a cada 3 s).

### 4. Firmware ESP32 no Wokwi Web (`wokwi.com`)

1. Acesse [wokwi.com](https://wokwi.com) e crie um novo projeto **ESP32 (Arduino)**.
2. Copie o conteúdo de [`firmware/src/main.cpp`](firmware/src/main.cpp) para `sketch.ino`.
3. Copie o conteúdo de [`firmware/diagram.json`](firmware/diagram.json) para `diagram.json`.
4. Adicione as bibliotecas no **Library Manager** (mesmas de `firmware/platformio.ini`):
   - `PubSubClient`
   - `ArduinoJson`
   - `DHT sensor library`
   - `Adafruit Unified Sensor`
   - `Adafruit SSD1306`
   - `Adafruit GFX Library`
5. Clique em **Start the simulation**. Por padrão, o ESP32 conecta em `Wokwi-GUEST` e publica em `broker.hivemq.com:1883` com prefixo `sgfrotas/iot/velocetech` para a placa `VLC0A01`.

*(Alternativa local via VS Code: abra `firmware/` com **PlatformIO IDE + Wokwi Simulator**, execute `pio run` e inicie o simulador usando `firmware/wokwi.toml`.)*

### 5. Simulador CLI (`scripts/simulador_mqtt_iot.py`)

Permite testar a ingestão contínua e disparo de alertas direto do terminal (sem precisar abrir o Wokwi), usando HTTP REST ou MQTT 3.1.1:

```powershell
# Simulação via HTTP REST com pico de alerta crítico e recuperação
python scripts\simulador_mqtt_iot.py --mode http --placa VLC0A01 --steps 9 --interval 2 --trigger-alert

# Simulação via MQTT 3.1.1 direto no broker para outro veículo da frota
python scripts\simulador_mqtt_iot.py --mode mqtt --placa VLC0A02 --steps 6 --interval 2 --trigger-alert
```

---

## Contrato MQTT & Endpoints IoT

- **Tópicos MQTT (`sgfrotas/iot/velocetech`):**
  - `.../veiculos/{PLACA}/telemetria` *(ESP32 → Backend, a cada 3 s)*
  - `.../veiculos/{PLACA}/status` *(ESP32 → Backend, QoS 1 Retained + LWT `offline`)*
  - `.../veiculos/{PLACA}/comandos` *(Backend → ESP32, QoS 1: `BLOQUEAR_IGNICAO`, `LIBERAR_IGNICAO`, `ATIVAR_BUZZER`, `DESATIVAR_BUZZER`, `PING`)*
  - `.../veiculos/{PLACA}/ack` *(ESP32 → Backend, confirmação de execução)*
- **Endpoints REST/SSE:**
  - `GET /api/v1/iot/status`
  - `GET /api/v1/iot/dispositivos`
  - `GET /api/v1/iot/telemetria?placa=VLC0A01&limit=40`
  - `POST /api/v1/iot/telemetria`
  - `GET /api/v1/iot/alertas?limit=30`
  - `POST /api/v1/iot/veiculos/{placa}/comandos`
  - `GET /api/v1/iot/stream` *(SSE)*

---

## Testes e Validação

```powershell
# Suíte automatizada de testes IoT (backend)
pytest backend\tests\test_iot_telemetria.py -v

# Validação de tokens e build de produção do frontend
npm run lint:tokens
npm run build
```

---

## Documentação da Entrega (`docs/iot/`) e Exportação Limpa

- [`docs/iot/relatorio-tecnico-iot.md`](docs/iot/relatorio-tecnico-iot.md) — Base técnica estruturada do relatório (com diagrama Mermaid, pinagem completa, protocolos e espaços para evidências).
- [`docs/iot/roteiro-video-individual.md`](docs/iot/roteiro-video-individual.md) — Roteiro de apresentação em vídeo (9–11 min, sem leitura, checklist de demo ao vivo e link público).
- [`docs/iot/guia-repositorio-git.md`](docs/iot/guia-repositorio-git.md) — Guia passo a passo para exportar e criar histórico Git incremental por marco técnico.
- [`docs/iot/pdf-envio-template.md`](docs/iot/pdf-envio-template.md) — Folha de rosto / template para geração do PDF final no AVA (item 2.6).
- [`scripts/exportar_repo_iot.ps1`](scripts/exportar_repo_iot.ps1) — Script PowerShell para gerar uma cópia limpa exclusiva para o GitHub da disciplina.
