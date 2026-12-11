# SGFrotas IoT — Firmware ESP32 (Wokwi & PlatformIO)

Firmware ESP32 para telemetria veicular, detecção local de falhas (*failsafe*) e acionamento remoto via MQTT para o módulo **SGFrotas IoT** (placa `VLC0A01`, dispositivo `esp32-vlc0a01`).

## Mapa de Hardware e Pinos (`diagram.json`)

| Componente | Tipo Wokwi | Pino(s) ESP32 | Função |
|---|---|---|---|
| Sensor DHT22 | `wokwi-dht22` | `GPIO 15` | Temperatura (°C) e umidade (%) |
| Ultrassônico HC-SR04 | `wokwi-hc-sr04` | `TRIG GPIO 5`, `ECHO GPIO 18` | Distância de obstáculo (cm) |
| Potenciômetro Velocidade | `wokwi-potentiometer` | `GPIO 34` (ADC1) | Simula velocidade (`0` a `140 km/h`) |
| Potenciômetro Bateria | `wokwi-potentiometer` | `GPIO 35` (ADC1) | Simula tensão (`10.5` a `14.4 V`) |
| Botão de Impacto | `wokwi-pushbutton` | `GPIO 19` (`INPUT_PULLUP`) | Simula colisão/impacto (retém 10s) |
| Display OLED I2C | `board-ssd1306` | `SDA GPIO 21`, `SCL GPIO 22` | Status Wi-Fi/MQTT, sensores e alertas |
| Módulo Relé | `wokwi-relay-module` | `GPIO 26` | Atuador de bloqueio de ignição |
| LED Vermelho (Bloqueio) | `wokwi-led` | `GPIO 27` (resistor 220 Ω) | Indicador visual de ignição bloqueada |
| LED Verde (MQTT) | `wokwi-led` | `GPIO 14` (resistor 220 Ω) | Indicador de conexão MQTT ativa |
| Buzzer | `wokwi-buzzer` | `GPIO 25` | Alerta sonoro intermitente |

## Contrato MQTT (`broker.hivemq.com:1883`)

Prefixo padrão: `sgfrotas/iot/velocetech`

- **Telemetria (publicação a cada 3 s):**
  `sgfrotas/iot/velocetech/veiculos/VLC0A01/telemetria`
  Campos: `device_id`, `placa`, `velocidade_kmh`, `temperatura_c`, `umidade_pct`, `distancia_obstaculo_cm`, `bateria_v`, `impacto_detectado`, `ignicao_bloqueada`, `buzzer_ativo`, `rssi_dbm`, `delta_km`, `uptime_s`.
- **Status + LWT (retained, QoS 1):**
  `sgfrotas/iot/velocetech/veiculos/VLC0A01/status`
  Online: `{"device_id":"esp32-vlc0a01","placa":"VLC0A01","status":"online"}`
  LWT Offline: `{"device_id":"esp32-vlc0a01","placa":"VLC0A01","status":"offline"}`
- **Comandos (assinatura QoS 1):**
  `sgfrotas/iot/velocetech/veiculos/VLC0A01/comandos`
  JSON esperado: `{"comando_id":"...","acao":"BLOQUEAR_IGNICAO|LIBERAR_IGNICAO|ATIVAR_BUZZER|DESATIVAR_BUZZER|PING"}`
- **Confirmação / ACK (publicação):**
  `sgfrotas/iot/velocetech/veiculos/VLC0A01/ack`
  JSON: `{"comando_id":"...","device_id":"esp32-vlc0a01","placa":"VLC0A01","acao":"...","executado":true,"ignicao_bloqueada":false,"buzzer_ativo":false}`

## Failsafe Local

O buzzer dispara de forma intermitente automaticamente (independente de comando remoto) sempre que qualquer condição crítica ocorre:

- `velocidade_kmh > 110.0`
- `temperatura_c > 95.0`
- `distancia_obstaculo_cm < 25.0`
- `impacto_detectado == true`

Quando `ignicao_bloqueada == true`, `delta_km` é publicado como `0.0`.

## Como Executar no Wokwi Web (`wokwi.com`)

1. Acesse [wokwi.com](https://wokwi.com) e crie um projeto **ESP32 (Arduino)**.
2. Copie o conteúdo de `firmware/src/main.cpp` para a aba `sketch.ino`.
   - Não é necessário criar `config.h`: na ausência dele, o código usa os padrões seguros do Wokwi (`Wokwi-GUEST`, sem senha, `broker.hivemq.com:1883`).
3. Substitua o conteúdo da aba `diagram.json` pelo conteúdo de `firmware/diagram.json`.
4. Na aba **Library Manager**, adicione as bibliotecas:
   - `PubSubClient`
   - `ArduinoJson`
   - `DHT sensor library`
   - `Adafruit Unified Sensor`
   - `Adafruit SSD1306`
   - `Adafruit GFX Library`
5. Clique em **Start the simulation** e acompanhe o OLED e o Serial Monitor (`115200` baud).

## Como Executar com PlatformIO + VS Code

1. Abra a pasta `firmware/` no VS Code com a extensão **PlatformIO IDE** e **Wokwi Simulator**.
2. (Opcional, para hardware real ou broker privado) Copie `include/config.example.h` para `include/config.h` e ajuste suas credenciais locais. Nunca versione `include/config.h` com senhas reais.
3. Compile o firmware:
   ```bash
   pio run
   ```
4. Inicie a simulação pelo comando **Wokwi: Start Simulator** (usa `firmware/wokwi.toml` apontando para `.pio/build/esp32dev/firmware.bin` e `.elf`).
