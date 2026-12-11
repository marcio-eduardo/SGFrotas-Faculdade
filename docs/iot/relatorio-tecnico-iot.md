# Relatório Técnico — SGFrotas IoT

> [!IMPORTANT]
> **Aviso de Autoria Acadêmica (Itens 2.4.1 e 4.2):**
> Este documento serve como **base técnica estruturada** com os dados reais do projeto (pinagem, protocolos, arquitetura e endpoints). Antes de gerar o PDF final ou anexar no AVA, **revise e reescreva os parágrafos discursivos com suas próprias palavras**, garantindo autoria individual e aderência integral às normas da disciplina.

---

## Capa / Identificação (Sugestão)

- **Título:** SGFrotas IoT — Telemetria Veicular, Detecção de Falhas (*Failsafe*) e Atuação Remota Bidirecional com ESP32, MQTT e FastAPI
- **Disciplina:** Projeto de Extensão em Internet das Coisas — Curso de Ciência da Computação
- **Autor(a):** `[SEU NOME COMPLETO]` — RA: `[SEU RA]`
- **Modalidade:** Individual (1 integrante)
- **Organização Beneficiária (Contexto de Extensão):** VeloceTech Serviços Técnicos & Conectividade S.A. (ambiente simulado/acadêmico)
- **Repositório GitHub:** `[URL DO SEU REPOSITÓRIO IOT]`

---

## 1. Descrição do Problema e Solução Proposta

### 1.1 Contexto e Problema Real (Fora do Ambiente Acadêmico)
Operações de assistência técnica em campo — representadas neste projeto de extensão pelo cenário da **VeloceTech Serviços Técnicos & Conectividade S.A.** — dependem de uma frota pulverizada de veículos leves que percorrem rotas urbanas e rodoviárias diariamente. Sem instrumentação conectada, a gestão da frota enfrenta quatro gargalos operacionais recorrentes:

1. **Cegueira operacional entre vistoria e devolução:** o gestor só descobre excesso de velocidade, superaquecimento do motor ou colisão após o retorno do veículo ou após a chegada de multas e sinistros.
2. **Manutenção reativa e desgaste prematuro:** a ausência de incremento contínuo de quilometragem (*odômetro delta*) e de monitoramento térmico/bateria dificulta o cumprimento de revisões preventivas (ciclo de 10.000 km).
3. **Risco de segurança patrimonial e de campo:** em casos de uso indevido, furto ou emergência, não existe canal remoto imediato para acionar alerta sonoro ou bloquear a ignição do veículo parado/em segurança.
4. **Latência na resposta a incidentes:** colisões ou aproximações críticas em manobras não geram notificação instantânea para a torre de controle.

### 1.2 Solução Proposta — SGFrotas IoT
Para endereçar esse problema, foi projetada e implementada a camada **SGFrotas IoT**, integrando um nó embarcado simulado em **ESP32 (Wokwi Web / PlatformIO)** ao sistema web **SGFrotas** (**FastAPI + PostgreSQL + React**):

- **Borda Inteligente (Edge / ESP32):** lê continuamente 5 fontes de entrada (velocidade, temperatura/umidade, distância de obstáculo ultrassônico, tensão de bateria e botão de impacto), exibe diagnóstico local em display **OLED SSD1306** e executa **failsafe autônomo** (disparo intermitente de buzzer em condições críticas mesmo se o Wi-Fi/MQTT cair).
- **Mensageria Bidirecional (MQTT):** publica pacotes JSON de telemetria a cada 3 segundos, mantém presença confiável via **Last Will and Testament (LWT)** e recebe comandos remotos (`BLOQUEAR_IGNICAO`, `LIBERAR_IGNICAO`, `ATIVAR_BUZZER`, `DESATIVAR_BUZZER`, `PING`) com confirmação explícita (**ACK**).
- **Processamento e Persistência Resiliente (Backend FastAPI):** consome mensagens MQTT em *thread* dedicada (`IotService`), avalia 5 regras de alerta, atualiza o odômetro do veículo (`hodometro_atual`) no **PostgreSQL** (`Migration V6`) — com *fallback* automático em memória caso o banco esteja indisponível — e transmite eventos em tempo real via **Server-Sent Events (SSE)**.
- **Torre de Controle IoT (Frontend React):** painel interativo (`TelemetriaIotPage`) com seleção de placa (`VLC0A01`, `VLC0A02`, `VLC0A03`), gráficos *sparkline*, histórico de alertas/comandos, botões de atuação remota e simulador rápido para validação ponta a ponta.

---

## 2. Arquitetura da Solução

A arquitetura segue um fluxo desacoplado orientado a eventos em quatro camadas: **Dispositivo Embarcado → Conectividade Wi-Fi/MQTT → Processamento/Armazenamento → Visualização em Tempo Real**.

```mermaid
flowchart LR
    subgraph EDGE["1. Dispositivo ESP32 (Wokwi Web / PlatformIO)"]
        SENS["Sensores: DHT22 (GPIO 15), HC-SR04 (5/18), Pot. Vel (34), Pot. Bat (35), Botão Impacto (19)"]
        MCU["ESP32 DevKit v4 (Loop não-bloqueante + Failsafe Local)"]
        ACT["Atuadores: Relé (26), LED Bloq (27), LED MQTT (14), Buzzer (25), OLED SSD1306 (21/22)"]
        SENS --> MCU --> ACT
    end

    subgraph CONN["2. Conectividade Wi-Fi / MQTT"]
        BROKER["Broker MQTT (broker.hivemq.com:1883)<br/>Prefixo: sgfrotas/iot/velocetech"]
    end

    subgraph BACK["3. Processamento e Armazenamento"]
        API["FastAPI + IotService Worker<br/>(/api/v1/iot/* + Motor de Alertas)"]
        DB[("PostgreSQL (Migration V6)<br/>tb_iot_dispositivos<br/>tb_iot_telemetria<br/>tb_iot_comandos_alertas")]
        MEM["Fallback Resiliente em Memória"]
        API --> DB
        API -.->|"Se DB offline"| MEM
    end

    subgraph FRONT["4. Visualização e Controle"]
        UI["Dashboard React + Tailwind<br/>(TelemetriaIotPage + SSE / Polling 3s)"]
    end

    MCU -->|"Wi-Fi STA + JSON Telemetria (3s, QoS 0)<br/>Status LWT (QoS 1, Retained) + ACK"| BROKER
    BROKER -->|"Subscrição Wildcard (+/telemetria, +/status, +/ack)"| API
    API -->|"Comandos Remotos JSON (+/comandos)"| BROKER
    BROKER -->|"QoS 1"| MCU
    API -->|"REST JSON + SSE (/iot/stream)"| UI
    UI -->|"POST /iot/veiculos/{placa}/comandos<br/>POST /iot/telemetria (Simulador)"| API
```

### Fluxo de Dados Resumido
1. **Uplink (Telemetria):** `ESP32` → publica JSON no tópico `sgfrotas/iot/velocetech/veiculos/VLC0A01/telemetria` → `Broker MQTT` → `IotService` (FastAPI) → persiste em `tb_iot_telemetria` → avalia alertas em `tb_iot_comandos_alertas` → emite evento `telemetria` / `alerta` no stream SSE `/api/v1/iot/stream` → `TelemetriaIotPage` atualiza KPIs, *sparklines* e tabela sem recarregar a página.
2. **Downlink (Atuação Remota):** Gestor clica em **Bloquear Ignição** no Dashboard → `POST /api/v1/iot/veiculos/VLC0A01/comandos` → registra comando (`ENVIADO`) e publica JSON em `sgfrotas/iot/velocetech/veiculos/VLC0A01/comandos` → `ESP32` aciona o Relé (`GPIO 26`) e LED vermelho (`GPIO 27`) → publica confirmação em `.../ack` → Backend marca comando como `EXECUTADO` e notifica a UI via SSE (`ack`).
3. **Presença Confiável (LWT):** Ao conectar, o ESP32 registra *Last Will and Testament* em `.../status` (`{"status":"offline"}`, QoS 1, *retained*) e publica `online`. Se houver queda abrupta de energia ou rede, o broker publica automaticamente `offline`, gerando alerta `DISPOSITIVO_OFFLINE` no painel.

---

## 3. Sensores, Atuadores e Simulação Wokwi

O circuito embarcado foi modelado no arquivo `firmware/diagram.json` utilizando a placa `board-esp32-devkit-c-v4` e programado em C++/Arduino via PlatformIO (`firmware/src/main.cpp`).

### 3.1 Tabela Completa de Componentes e Pinagem Exata

| Categoria | Componente | ID / Tipo Wokwi | Pinos ESP32 | Faixa / Parâmetros | Justificativa Técnica da Escolha |
|---|---|---|---|---|---|
| **MCU** | ESP32 DevKit v4 | `esp` (`board-esp32-devkit-c-v4`) | Alimentação `3V3`, `5V`, `GND` | Dual-core, Wi-Fi 802.11 b/g/n integrado, ADC 12 bits | Baixo custo, Wi-Fi nativo dispensa shield externo, múltiplas GPIOs e suporte maduro a `PubSubClient` e Wokwi. |
| **Sensor** | Temperatura e Umidade | `dht1` (`wokwi-dht22`) | `SDA → GPIO 15` (`VCC 3V3`) | Leitura a cada `2000 ms`; alerta `> 95,0 °C` | Maior precisão e faixa térmica (`-40 a 80/125 °C` simulados) que o DHT11, ideal para monitorar superaquecimento de motor/cabine. |
| **Sensor** | Ultrassônico de Distância | `ultrasonic1` (`wokwi-hc-sr04`) | `TRIG → GPIO 5`, `ECHO → GPIO 18` (`VCC 5V`) | Timeout `30.000 µs` (fallback `400 cm`); alerta `< 25,0 cm` | Medição sem contato por tempo de voo acústico para detecção de obstáculo em manobras ou proximidade crítica traseira. |
| **Sensor (Analógico)** | Potenciômetro Velocidade | `pot_speed` (`wokwi-potentiometer`) | `SIG → GPIO 34` (ADC1, `VCC 3V3`) | ADC `0–4095` mapeado para `0,0–140,0 km/h` | Simula variação contínua do velocímetro/CAN em bancada virtual usando canal ADC1 (que não conflita com o Wi-Fi do ESP32, ao contrário do ADC2). |
| **Sensor (Analógico)** | Potenciômetro Bateria | `pot_battery` (`wokwi-potentiometer`) | `SIG → GPIO 35` (ADC1, `VCC 3V3`) | ADC `0–4095` mapeado para `10,50–14,40 V` | Permite testar em tempo real queda de tensão do alternador/bateria (`< 11,4 V`) sem hardware automotivo físico. |
| **Sensor (Digital)** | Botão de Impacto | `btn_impact` (`wokwi-pushbutton`) | `GPIO 19` (`INPUT_PULLUP` para `GND`) | Debounce `50 ms`; retenção (*latch*) `10.000 ms` | Simula sensor piezoelétrico/acelerômetro de colisão com tratamento de *debounce* por software e janela de retenção de 10s para garantir captura no ciclo MQTT de 3s. |
| **Atuador** | Módulo Relé de Ignição | `relay1` (`wokwi-relay-module`) | `IN → GPIO 26` (`VCC 5V`) | Acionamento digital (`HIGH` = bloqueado) | Representa o corte de partida/bomba de combustível comandado remotamente pela torre de controle; quando ativo, zera `delta_km`. |
| **Atuador** | Buzzer Piezoelétrico | `bz1` (`wokwi-buzzer`) | `+ → GPIO 25` (`- → GND`) | Tom `2000 Hz`, pulso alternado a cada `300 ms` | Alerta sonoro imediato na cabine por comando remoto (`ATIVAR_BUZZER`) ou *failsafe* autônomo local. |
| **Display** | OLED I2C 128×64 | `oled1` (`board-ssd1306`) | `SDA → GPIO 21`, `SCL → GPIO 22` (`0x3C`, `VCC 3V3`) | Atualização a cada `500 ms` | Diagnóstico visual embarcado de Wi-Fi, MQTT, estado da ignição, leituras e alertas mesmo sem acesso ao Serial Monitor. |
| **Indicador** | LED Vermelho (Bloqueio) | `led_lock` + `r_lock` (`220 Ω`) | `GPIO 27` | `HIGH` quando `ignitionLocked == true` | Feedback visual dedicado do estado do relé de bloqueio na bancada de testes. |
| **Indicador** | LED Verde (MQTT) | `led_mqtt` + `r_mqtt` (`220 Ω`) | `GPIO 14` | `HIGH` quando `mqttClient.connected()` | Sinaliza conectividade ativa com o broker MQTT para inspeção rápida no circuito. |

### 3.2 Lógica de *Failsafe* Embarcado e Arquitetura Não-Bloqueante
O firmware em `firmware/src/main.cpp` evita chamadas `delay()` no `loop()` principal, operando por agendamento temporal via `millis()`:
- `SENSOR_FAST_POLL_MS = 250 ms` (velocidade, bateria e ultrassônico);
- `DHT_POLL_MS = 2000 ms` (respeitando taxa mínima do DHT22);
- `OLED_REFRESH_MS = 500 ms`;
- `TELEMETRY_INTERVAL_MS = 3000 ms`;
- `WIFI_RETRY_MS = 5000 ms` e `MQTT_RETRY_MS = 5000 ms`.

Independentemente do backend, o método `updateFailsafe()` ativa o buzzer localmente se:
`speedKmh > 110.0` **OU** `temperatureC > 95.0` **OU** `distanceCm < 25.0` **OU** `impactDetected == true`.

---

## 4. Protocolos de Comunicação e Tecnologias

### 4.1 Pilha de Protocolos e Justificativa

| Camada | Protocolo / Tecnologia | Configuração no SGFrotas IoT | Papel na Arquitetura |
|---|---|---|---|
| **Enlace / Rede** | Wi-Fi IEEE 802.11 (`WiFi.mode(WIFI_STA)`) | SSID `Wokwi-GUEST` (demo) / configurável via `config.h` | Conectividade IP do ESP32 até o roteador/gateway com monitoramento de sinal (`WiFi.RSSI()`). |
| **Transporte / Mensageria** | **MQTT 3.1.1** sobre TCP (`1883`) | Broker `broker.hivemq.com:1883`; prefixo `sgfrotas/iot/velocetech` | Protocolo leve *publish/subscribe* adequado a microcontroladores e redes intermitentes. |
| **Qualidade de Serviço (QoS) & LWT** | **QoS 0** (telemetria/ACK) e **QoS 1 + Retained** (status LWT e comandos) | `topicStatus` retido com LWT `offline`; `topicCommands` assinado em QoS 1 | Telemetria periódica privilegia baixa sobrecarga (QoS 0), enquanto comandos e presença exigem garantia de entrega (QoS 1) e estado retido. |
| **Serialização** | **JSON UTF-8** | `ArduinoJson` v7 (`512 bytes` buffer) no ESP32; `Pydantic v2` no FastAPI | Interoperabilidade imediata, legibilidade em logs e validação estrita de tipos (`TelemetriaPayloadIn`). |
| **API de Aplicação** | **HTTP/REST** | FastAPI (`/api/v1/iot/*`) + OpenAPI/Swagger (`/docs`) | Consulta histórica, envio de comandos remotos (`POST /comandos`) e fallback HTTP de ingestão (`POST /telemetria`). |
| **Tempo Real Web** | **Server-Sent Events (SSE)** com fallback **Polling 3s** | `GET /api/v1/iot/stream` + `EventSource` no React | Empurra eventos (`telemetria`, `alerta`, `comando`, `status`, `ack`) unidirecionalmente ao navegador sobre HTTP padrão, com *keepalive* a cada 15s. |
| **Persistência** | **PostgreSQL 15+ / Flyway (`V6`)** + Fallback em Memória | Tabelas `tb_iot_dispositivos`, `tb_iot_telemetria`, `tb_iot_comandos_alertas` | Armazenamento relacional e de série temporal com índices compostos; garante disponibilidade contínua em ambiente acadêmico caso o banco externo falhe. |
| **Frontend** | **React 18 + Vite 5 + Tailwind CSS 3** | `TelemetriaIotPage.jsx`, `TelemetryMetricsGrid.jsx`, `SpeedAlertsCard.jsx` | Interface responsiva com *sparklines* SVG nativos (sem bibliotecas pesadas de gráficos) e painel de controle bidirecional. |

### 4.2 Contrato de Tópicos MQTT
Prefixo configurável (`MQTT_TOPIC_PREFIX=sgfrotas/iot/velocetech`):

1. `sgfrotas/iot/velocetech/veiculos/{PLACA}/telemetria` *(ESP32 → Backend)*
   - Payload: `device_id`, `placa`, `velocidade_kmh`, `temperatura_c`, `umidade_pct`, `distancia_obstaculo_cm`, `bateria_v`, `impacto_detectado`, `ignicao_bloqueada`, `buzzer_ativo`, `rssi_dbm`, `delta_km`, `uptime_s`.
2. `sgfrotas/iot/velocetech/veiculos/{PLACA}/status` *(ESP32 → Backend, QoS 1, Retained + LWT)*
   - Online: `{"device_id":"esp32-vlc0a01","placa":"VLC0A01","status":"online"}`
   - Offline (LWT): `{"device_id":"esp32-vlc0a01","placa":"VLC0A01","status":"offline"}`
3. `sgfrotas/iot/velocetech/veiculos/{PLACA}/comandos` *(Backend → ESP32, QoS 1)*
   - Payload: `{"comando_id":"<uuid>","acao":"BLOQUEAR_IGNICAO|LIBERAR_IGNICAO|ATIVAR_BUZZER|DESATIVAR_BUZZER|PING","origem":"DASHBOARD_GESTOR"}`
4. `sgfrotas/iot/velocetech/veiculos/{PLACA}/ack` *(ESP32 → Backend)*
   - Payload: `{"comando_id":"<uuid>","device_id":"esp32-vlc0a01","placa":"VLC0A01","acao":"...","executado":true,"ignicao_bloqueada":true,"buzzer_ativo":false}`

### 4.3 Endpoints REST e Regras de Alerta (`IotService`)
- `GET /api/v1/iot/status`: estado do broker MQTT, `storage_mode` (`postgresql` ou `memory_fallback`), total de dispositivos e alertas ativos.
- `GET /api/v1/iot/dispositivos`: lista de módulos ESP32 cadastrados e estado dos atuadores.
- `GET /api/v1/iot/telemetria?placa=VLC0A01&limit=40`: série temporal recente.
- `POST /api/v1/iot/telemetria`: ingestão direta HTTP (simulador ou contingência).
- `GET /api/v1/iot/alertas?limit=30`: histórico unificado de alertas e comandos.
- `POST /api/v1/iot/veiculos/{placa}/comandos`: despacho de comando remoto.
- `GET /api/v1/iot/stream`: canal SSE em tempo real.

Regras avaliadas no backend (`_evaluate_alert_rules`):
- `velocidade_kmh > 110` → `EXCESSO_VELOCIDADE` (`CRITICO`)
- `temperatura_c > 95` → `SUPERAQUECIMENTO` (`CRITICO`)
- `distancia_obstaculo_cm < 25` → `PROXIMIDADE_CRITICA` (`ALERTA`)
- `bateria_v < 11.4` → `BATERIA_BAIXA` (`ALERTA`)
- `impacto_detectado == true` → `COLISAO_IMPACTO` (`CRITICO`)

---

## 5. Testes Realizados e Resultados

> [!TIP]
> **Instrução para o Aluno:** Execute os comandos abaixo no seu ambiente antes da entrega e preencha os campos marcados com `[PREENCHER APÓS EXECUÇÃO]` e insira seus prints reais. Não inclua resultados fictícios.

### 5.1 Testes Automatizados de Backend (`pytest`)
Comando executado:
```powershell
pytest backend/tests/test_iot_telemetria.py -v
```
- **Cenários cobertos na suíte (`backend/tests/test_iot_telemetria.py`):**
  - Consulta de status (`GET /api/v1/iot/status`) e verificação do modo `memory_fallback`;
  - Listagem inicial dos 3 dispositivos (`VLC0A01`, `VLC0A02`, `VLC0A03`);
  - Ingestão de telemetria normal (`POST /api/v1/iot/telemetria`) sem disparo de falsos alertas;
  - Ingestão de telemetria crítica disparando os 5 tipos de alerta (`EXCESSO_VELOCIDADE`, `SUPERAQUECIMENTO`, `PROXIMIDADE_CRITICA`, `BATERIA_BAIXA`, `COLISAO_IMPACTO`);
  - Fluxo de comando remoto + confirmação ACK e eventos LWT.
- **Resultado observado:** `[PREENCHER: Ex.: X passed in Y.YYs — colar saída do terminal ou print]`.

### 5.2 Build e Validação de Design Tokens do Frontend (`vite build`)
Comando executado:
```powershell
npm run lint:tokens
npm run build
```
- **Resultado observado:** `[PREENCHER: colar saída do lint:tokens e do vite build]`.

### 5.3 Simulação Integrada Wokwi + MQTT + Dashboard React
Roteiro de evidências práticas realizadas:
1. **Inicialização no Wokwi Web:** circuito (`diagram.json`) + firmware (`main.cpp`) conectados a `Wokwi-GUEST` e `broker.hivemq.com:1883`; LED verde (`GPIO 14`) aceso e OLED exibindo `WiFi:OK`, `MQTT:ON`.
   - *Evidência:* `[INSERIR PRINT 1 — Circuito Wokwi em execução + Serial Monitor]`.
2. **Telemetria Contínua e Logs MQTT:** pacotes JSON recebidos pelo backend a cada 3 segundos e refletidos no painel `TelemetriaIotPage` com badge `SSE Tempo Real Ativo`.
   - *Evidência:* `[INSERIR PRINT 2 — Logs do Serial Monitor / Uvicorn MQTT + Tabela de Telemetria]`.
3. **Disparo de Alerta Crítico (Failsafe):** ajuste do potenciômetro de velocidade `> 110 km/h` (ou DHT22 `> 95 °C` / HC-SR04 `< 25 cm` / botão de impacto `GPIO 19`), ativando buzzer local e gerando alerta imediato no `SpeedAlertsCard`.
   - *Evidência:* `[INSERIR PRINT 3 — Alerta Crítico no OLED e no Dashboard]`.
4. **Atuação Remota Bidirecional (Bloqueio de Ignição):** clique em **Bloquear Ignição** no painel web, acionamento do relé (`GPIO 26`) e LED vermelho (`GPIO 27`) no Wokwi e confirmação `EXECUTADO` via tópico `/ack`.
   - *Evidência:* `[INSERIR PRINT 4 — Comando EXECUTADO no histórico + LED vermelho/relé ativo no Wokwi]`.

---

## 6. Limitações do Projeto e Melhorias Futuras

### 6.1 Limitações Conhecidas
1. **Ambiente Simulado vs. Hardware Automotivo Real:** sensores como velocidade e tensão de bateria foram simulados via potenciômetros analógicos (`GPIO 34` e `GPIO 35`) no Wokwi Web; em um veículo real seria necessário condicionamento de sinal (divisor resistivo protegido contra surtos automotivos de até 14,4–24 V) ou leitura direta do barramento veicular.
2. **Broker MQTT Público sem TLS na Demonstração:** para viabilizar execução imediata no Wokwi Web sem provisionamento de certificados em cada sessão, a configuração padrão utiliza `broker.hivemq.com:1883` em texto claro (isolado apenas por prefixo de tópico). Em produção, dados operacionais não devem trafegar sem criptografia.
3. **Ausência de Geolocalização Real e Buffer Offline Embarcado:** o protótipo foca em cinemática escalar (`velocidade_kmh` e `delta_km`) sem coordenadas GNSS (latitude/longitude) e não armazena quadros em flash/EEPROM durante quedas prolongadas de Wi-Fi.
4. **Desenvolvimento Individual (1 Integrante):** embora toda a pilha (*firmware*, banco de dados, API REST/MQTT e *frontend*) tenha sido integrada e validada, o escopo de testes de campo em múltiplos veículos simultâneos foi reduzido à simulação de 1 placa ativa no Wokwi combinada com injeção via API/CLI para as demais placas (`VLC0A02`, `VLC0A03`).

### 6.2 Melhorias Futuras
1. **Segurança em Transporte (MQTT sobre TLS/mTLS na porta 8883):** adoção de broker privado (Eclipse Mosquitto ou HiveMQ Cloud) com autenticação por usuário/senha, ACL por tópico de veículo e certificados X.509 embarcados no ESP32.
2. **Integração com Módulo GPS Real (ex.: NEO-6M via UART):** inclusão de latitude, longitude, *heading* e implementação de **geofencing** (cercas eletrônicas para alertar desvios de rota ou saída de área de atendimento).
3. **Leitura Direta OBD-II / Barramento CAN (MCP2515 / ELM327):** substituição dos potenciômetros por leitura real de RPM, velocidade da ECU, temperatura do líquido de arrefecimento e códigos de falha DTC.
4. **Buffer Circular Offline (LittleFS / NVS) e OTA:** persistência local temporária no ESP32 quando sem cobertura celular/Wi-Fi, com sincronização em lote após reconexão e atualização remota de firmware (*Over-The-Air*).
