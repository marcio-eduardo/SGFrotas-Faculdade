# Roteiro Prático de Gravação de Vídeo — SGFrotas IoT

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Internet das Coisas (`2026.2`)  
> **Aluno Responsável:** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  

> [!IMPORTANT]
> **Regras Obrigatórias do Vídeo (Item 2.5):**
> 1. **Duração exata:** entre **9 e 11 minutos** (alvo ideal: **09m45s – 10m15s**).
> 2. **Take único sem cortes:** grave do início ao fim sem edições que suprimam falas.
> 3. **Sem leitura de texto pronto:** use este arquivo apenas como **guia visual de ações e tópicos-chave**; fale de forma natural explicando suas decisões técnicas.

---

## 0. Setup Antes de Apertar "Gravar" (Checklist de Tela)

Deixe estas **4 janelas** prontas para alternar sem perder tempo:
1. **Aba/Janela 1 — PDF ou Relatório (`Relatorio_Tecnico_SGFrotas_IoT.pdf`):** aberto na página do **Diagrama de Arquitetura**.
2. **Aba/Janela 2 — Navegador Wokwi (`wokwi.com`):** circuito (`firmware/diagram.json`) + código (`firmware/src/main.cpp`) já carregados e com a simulação **rodando** (`WiFi:OK`, `MQTT:ON`, LED verde `GPIO 14` aceso).
3. **Aba/Janela 3 — Dashboard SGFrotas (`http://localhost:5174`):** logado e aberto na aba **Telemetria IoT**, placa **`VLC0A01`** selecionada e indicador **`SSE Tempo Real Ativo`** visível.
4. **Janela 4 — Terminal:** Backend rodando (`python backend/run.py`) em uma aba e comando `python -m pytest backend/tests/test_iot_telemetria.py -v` já executado (ou pronto para rodar) em outra aba.
5. **Cronômetro físico/celular:** fora da área gravada, para acompanhar o tempo em cada bloco.

---

## 1. Linha do Tempo Minuto a Minuto (10 minutos)

| Tempo | Bloco | O que mostrar na tela | O que explicar (em tópicos) |
|---|---|---|---|
| **00:00 – 01:15** | **1. Abertura & Problema** | Capa / Diagrama do Relatório | • Marcio da Silva Eduardo (`2017101545`), Engenharia da Computação, Projeto de Extensão em Internet das Coisas (`2026.2`).<br>• Problema real (frota *VeloceTech*): falta de visibilidade em rota, manutenção reativa e ausência de bloqueio/alerta imediato.<br>• Solução: acoplar uma *IoT Box* ESP32 ao **SGFrotas**. |
| **01:15 – 03:00** | **2. Arquitetura & Protocolos** | Diagrama de Blocos no Relatório + VS Code rápido | • Fluxo em 4 camadas: **ESP32 → Wi-Fi/MQTT → FastAPI/PostgreSQL V6 → React SSE**.<br>• Por que **MQTT**: leve, *pub/sub*, QoS 0 na telemetria (3s), QoS 1 + *retained* com **LWT** no status (`online`/`offline`) e **ACK** nos comandos.<br>• Persistência PostgreSQL (`tb_iot_*`) + *fallback* em memória para resiliência. |
| **03:00 – 05:15** | **3. Circuito Wokwi & Firmware** | Wokwi Web (circuito + `main.cpp` + Serial Monitor) | • Mostrar o **ESP32 DevKit v4** e cada componente:<br>  - `DHT22` (`GPIO 15`): temperatura e umidade;<br>  - `HC-SR04` (`TRIG 5 / ECHO 18`): distância de obstáculo;<br>  - `Potenciômetros` (`GPIO 34 / 35` ADC1): velocidade (`0–140 km/h`) e bateria (`10,5–14,4 V`) — explicar que ADC1 não conflita com Wi-Fi;<br>  - `Botão Impacto` (`GPIO 19`): colisão com debounce e retenção de 10s;<br>  - `Relé` (`GPIO 26`) + `LED Vermelho` (`GPIO 27`), `LED Verde MQTT` (`GPIO 14`), `Buzzer` (`GPIO 25`), `OLED SSD1306` (`21/22`).<br>• Mostrar no código o loop não-bloqueante (`millis()`) e a regra de *failsafe* autônomo local. |
| **05:15 – 08:45** | **4. Demo Ao Vivo (Fluxo Completo)** | Wokwi + Dashboard `Telemetria IoT` (lado a lado ou alternando) | **Passo 1 (Telemetria contínua):** ajustar velocidade para ~`65 km/h` no Wokwi → mostrar atualização no card, *sparkline* e tabela do Dashboard via SSE.<br>**Passo 2 (Failsafe + Alerta Crítico):** subir velocidade acima de `110 km/h` (ou apertar o botão de impacto no `GPIO 19` / reduzir HC-SR04 `< 25 cm`) → mostrar buzzer + `ALERTA: FAILSAFE!` no OLED **e** alerta `CRITICO` imediato no `SpeedAlertsCard`. Voltar para velocidade normal.<br>**Passo 3 (Comando Remoto + ACK):** no Painel de Controle Bidirecional, clicar em **Bloquear Ignição** → mostrar comando `ENVIADO` virando `EXECUTADO` após ACK → mostrar no Wokwi LED vermelho + Relé ativados, `IGN:BLOQ` no OLED e `delta_km = 0`. Depois clicar em **Liberar Ignição**.<br>**Passo 4 (Opcional, 20s):** mostrar troca de placa (`VLC0A02`) ou botão **Testar Buzzer / Ping**. |
| **08:45 – 10:00** | **5. Testes, Limitações & Encerramento** | Terminal (`pytest` / `npm run build`) + Guia GitHub | • Mostrar `pytest` (`9 passed`) e comentar o modo `memory_fallback`.<br>• Citar **2 limitações**: sensores simulados (em carro real exigiria CAN/OBD-II + divisor protegido) e broker público sem TLS na demo.<br>• Citar **2 melhorias futuras**: MQTT com TLS/mTLS (porta 8883) e GPS NEO-6M para *geofencing*.<br>• Agradecer e encerrar entre **09:45 e 10:15**. |

---

## 2. Checagem Pós-Gravação (Antes de Subir no AVA)

- [ ] Duração final do vídeo está entre **09:00 e 11:00**?
- [ ] Áudio limpo e texto legível (720p/1080p)?
- [ ] Nenhum corte de edição suprimindo falas?
- [ ] Upload no Google Drive / OneDrive configurado como **"Qualquer pessoa com o link"**?
- [ ] Link testado e reproduzindo normalmente em **janela anônima**?
