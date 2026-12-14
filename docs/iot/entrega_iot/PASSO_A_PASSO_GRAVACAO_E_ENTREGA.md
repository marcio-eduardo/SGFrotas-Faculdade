# Passo a Passo Prático — Gravação do Vídeo, PDF Final e Entrega no AVA (SGFrotas IoT)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Internet das Coisas (`2026.2`)  
> **Aluno Responsável:** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> **Branch Git:** `entrega-iot` (`https://github.com/marcio-eduardo/SGFrotas-Faculdade/tree/entrega-iot`)  
> **Regras críticas do vídeo (Item 2.5):** duração entre **9 e 11 minutos** (alvo: `09:45 – 10:15`), **take único sem cortes** e **sem leitura de texto pronto na tela**.

---

## Parte 1 — Preparação do Ambiente (Antes de Gravar)

Deixe **4 abas/janelas prontas** antes de apertar **Gravar** (OBS Studio, Loom, Teams ou Clipchamp):

1. **Terminal 1 (Backend FastAPI + Worker MQTT):**
   ```powershell
   python backend\run.py
   ```
   Confirme no terminal ou em `http://localhost:8000/api/v1/iot/status` que o backend está de pé (`mqtt_connected: true`).

2. **Terminal 2 (Frontend React + Vite):**
   ```powershell
   npm run dev
   ```
   Abra `http://localhost:5174`, faça login (caso o Supabase esteja pausado no momento, ligue antes ou use a sessão local) e abra a aba **Telemetria IoT** com a placa **`VLC0A01`** selecionada e o selo **`SSE Tempo Real Ativo`**.

3. **Navegador — Wokwi Web (`https://wokwi.com`):**
   - Crie um projeto **ESP32 (Arduino)** em [wokwi.com/projects/new/esp32](https://wokwi.com/projects/new/esp32).
   - Na aba `sketch.ino`, cole o conteúdo de `firmware/src/main.cpp`.
   - Na aba `diagram.json`, cole o conteúdo de `firmware/diagram.json`.
   - Na aba **Library Manager** (`+`), adicione as 6 bibliotecas listadas em `firmware/platformio.ini`:
     - `PubSubClient`
     - `ArduinoJson`
     - `DHT sensor library`
     - `Adafruit Unified Sensor`
     - `Adafruit SSD1306`
     - `Adafruit GFX Library`
   - Clique em **Start the simulation** (`▶`) e confirme no OLED: `VLC0A01`, `WiFi:OK`, `MQTT:ON` e o LED verde (`GPIO 14`) aceso.

4. **Janela/Aba de Apoio (Relatório PDF + Terminal de Testes):**
   - Deixe `docs/iot/entrega_iot/Relatorio_Tecnico_SGFrotas_IoT.pdf` aberto na página do Diagrama de Arquitetura (página 2).
   - Deixe um terminal pronto com `python -m pytest backend\tests\test_iot_telemetria.py -v` para o final.
   - Coloque um **cronômetro no celular** (fora da tela gravada) para controlar os 10 minutos.

---

## Parte 2 — Roteiro da Gravação (10 Minutos, Take Único)

Use **apenas como lembrete de tópicos** (fale naturalmente olhando para o circuito/dashboard):

### 00:00 – 01:15 | Bloco 1: Abertura e Problema Real
- Diga seu nome (**Marcio da Silva Eduardo**), curso (**Engenharia da Computação**) e disciplina (**Projeto de Extensão em Internet das Coisas — 2026.2**).
- Explique o problema real no cenário da frota **VeloceTech**:
  - Entre a retirada e a devolução do veículo, a gestão fica "cega" quanto a velocidade excessiva, superaquecimento, bateria baixa, colisões e não consegue bloquear o veículo remotamente em caso de emergência ou furto.
- Resuma a solução: módulo embarcado ESP32 conectado em tempo real ao SGFrotas via MQTT, API FastAPI e painel React.

### 01:15 – 03:00 | Bloco 2: Arquitetura e Protocolos (Mostre o Diagrama no PDF)
- Mostre rapidamente o diagrama em 4 camadas no PDF:
  1. **Borda (ESP32):** lê sensores, executa *failsafe* local e publica telemetria JSON a cada 3 segundos.
  2. **Broker MQTT (`broker.hivemq.com:1883`):** prefixo `sgfrotas/iot/velocetech`; **QoS 0** na telemetria (baixa latência/sobrecarga) e **QoS 1 + Retained + LWT** no status (`online`/`offline`) e nos comandos/ACK.
  3. **Backend (`FastAPI` + `IotService` + `Migration V6`):** persiste em PostgreSQL (`tb_iot_dispositivos`, `tb_iot_telemetria`, `tb_iot_comandos_alertas`), possui `memory_fallback` automático e envia eventos em tempo real via **SSE**.
  4. **Frontend (`TelemetriaIotPage`):** recebe SSE em tempo real (com fallback automático para polling de 3 s).

### 03:00 – 05:15 | Bloco 3: Hardware no Wokwi e Firmware (`main.cpp`)
- Na aba do **Wokwi**, aponte os componentes no circuito:
  - **Potenciômetros (`GPIO 34` e `GPIO 35`, ADC1):** velocidade (`0–140 km/h`) e bateria (`10,5–14,4 V`) — explique que foi usado ADC1 para não conflitar com o Wi-Fi do ESP32.
  - **DHT22 (`GPIO 15`):** temperatura e umidade.
  - **HC-SR04 (`TRIG 5 / ECHO 18`):** distância de obstáculo.
  - **Botão vermelho (`GPIO 19`, `INPUT_PULLUP`):** simula impacto com debounce (`50 ms`) e retenção (`10 s`).
  - **Atuadores:** Relé (`GPIO 26`) + LED vermelho (`GPIO 27`) para bloqueio de ignição; LED verde (`GPIO 14`) para MQTT ativo; Buzzer (`GPIO 25`) para alarme; OLED SSD1306 (`SDA 21 / SCL 22`).
- Mostre rapidamente no `main.cpp` o **loop não-bloqueante (`millis()`)** sem `delay()` travando a rede e a função `updateFailsafe()` (dispara buzzer localmente mesmo se Wi-Fi/MQTT cair).

### 05:15 – 08:45 | Bloco 4: Demonstração Ao Vivo (Wokwi + Dashboard)
*(Dica: deixe Wokwi e Dashboard lado a lado ou alterne rapidamente)*
1. **Telemetria Contínua:** gire o potenciômetro de velocidade no Wokwi (ex.: ~`65–80 km/h`) e mostre o card, o gráfico *sparkline* e a tabela atualizando ao vivo no Dashboard via SSE.
2. **Failsafe + Alerta Crítico:** suba o potenciômetro acima de `110 km/h` (ou aperte o botão de impacto no `GPIO 19` / aproxime o HC-SR04 `< 25 cm`):
   - Mostre no **Wokwi**: OLED mudando para `ALERTA: FAILSAFE!` (ou `IMPACTO!`) e buzzer pulsando.
   - Mostre no **Dashboard**: card em vermelho + alerta `CRITICO` em **Alertas IoT & Histórico de Comandos**.
   - Volte o potenciômetro para faixa normal (~`50 km/h`).
3. **Atuação Remota Bidirecional (`BLOQUEAR_IGNICAO` + `ACK`):**
   - Clique em **Bloquear Ignição** no painel web.
   - Mostre no **Wokwi**: Relé (`GPIO 26`) e LED vermelho (`GPIO 27`) acendem, OLED mostra `IGN:BLOQ` e `delta_km` zera no Serial Monitor.
   - Mostre no **Dashboard**: confirmação do comando com status `EXECUTADO` e badge `IGNIÇÃO BLOQUEADA`.
   - Clique em **Liberar Ignição** e confirme o retorno ao normal.

### 08:45 – 10:00 | Bloco 5: Testes, Limitações, Melhorias e Encerramento
- Mostre no terminal `python -m pytest backend\tests\test_iot_telemetria.py -v` (`9 passed`) e `npm run build`.
- Cite **2 limitações atuais:**
  1. Potenciômetros/Wokwi simulam os sinais em vez de leitura direta de barramento CAN/OBD-II automotivo;
  2. Uso de broker MQTT público sem TLS na demonstração (isolado por prefixo de tópico).
- Cite **2 melhorias futuras:**
  1. MQTT com TLS/mTLS (porta `8883`) e autenticação por certificado;
  2. Módulo GPS real (`NEO-6M`) para *geofencing* e buffer offline em flash (`LittleFS`).
- Agradeça e finalize entre **09:45 e 10:15**.

---

## Parte 3 — Pós-Gravação (Upload, PDF, GitHub e AVA)

1. **Subir o vídeo e testar permissão pública:**
   - Faça upload no **Google Drive**, **OneDrive** ou **YouTube (Não Listado)**.
   - Marque **"Qualquer pessoa com o link pode visualizar"**.
   - **Obrigatório:** abra uma **janela anônima** do navegador, cole o link e confirme que o vídeo reproduz sem pedir login.

2. **Atualizar a capa do PDF com o link do vídeo (e print do Wokwi, se capturado):**
   - Se tirou um print da simulação no Wokwi Web, salve como `docs/iot/entrega_iot/evidencia_wokwi_circuito.png`.
   - Adicione a URL pública do vídeo em `docs/iot/pdf-envio-template.md` e em `scripts/gerar_relatorio_iot_pdf.py` (ou me envie o link que eu atualizo na hora) e execute:
     ```powershell
     python scripts\gerar_relatorio_iot_pdf.py
     ```
   - Confira o resultado final em `docs/iot/entrega_iot/Relatorio_Tecnico_SGFrotas_IoT.pdf`.

3. **Atualizar a branch `entrega-iot` no GitHub:**
   ```powershell
   git add docs/iot/ scripts/gerar_relatorio_iot_pdf.py
   git commit -m "docs(iot): adiciona evidencias, roteiro e relatorio PDF final"
   git push faculdade entrega-iot
   ```
   Abra `https://github.com/marcio-eduardo/SGFrotas-Faculdade/tree/entrega-iot` em **janela anônima** para confirmar visibilidade pública.

4. **Enviar no AVA:**
   - Submeta o arquivo `Relatorio_Tecnico_SGFrotas_IoT.pdf` completo (com capa preenchida, link público do GitHub, link público do vídeo e relatório técnico com prints) na atividade de envio da disciplina no AVA.
