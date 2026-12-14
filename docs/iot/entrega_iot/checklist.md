# Checklist de Entrega — SGFrotas IoT (Projeto de Extensão)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Internet das Coisas (`2026.2`)  
> **Aluno Responsável:** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> **Prazo informado no enunciado (Item 1.4):** `01/12/2026 às 23:59` *(verificar no AVA se há janela/prorrogação vigente)*.

---

## 1. O que JÁ FOI FEITO (Pronto no Workspace)

### Arquitetura, Banco de Dados & Backend
- [x] **Migration `V6`** criada em `db/migrations/V6__iot_telemetria_e_dispositivos.sql` (`tb_iot_dispositivos`, `tb_iot_telemetria`, `tb_iot_comandos_alertas` + seed `VLC0A01`, `VLC0A02`, `VLC0A03`).
- [x] **Modelos & Schemas** em `backend/app/models/iot.py` e `backend/app/schemas/iot.py` (`IotDispositivo`, `IotTelemetria`, `IotComandoAlerta`, `TelemetriaPayloadIn`, `ComandoRemotoIn`, `IotStatusOut`).
- [x] **Worker MQTT + Serviço Resiliente** em `backend/app/services/iot_mqtt_service.py` (cliente MQTT 3.1.1 com suporte a `paho-mqtt` e fallback `_StdlibMqttClient`, LWT online/offline, atualização de hodômetro, 5 regras de alerta e fallback automático `postgresql -> memory_fallback`).
- [x] **Endpoints REST & SSE** em `backend/app/api/v1/endpoints/iot.py` (`/api/v1/iot/status`, `/dispositivos`, `/telemetria`, `/alertas`, `/veiculos/{placa}/comandos`, `/stream`) integrados em `backend/app/api/v1/api.py` e `backend/app/main.py`.

### Firmware Embarcado & Simulação Wokwi
- [x] **Firmware ESP32** em `firmware/src/main.cpp` (loop não-bloqueante via `millis()`, Wi-Fi + MQTT com LWT e ACK, leitura de 5 sensores e *failsafe* autônomo local).
- [x] **Circuito Wokwi validado** em `firmware/diagram.json` (ESP32 DevKit v4, DHT22 `GPIO 15`, HC-SR04 `5/18`, Potenciômetros `34/35`, Botão Impacto `19`, Relé `26`, LEDs `27/14`, Buzzer `25`, OLED SSD1306 `21/22` — 13 peças, 30 conexões, 0 pinos inválidos).
- [x] **Configuração PlatformIO/Wokwi** em `firmware/platformio.ini`, `firmware/wokwi.toml`, `firmware/include/config.example.h` e `firmware/README.md`.

### Frontend Web (Dashboard SGFrotas)
- [x] **Cliente API IoT** em `src/services/api.js`.
- [x] **Componentes reativados** em `src/components/dashboard/TelemetryMetricsGrid.jsx` e `src/components/dashboard/SpeedAlertsCard.jsx`.
- [x] **Painel completo em tempo real** em `src/pages/TelemetriaIotPage.jsx` (SSE + fallback polling 3s, *sparklines* SVG, controle bidirecional de Relé/Buzzer/Ping e Simulador Rápido em tela).
- [x] **Navegação & Integração** em `src/components/layout/Sidebar.jsx`, `src/pages/DashboardPage.jsx` e `src/App.jsx`.

### Testes, Segurança, Exportação & Relatório Técnico
- [x] **Suíte de Testes** em `backend/tests/test_iot_telemetria.py` (`9 passed in 1.56s` em modo `memory_fallback`).
- [x] **Simulador CLI** em `scripts/simulador_mqtt_iot.py` (`--mode http|mqtt --trigger-alert`).
- [x] **Build & Tokens Frontend** validados (`npm run lint:tokens` com 0 violações em 52 arquivos; `npm run build` concluído em `3.63s`).
- [x] **Varredura de Segurança** executada nos módulos IoT (`0` achados em `firmware/`, `docs/iot/`, `test_iot_telemetria.py` e `simulador_mqtt_iot.py`).
- [x] **Script de Exportação Limpa** criado em `scripts/exportar_repo_iot.ps1`.
- [x] **Relatório Técnico Base + HTML/PDF** gerado em `entrega_iot/Relatorio_Tecnico_SGFrotas_IoT.html` e `entrega_iot/Relatorio_Tecnico_SGFrotas_IoT.pdf` (via `scripts/gerar_relatorio_iot_pdf.py`).

---

## 2. O que FALTA VOCÊ FAZER (Antes de Enviar no AVA)

### Passo A — Identificação & Autoria do Relatório (Item 2.4.1 / 4.2)
- [x] **Nome Completo (`Marcio da Silva Eduardo`)**, **Matrícula (`2017101545`)** e **link do GitHub (`entrega-iot`)** preenchidos em `scripts/gerar_relatorio_iot_pdf.py`, `docs/iot/relatorio-tecnico-iot.md` e `docs/iot/pdf-envio-template.md`.
- [ ] Revisar os textos discursivos com **suas próprias palavras** (garantindo domínio completo do conteúdo).
- [ ] *(Recomendado)* Após rodar o Wokwi Web ao vivo, capturar prints reais do circuito + Dashboard e incluí-los na Seção 5, rodando `python scripts/gerar_relatorio_iot_pdf.py` novamente para atualizar o PDF.

### Passo B — Teste Prático Ao Vivo (Item 1.5)
- [ ] Subir Backend (`python backend/run.py`) e Frontend (`npm run dev`).
- [ ] Abrir o [Wokwi Web](https://wokwi.com), carregar `firmware/diagram.json` + `firmware/src/main.cpp` (com as bibliotecas de `firmware/platformio.ini`).
- [ ] *(Dica anti-colisão)* Se desejar, definir um prefixo único de tópico em `MQTT_TOPIC_PREFIX` (`.env` e `main.cpp`).
- [ ] Confirmar na aba **Telemetria IoT** do Dashboard que os dados do Wokwi chegam ao vivo, o alerta crítico dispara acima de `110 km/h` e o botão **Bloquear Ignição** aciona o Relé (`GPIO 26`) + LED vermelho (`GPIO 27`) no Wokwi.

### Passo C — Publicação no GitHub (Item 2.3)
- [x] Branch dedicada `entrega-iot` publicada com 5 commits incrementais limpos em `https://github.com/marcio-eduardo/SGFrotas-Faculdade/tree/entrega-iot` (sem `.env`, `node_modules` ou pastas de outras disciplinas).
- [ ] Conferir em **janela anônima** se o repositório está público e acessível ao professor.

### Passo D — Gravação e Upload do Vídeo (Item 2.5)
- [ ] Gravar **9 a 11 minutos** contínuos (sem cortes e sem leitura de tela) seguindo `entrega_iot/roteiro_gravacao_video.md`.
- [ ] Subir no Google Drive ou OneDrive com permissão **"Qualquer pessoa com o link pode visualizar"**.
- [ ] **Testar o link em janela anônima** para garantir que abre sem pedir login.

### Passo E — Montagem do PDF Final e Envio no AVA (Itens 1.2, 2.6 e 2.7)
- [ ] Preencher a capa com **Nome Completo**, **Link do GitHub**, **Link Público do Vídeo** e anexar/unificar o **Relatório Técnico PDF** (conforme `docs/iot/pdf-envio-template.md`).
- [ ] Enviar na funcionalidade **"ENVIAR - Projeto de Extensão em Internet das Coisas"** no AVA.
