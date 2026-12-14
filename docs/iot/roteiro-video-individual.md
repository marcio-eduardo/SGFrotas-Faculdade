# Roteiro de Apresentação em Vídeo — SGFrotas IoT

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Internet das Coisas (`2026.2`)  
> **Aluno Responsável:** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  

> [!IMPORTANT]
> **Regras Críticas do Vídeo (Item 2.5):**
> - **Duração alvo:** **10 minutos** (tolerância estrita entre **9 e 11 minutos**).
> - **Gravação contínua (sem cortes de edição):** grave em um único *take* contínuo, com tela compartilhada + câmera ligada (ou conforme orientação do professor).
> - **Proibido ler texto pronto da tela:** este roteiro contém **apenas tópicos-guia (*bullet points*)** para você falar de forma natural, explicando o sistema com segurança técnica.

---

## 1. Preparação Pré-Gravação (Checklist do Ambiente ao Vivo)

Antes de apertar **Gravar** (OBS Studio, Loom, Teams ou Meet), deixe tudo aberto e testado em janelas lado a lado ou abas fáceis de alternar:

- [ ] **Janela 1 — Diagrama/Arquitetura ou VS Code:** abra `README_IOT.md` ou `docs/iot/relatorio-tecnico-iot.md` (apenas para mostrar o diagrama de blocos rapidamente, nunca para ler parágrafos).
- [ ] **Janela 2 — Terminal Backend FastAPI:**
  - Execute `python backend/run.py` e confirme no log: `MQTT conectado em broker.hivemq.com:1883` (ou acesse `http://localhost:8000/api/v1/iot/status`).
- [ ] **Janela 3 — Navegador (Wokwi Web):**
  - Projeto carregado com `firmware/src/main.cpp` e `firmware/diagram.json`.
  - Simulação iniciada (**Start**), LED verde (`GPIO 14`) aceso e OLED mostrando `VLC0A01`, `WiFi:OK`, `MQTT:ON`.
- [ ] **Janela 4 — Navegador (Dashboard SGFrotas IoT):**
  - Execute `npm run dev`, acesse `http://localhost:5174` e entre na aba **Telemetria IoT**.
  - Confirme o selo verde **`SSE Tempo Real Ativo`**, Broker **`broker.hivemq.com:1883 Conectado`** e placa **`VLC0A01`** selecionada.
- [ ] **Janela 5 — Terminal Secundário (opcional, para mostrar testes):**
  - Tenha `pytest backend/tests/test_iot_telemetria.py -v` pronto para rodar ou já visível se houver tempo no bloco final.
- [ ] **Cronômetro visível:** deixe um relógio/cronômetro no celular fora da captura de tela para controlar a marca dos **10 minutos**.

---

## 2. Estrutura de Tempo (Alvo: 10 min | Faixa: 9–11 min)

| Bloco | Tempo | Duração | Foco Principal |
|---|---|---|---|
| **1. Abertura e Contexto** | `00:00 – 01:30` | 1m30s | Identificação, problema real (VeloceTech) e objetivo. |
| **2. Arquitetura e Stack** | `01:30 – 03:15` | 1m45s | Diagrama de blocos (ESP32 → MQTT → FastAPI/PostgreSQL V6 → React SSE). |
| **3. Circuito Wokwi e Firmware** | `03:15 – 05:30` | 2m15s | Sensores, atuadores, pinagem no Wokwi, loop não-bloqueante e *failsafe* local. |
| **4. Demonstração Ao Vivo (Fluxo Completo)** | `05:30 – 08:45` | 3m15s | Telemetria em tempo real → Alerta crítico → Bloqueio remoto do relé + ACK → Liberação. |
| **5. Testes, Limitações e Encerramento** | `08:45 – 10:00` | 1m15s | `pytest` + fallback resiliente, limitações, melhorias futuras e conclusão. |

---

## 3. Tópicos-Guia de Fala (NÃO ler texto corrido)

### Bloco 1 — Abertura e Problema (`00:00 – 01:30`)
- Apresentar seu nome, curso (Engenharia da Computação) e disciplina (Projeto de Extensão em IoT).
- Contextualizar o problema fora do ambiente acadêmico:
  - Cenário da frota **VeloceTech** (veículos técnicos em campo).
  - Dores reais: falta de visibilidade entre retirada e devolução, atraso em manutenção preventiva, demora para detectar colisão/superaquecimento e ausência de bloqueio remoto em emergência.
- Apresentar a ideia central do **SGFrotas IoT**: conectar um módulo embarcado ESP32 ao painel web de frotas com telemetria contínua e atuação bidirecional.

### Bloco 2 — Arquitetura e Tecnologias (`01:30 – 03:15`)
- Mostrar rapidamente o diagrama de blocos Mermaid (ou explicar olhando para as 4 camadas):
  1. **Borda (ESP32):** coleta sensores, protege com *failsafe* local e publica JSON via Wi-Fi.
  2. **Mensageria (MQTT):** `broker.hivemq.com:1883` com prefixo isolado `sgfrotas/iot/velocetech`, QoS 0 para telemetria contínua, QoS 1 + *retained* com **LWT** para presença (`status`) e comandos (`comandos`/`ack`).
  3. **Backend (FastAPI + PostgreSQL V6):** worker `IotService` em *thread* dedicada assina `+/telemetria`, `+/status` e `+/ack`, grava nas tabelas `tb_iot_dispositivos`, `tb_iot_telemetria` e `tb_iot_comandos_alertas` (com fallback automático em memória se o banco estiver fora) e empurra eventos via **SSE**.
  4. **Frontend (React + Tailwind):** `TelemetriaIotPage` recebe SSE em tempo real (com fallback automático para polling de 3s).

### Bloco 3 — Hardware Simulado no Wokwi e Firmware (`03:15 – 05:30`)
- Abrir a aba do **Wokwi** e apontar os componentes físicos no circuito (`diagram.json`):
  - **ESP32 DevKit v4** como controlador central.
  - **Potenciômetros (`GPIO 34` e `GPIO 35`, ADC1):** simulam velocidade (`0–140 km/h`) e tensão da bateria (`10,5–14,4 V`). Explicar brevemente por que ADC1 foi escolhido (não conflita com Wi-Fi).
  - **DHT22 (`GPIO 15`):** temperatura e umidade da cabine/motor.
  - **HC-SR04 (`TRIG 5`, `ECHO 18`):** distância de obstáculo para manobra.
  - **Botão vermelho (`GPIO 19`, `INPUT_PULLUP`):** simula impacto/colisão com debounce e retenção de 10 segundos.
  - **Atuadores:** Relé (`GPIO 26`) + LED vermelho (`GPIO 27`) para bloqueio de ignição; LED verde (`GPIO 14`) para status MQTT; Buzzer (`GPIO 25`) para alarme; OLED SSD1306 (`SDA 21 / SCL 22`) para status local.
- Destacar no Serial Monitor que o firmware roda em **loop não-bloqueante (`millis()`)** publicando a cada 3 segundos e monitorando regras de *failsafe* local.

### Bloco 4 — Demonstração Ao Vivo (`05:30 – 08:45`)
> **Dica:** Coloque Wokwi e Dashboard lado a lado (ou alterne de forma fluida sem cortes) para o professor ver a reação física virtual e a reação na tela web!

1. **Telemetria em Tempo Real:**
   - Ajustar o potenciômetro de velocidade no Wokwi para ~`60 km/h` e mostrar no Dashboard `VLC0A01` o card de velocidade, o *sparkline* atualizando via **SSE** e a linha nova na tabela inferior.
2. **Disparo de Alerta Crítico (Failsafe + Backend):**
   - Subir o potenciômetro de velocidade acima de `110 km/h` (ou reduzir distância no HC-SR04 para `< 25 cm`, ou apertar o botão de impacto no `GPIO 19`).
   - Mostrar 3 efeitos simultâneos:
     - **OLED no Wokwi** muda para `ALERTA: FAILSAFE!` (ou `ALERTA: IMPACTO!`) e o **Buzzer** pulsa;
     - **Card de Alertas (`SpeedAlertsCard`)** no Dashboard exibe o alerta `CRITICO` (`EXCESSO_VELOCIDADE` ou `COLISAO_IMPACTO`) em tempo real.
   - Voltar o potenciômetro para faixa normal (~`50 km/h`).
3. **Comando Remoto Bidirecional (Bloqueio de Ignição + ACK):**
   - No **Painel de Controle Bidirecional** do Dashboard, clicar em **`Bloquear Ignição`**.
   - Mostrar no Dashboard o comando criado com UUID (`ENVIADO`) e logo em seguida atualizado para **`EXECUTADO`** quando o ESP32 responde no tópico `/ack`.
   - Mostrar no **Wokwi**: LED vermelho (`GPIO 27`) aceso, módulo Relé (`GPIO 26`) ativado, OLED exibindo `IGN:BLOQ` e `delta_km` zerado no JSON.
   - Clicar em **`Liberar Ignição`** e confirmar que o relé/LED apagam e o card volta para **`LIBERADA`**.
4. *(Opcional se sobrar 20s)* Mostrar rapidamente o botão **Simulador Rápido / Teste em Tela** ou alternar para `VLC0A02` para mostrar a frota multi-veículo.

### Bloco 5 — Testes, Limitações e Encerramento (`08:45 – 10:00`)
- Mostrar rapidamente o resultado dos testes automatizados (`pytest backend/tests/test_iot_telemetria.py -v`) e explicar a arquitetura resiliente (`memory_fallback`).
- Citar **2 limitações honestas**:
  - Uso de potenciômetros/Wokwi em vez de barramento CAN/OBD-II automotivo real;
  - Broker público sem TLS nesta demonstração acadêmica (isolado por prefixo de tópico).
- Citar **2 evoluções futuras**:
  - MQTT com TLS/mTLS (porta 8883) e autenticação por certificado;
  - Módulo GPS real (NEO-6M) para *geofencing* + leitura CAN real.
- Agradecer e encerrar próximo de **09:45 – 10:15**.

---

## 4. Checklist Final do Link Público (Google Drive / OneDrive)

Após subir o vídeo gravado:

- [ ] **Duração verificada:** o arquivo final tem entre **9 min 00 s e 11 min 00 s**?
- [ ] **Sem cortes:** gravação contínua do início ao fim?
- [ ] **Áudio e resolução:** voz clara, sem ruído excessivo, texto dos terminais/dashboard legível (1080p ou 720p nítido)?
- [ ] **Permissão pública testada em Aba Anônima:**
  - **Google Drive:** *Compartilhar* → *Acesso geral* → **"Qualquer pessoa com o link"** (papel **Leitor**).
  - **OneDrive:** *Compartilhar* → *Configurações do link* → **"Qualquer pessoa com o link pode exibir"** (sem exigir login institucional).
  - **Teste obrigatório:** abra uma **janela anônima (Incognito/InPrivate)** no navegador, cole o link e confirme que o player reproduz o vídeo sem pedir senha ou solicitação de acesso.
