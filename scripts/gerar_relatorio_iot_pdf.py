"""
Gerador do Relatório Técnico em HTML e PDF — SGFrotas IoT
Projeto de Extensão em Internet das Coisas (Engenharia da Computação)

Gera em entrega_iot/:
  - Relatorio_Tecnico_SGFrotas_IoT.html (auto-contido, diagramas SVG vetoriais e @media print)
  - Relatorio_Tecnico_SGFrotas_IoT.pdf  (exportado via Edge/Chrome headless)
"""

from __future__ import annotations

import base64
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT_DIR / "docs" / "iot" / "entrega_iot"
HTML_PATH = OUT_DIR / "Relatorio_Tecnico_SGFrotas_IoT.html"
PDF_PATH = OUT_DIR / "Relatorio_Tecnico_SGFrotas_IoT.pdf"

AUTOR_NOME = "Marcio da Silva Eduardo"
AUTOR_RA = "2017101545"
GITHUB_URL = "https://github.com/marcio-eduardo/SGFrotas-Faculdade/tree/entrega-iot"


def _embed_evidence_html(filename: str, caption: str, fallback_text: str) -> str:
    img_path = OUT_DIR / filename
    if img_path.exists():
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        return (
            '<figure class="evidence-figure">'
            f'<img src="data:image/png;base64,{b64}" alt="{caption}" />'
            f"<figcaption>{caption}</figcaption>"
            "</figure>"
        )
    return f'<div class="evidence-slot">{fallback_text}</div>'


def find_browser() -> str | None:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        shutil.which("msedge") or "",
        shutil.which("chrome") or "",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def build_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Relatório Técnico — SGFrotas IoT</title>
  <style>
    @page {{
      size: A4;
      margin: 16mm 15mm 18mm 15mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", Inter, -apple-system, BlinkMacSystemFont, sans-serif;
      color: #1e293b;
      background: #f1f5f9;
      line-height: 1.55;
      font-size: 13.5px;
    }}
    .page {{
      max-width: 900px;
      margin: 24px auto;
      background: #ffffff;
      padding: 36px 42px;
      border-radius: 10px;
      box-shadow: 0 6px 24px rgba(15, 23, 42, 0.08);
    }}
    .cover {{
      border-bottom: 3px solid #c2410c;
      padding-bottom: 20px;
      margin-bottom: 24px;
    }}
    .badge {{
      display: inline-block;
      background: #fff7ed;
      color: #c2410c;
      border: 1px solid #fdba74;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 10px;
    }}
    h1 {{
      margin: 4px 0 8px;
      font-size: 23px;
      line-height: 1.25;
      color: #0f172a;
    }}
    .subtitle {{
      margin: 0 0 14px;
      color: #475569;
      font-size: 14px;
    }}
    .meta-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 6px;
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 12px 16px;
      font-size: 12.5px;
    }}
    .meta-grid div strong {{ color: #0f172a; }}
    .notice {{
      margin: 16px 0;
      padding: 11px 14px;
      border-left: 4px solid #d97706;
      background: #fffbeb;
      border-radius: 4px;
      font-size: 12.5px;
      color: #78350f;
    }}
    h2 {{
      margin: 26px 0 10px;
      font-size: 17px;
      color: #0f172a;
      border-left: 4px solid #c2410c;
      padding-left: 10px;
      page-break-after: avoid;
    }}
    h3 {{
      margin: 16px 0 6px;
      font-size: 14px;
      color: #1e293b;
      page-break-after: avoid;
    }}
    p {{ margin: 0 0 10px; text-align: justify; }}
    ul, ol {{ margin: 6px 0 12px 20px; padding: 0; }}
    li {{ margin-bottom: 5px; }}
    code {{
      font-family: Consolas, "Courier New", monospace;
      background: #f1f5f9;
      color: #0f172a;
      padding: 1px 5px;
      border-radius: 4px;
      font-size: 12px;
    }}
    pre {{
      background: #0f172a;
      color: #e2e8f0;
      padding: 12px 14px;
      border-radius: 8px;
      font-size: 11.8px;
      overflow-x: auto;
      line-height: 1.45;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 10px 0 16px;
      font-size: 12px;
    }}
    th, td {{
      border: 1px solid #cbd5e1;
      padding: 7px 9px;
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background: #f8fafc;
      color: #0f172a;
      font-weight: 700;
    }}
    tr:nth-child(even) td {{ background: #fcfcfd; }}
    .diagram-box {{
      margin: 14px 0;
      padding: 14px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      background: #ffffff;
      text-align: center;
      page-break-inside: avoid;
    }}
    .diagram-caption {{
      font-size: 11.5px;
      color: #475569;
      margin-top: 8px;
    }}
    .evidence-slot {{
      border: 1.5px dashed #94a3b8;
      background: #f8fafc;
      border-radius: 8px;
      padding: 12px 14px;
      margin: 10px 0;
      font-size: 12px;
      color: #334155;
      page-break-inside: avoid;
    }}
    .evidence-figure {{
      margin: 12px 0;
      padding: 10px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      background: #f8fafc;
      text-align: center;
      page-break-inside: avoid;
    }}
    .evidence-figure img {{
      width: 100%;
      max-height: 440px;
      object-fit: contain;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      display: block;
      margin: 0 auto;
    }}
    .evidence-figure figcaption {{
      margin-top: 8px;
      font-size: 11.5px;
      color: #475569;
      font-weight: 600;
    }}
    .ok-pill {{
      display: inline-block;
      background: #dcfce7;
      color: #166534;
      border: 1px solid #86efac;
      padding: 1px 7px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }}
    .footer {{
      margin-top: 28px;
      padding-top: 12px;
      border-top: 1px solid #cbd5e1;
      font-size: 11.5px;
      color: #64748b;
      text-align: center;
    }}
    @media print {{
      body {{ background: #ffffff; }}
      .page {{
        max-width: none;
        margin: 0;
        padding: 0;
        box-shadow: none;
        border-radius: 0;
      }}
      table, .diagram-box, .notice {{ page-break-inside: avoid; }}
    }}
  </style>
</head>
<body>
  <div class="page">
    <header class="cover">
      <div class="badge">Projeto de Extensão em Internet das Coisas • Engenharia da Computação</div>
      <h1>SGFrotas IoT — Telemetria Veicular, Failsafe Local e Atuação Remota Bidirecional</h1>
      <p class="subtitle">Integração de nó embarcado ESP32 (Wokwi), mensageria MQTT 3.1.1, API FastAPI, PostgreSQL e Torre de Controle React em tempo real.</p>
      <div class="meta-grid">
        <div><strong>Instituição:</strong> Centro Universitário Unicarioca • <strong>Curso:</strong> Engenharia da Computação</div>
        <div><strong>Disciplina:</strong> Projeto de Extensão em Internet das Coisas (<code>2026.2</code>)</div>
        <div><strong>Aluno Responsável:</strong> <strong>{AUTOR_NOME}</strong> | Matrícula: <code>{AUTOR_RA}</code> | <code>marcioeduardo.ti@gmail.com</code></div>
        <div><strong>Cenário de Extensão:</strong> VeloceTech Serviços Técnicos &amp; Conectividade S.A.</div>
        <div><strong>Repositório GitHub:</strong> {GITHUB_URL}</div>
      </div>
    </header>

    <section>
      <h2>1. Descrição do Problema e Solução Proposta</h2>
      <h3>1.1 Problematização (Aplicabilidade Fora do Ambiente Acadêmico)</h3>
      <p>
        Empresas de assistência técnica e serviços de campo — representadas neste trabalho pelo cenário da
        <strong>VeloceTech Serviços Técnicos &amp; Conectividade S.A.</strong> — operam frotas pulverizadas em rotas
        urbanas e rodoviárias. Embora sistemas administrativos tradicionais registrem cadastros, multas e vistorias
        de retirada/devolução, a ausência de telemetria conectada cria quatro gargalos reais fora do ambiente acadêmico:
      </p>
      <ul>
        <li><strong>Falta de visibilidade em tempo real:</strong> excesso de velocidade, superaquecimento do motor ou quedas de bateria só são percebidos após o retorno do veículo ou ocorrência de pane.</li>
        <li><strong>Manutenção reativa:</strong> sem atualização contínua de quilometragem (<code>delta_km</code>), revisões preventivas (ciclo de 10.000 km) sofrem atrasos.</li>
        <li><strong>Resposta lenta a sinistros e manobras:</strong> impactos ou aproximações críticas em marcha à ré não geram alertas imediatos na torre de controle.</li>
        <li><strong>Ausência de atuação remota:</strong> não há canal direto para emitir alerta sonoro na cabine ou acionar um bloqueio seguro de ignição em emergências.</li>
      </ul>

      <h3>1.2 Solução Proposta — SGFrotas IoT</h3>
      <p>
        A solução acopla uma camada completa de Internet das Coisas ao sistema web <strong>SGFrotas</strong>,
        conectando um dispositivo embarcado simulado em <strong>ESP32 (Wokwi Web / PlatformIO)</strong> a um
        barramento <strong>MQTT</strong>, ao backend <strong>FastAPI + PostgreSQL</strong> (com <em>fallback</em> resiliente
        em memória) e ao painel <strong>React + Tailwind CSS</strong>. O dispositivo realiza leitura contínua de 5
        variáveis, protege o veículo localmente por meio de lógica autônoma de <em>failsafe</em> e executa comandos
        remotos enviados pelo gestor com confirmação explícita (<code>ACK</code>).
      </p>
    </section>

    <section>
      <h2>2. Arquitetura da Solução e Fluxo de Dados</h2>
      <p>
        O sistema segue o fluxo orientado a eventos em quatro estágios:
        <strong>Dispositivo Embarcado → Conectividade Wi-Fi/MQTT → Processamento/Armazenamento → Visualização e Controle</strong>.
      </p>

      <div class="diagram-box">
        <svg viewBox="0 0 820 210" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagrama de blocos da arquitetura SGFrotas IoT">
          <defs>
            <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
              <path d="M0,0 L8,4 L0,8 Z" fill="#334155"/>
            </marker>
            <marker id="arrow-orange" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
              <path d="M0,0 L8,4 L0,8 Z" fill="#c2410c"/>
            </marker>
          </defs>

          <!-- Bloco 1: Dispositivo -->
          <rect x="10" y="25" width="185" height="150" rx="10" fill="#fff7ed" stroke="#c2410c" stroke-width="2"/>
          <text x="102" y="47" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9a3412">1. DISPOSITIVO (BORDA)</text>
          <text x="102" y="65" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">ESP32 DevKit v4 (Wokwi)</text>
          <text x="102" y="85" text-anchor="middle" font-size="9.5" fill="#334155">Sensores: DHT22, HC-SR04,</text>
          <text x="102" y="99" text-anchor="middle" font-size="9.5" fill="#334155">Pot. Vel/Bat, Botão Impacto</text>
          <text x="102" y="119" text-anchor="middle" font-size="9.5" fill="#334155">Atuadores: Relé, Buzzer,</text>
          <text x="102" y="133" text-anchor="middle" font-size="9.5" fill="#334155">LEDs Status, OLED SSD1306</text>
          <rect x="28" y="145" width="149" height="20" rx="4" fill="#ffedd5" stroke="#fdba74"/>
          <text x="102" y="159" text-anchor="middle" font-size="9" font-weight="700" fill="#9a3412">Loop millis() + Failsafe Local</text>

          <!-- Bloco 2: Conectividade -->
          <rect x="235" y="45" width="150" height="110" rx="10" fill="#f0f9ff" stroke="#0284c7" stroke-width="2"/>
          <text x="310" y="67" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369a1">2. CONECTIVIDADE</text>
          <text x="310" y="86" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Broker MQTT 3.1.1</text>
          <text x="310" y="103" text-anchor="middle" font-size="9.5" fill="#334155">broker.hivemq.com:1883</text>
          <text x="310" y="119" text-anchor="middle" font-size="9" fill="#334155">Prefixo: sgfrotas/iot/velocetech</text>
          <text x="310" y="136" text-anchor="middle" font-size="9" font-weight="700" fill="#0369a1">QoS 0/1 + LWT Retained</text>

          <!-- Bloco 3: Backend + DB -->
          <rect x="425" y="20" width="185" height="160" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
          <text x="517" y="42" text-anchor="middle" font-size="11.5" font-weight="700" fill="#166534">3. PROCESSAMENTO / DB</text>
          <text x="517" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">FastAPI + IotService</text>
          <text x="517" y="77" text-anchor="middle" font-size="9.5" fill="#334155">Worker MQTT + Motor de Alertas</text>
          <text x="517" y="92" text-anchor="middle" font-size="9.5" fill="#334155">API /api/v1/iot/* + SSE Stream</text>
          <rect x="442" y="106" width="150" height="58" rx="6" fill="#dcfce7" stroke="#86efac"/>
          <text x="517" y="123" text-anchor="middle" font-size="9.5" font-weight="700" fill="#166534">PostgreSQL (Migration V6)</text>
          <text x="517" y="137" text-anchor="middle" font-size="8.8" fill="#14532d">tb_iot_dispositivos / telemetria</text>
          <text x="517" y="151" text-anchor="middle" font-size="8.8" fill="#14532d">+ Fallback Memória Resiliente</text>

          <!-- Bloco 4: Visualização -->
          <rect x="650" y="35" width="160" height="130" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
          <text x="730" y="58" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">4. VISUALIZAÇÃO</text>
          <text x="730" y="77" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0f172a">Dashboard React</text>
          <text x="730" y="96" text-anchor="middle" font-size="9.5" fill="#334155">TelemetriaIotPage.jsx</text>
          <text x="730" y="112" text-anchor="middle" font-size="9.5" fill="#334155">Sparklines + Alertas LWT</text>
          <text x="730" y="128" text-anchor="middle" font-size="9.5" fill="#334155">Controle Remoto Atuadores</text>
          <text x="730" y="146" text-anchor="middle" font-size="9" font-weight="700" fill="#c2410c">SSE Tempo Real (fallback 3s)</text>

          <!-- Setas Uplink / Downlink -->
          <line x1="195" y1="80" x2="233" y2="80" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
          <text x="214" y="73" text-anchor="middle" font-size="8.5" fill="#334155">Telemetria</text>

          <line x1="235" y1="125" x2="197" y2="125" stroke="#c2410c" stroke-width="1.8" marker-end="url(#arrow-orange)"/>
          <text x="216" y="138" text-anchor="middle" font-size="8.5" fill="#c2410c">Comandos</text>

          <line x1="385" y1="80" x2="423" y2="80" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
          <text x="404" y="73" text-anchor="middle" font-size="8.5" fill="#334155">Sub +/ack</text>

          <line x1="425" y1="125" x2="387" y2="125" stroke="#c2410c" stroke-width="1.8" marker-end="url(#arrow-orange)"/>
          <text x="406" y="138" text-anchor="middle" font-size="8.5" fill="#c2410c">Pub Cmd</text>

          <line x1="610" y1="80" x2="648" y2="80" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
          <text x="629" y="73" text-anchor="middle" font-size="8.5" fill="#334155">SSE/REST</text>

          <line x1="650" y1="125" x2="612" y2="125" stroke="#c2410c" stroke-width="1.8" marker-end="url(#arrow-orange)"/>
          <text x="631" y="138" text-anchor="middle" font-size="8.5" fill="#c2410c">POST Cmd</text>
        </svg>
        <div class="diagram-caption">Figura 1 — Diagrama de blocos e fluxo bidirecional de telemetria (uplink) e atuação remota (downlink) no SGFrotas IoT.</div>
      </div>

      <ul>
        <li><strong>Fluxo de Telemetria (Uplink):</strong> a cada <code>3000 ms</code>, o ESP32 publica um pacote JSON em <code>sgfrotas/iot/velocetech/veiculos/VLC0A01/telemetria</code>. O <code>IotService</code> valida via Pydantic, persiste na tabela <code>tb_iot_telemetria</code> (ou no buffer em memória), incrementa <code>hodometro_atual</code> em <code>tb_frota_veiculos</code> quando <code>delta_km &gt; 0</code>, avalia regras de alerta e notifica o navegador via SSE (<code>/api/v1/iot/stream</code>).</li>
        <li><strong>Fluxo de Comando (Downlink + ACK):</strong> ao acionar <em>Bloquear Ignição</em> ou <em>Ativar Buzzer</em> no painel React, o backend registra o evento em <code>tb_iot_comandos_alertas</code>, publica em <code>.../comandos</code> (QoS 1) e aguarda o retorno em <code>.../ack</code> para atualizar o status de <code>ENVIADO</code> para <code>EXECUTADO</code>.</li>
        <li><strong>Detecção de Queda (LWT):</strong> na conexão MQTT, o ESP32 registra mensagem <em>Last Will and Testament</em> retida em <code>.../status</code> (<code>{{"status":"offline"}}</code>); desconexões abruptas geram alerta automático <code>DISPOSITIVO_OFFLINE</code>.</li>
      </ul>
    </section>

    <section>
      <h2>3. Sensores, Atuadores e Ferramenta de Simulação (Wokwi)</h2>
      <p>
        O hardware foi modelado no simulador <strong>Wokwi</strong> (<code>firmware/diagram.json</code>) sobre a placa
        <code>board-esp32-devkit-c-v4</code> com firmware C++/Arduino em <code>firmware/src/main.cpp</code>.
      </p>
      <table>
        <thead>
          <tr>
            <th>Categoria</th>
            <th>Componente (Wokwi)</th>
            <th>Pinos ESP32</th>
            <th>Parâmetros / Limiares</th>
            <th>Justificativa da Escolha</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Controlador</td>
            <td>ESP32 DevKit v4 (<code>board-esp32-devkit-c-v4</code>)</td>
            <td>3V3, 5V, GND</td>
            <td>Wi-Fi 802.11 b/g/n, ADC 12 bits</td>
            <td>Wi-Fi integrado dispensa módulos externos e possui suporte maduro a <code>PubSubClient</code> e Wokwi.</td>
          </tr>
          <tr>
            <td>Sensor</td>
            <td>DHT22 (<code>wokwi-dht22</code>)</td>
            <td><code>GPIO 15</code> (3V3)</td>
            <td>Leitura 2s; alerta <code>&gt; 95,0 °C</code></td>
            <td>Maior precisão e faixa térmica que o DHT11 para monitorar superaquecimento do motor/cabine.</td>
          </tr>
          <tr>
            <td>Sensor</td>
            <td>Ultrassônico HC-SR04 (<code>wokwi-hc-sr04</code>)</td>
            <td><code>TRIG 5</code>, <code>ECHO 18</code> (5V)</td>
            <td>Timeout 30 ms; alerta <code>&lt; 25,0 cm</code></td>
            <td>Medição acústica sem contato para alerta de colisão/proximidade crítica em manobras.</td>
          </tr>
          <tr>
            <td>Sensor Analógico</td>
            <td>Potenciômetro Velocidade (<code>wokwi-potentiometer</code>)</td>
            <td><code>GPIO 34</code> (ADC1)</td>
            <td><code>0–140,0 km/h</code>; alerta <code>&gt; 110 km/h</code></td>
            <td>Simula variação contínua do velocímetro usando canal ADC1 (não conflita com o Wi-Fi do ESP32).</td>
          </tr>
          <tr>
            <td>Sensor Analógico</td>
            <td>Potenciômetro Bateria (<code>wokwi-potentiometer</code>)</td>
            <td><code>GPIO 35</code> (ADC1)</td>
            <td><code>10,50–14,40 V</code>; alerta <code>&lt; 11,4 V</code></td>
            <td>Permite validar alertas preventivos de falha elétrica / alternador em bancada virtual.</td>
          </tr>
          <tr>
            <td>Sensor Digital</td>
            <td>Botão de Impacto (<code>wokwi-pushbutton</code>)</td>
            <td><code>GPIO 19</code> (<code>INPUT_PULLUP</code>)</td>
            <td>Debounce 50 ms; retenção 10 s</td>
            <td>Simula sensor de colisão com trava temporal de 10s para garantir captura no ciclo MQTT de 3s.</td>
          </tr>
          <tr>
            <td>Atuador</td>
            <td>Módulo Relé (<code>wokwi-relay-module</code>) + LED Vermelho</td>
            <td>Relé <code>GPIO 26</code>; LED <code>GPIO 27</code></td>
            <td><code>HIGH</code> = ignição bloqueada</td>
            <td>Representa o corte remoto de partida pela Torre de Controle; zera o incremento de <code>delta_km</code>.</td>
          </tr>
          <tr>
            <td>Atuador</td>
            <td>Buzzer (<code>wokwi-buzzer</code>)</td>
            <td><code>GPIO 25</code></td>
            <td>2000 Hz, pulso 300 ms</td>
            <td>Alerta sonoro na cabine por comando remoto (<code>ATIVAR_BUZZER</code>) ou <em>failsafe</em> autônomo local.</td>
          </tr>
          <tr>
            <td>Display / Status</td>
            <td>OLED SSD1306 (<code>board-ssd1306</code>) + LED Verde</td>
            <td>I2C <code>SDA 21</code>, <code>SCL 22</code>; LED <code>GPIO 14</code></td>
            <td>End. <code>0x3C</code>, refresh 500 ms</td>
            <td>Exibe placa, Wi-Fi, MQTT, leituras e estado da ignição localmente sem depender do Serial Monitor.</td>
          </tr>
        </tbody>
      </table>
    </section>

    <section>
      <h2>4. Protocolos de Comunicação e Tecnologias Empregadas</h2>
      <table>
        <thead>
          <tr>
            <th>Camada / Função</th>
            <th>Tecnologia / Protocolo</th>
            <th>Configuração Aplicada</th>
            <th>Papel na Arquitetura</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Rede sem fio</td>
            <td>Wi-Fi IEEE 802.11 (STA)</td>
            <td><code>Wokwi-GUEST</code> (demo) / <code>config.h</code></td>
            <td>Conectividade IP do ESP32 até a Internet/broker com leitura de RSSI.</td>
          </tr>
          <tr>
            <td>Mensageria IoT</td>
            <td>MQTT 3.1.1 sobre TCP</td>
            <td><code>broker.hivemq.com:1883</code>, prefixo <code>sgfrotas/iot/velocetech</code></td>
            <td>Comunicação leve <em>publish/subscribe</em>: QoS 0 em telemetria/ACK e QoS 1 + Retained em status LWT e comandos.</td>
          </tr>
          <tr>
            <td>Payload</td>
            <td>JSON UTF-8</td>
            <td><code>ArduinoJson</code> v7 (ESP32) e <code>Pydantic v2</code> (FastAPI)</td>
            <td>Estrutura padronizada e validada estritamente na borda e no servidor.</td>
          </tr>
          <tr>
            <td>Backend &amp; Tempo Real</td>
            <td>Python FastAPI + HTTP/REST + SSE</td>
            <td>Rotas <code>/api/v1/iot/*</code> + stream <code>/iot/stream</code></td>
            <td>API tipada, regras de alerta e atualização reativa no navegador via Server-Sent Events (fallback polling 3s).</td>
          </tr>
          <tr>
            <td>Persistência</td>
            <td>PostgreSQL 15+ (Flyway <code>V6</code>) + Cache</td>
            <td><code>tb_iot_dispositivos</code>, <code>tb_iot_telemetria</code>, <code>tb_iot_comandos_alertas</code></td>
            <td>Histórico relacional integrado a <code>tb_frota_veiculos</code> com fallback automático em memória.</td>
          </tr>
          <tr>
            <td>Frontend Web</td>
            <td>React 18 + Vite 5 + Tailwind CSS 3</td>
            <td><code>TelemetriaIotPage.jsx</code> + design tokens centralizados</td>
            <td>Torre de controle responsiva com gráficos <em>sparkline</em> SVG nativos e despacho de comandos.</td>
          </tr>
        </tbody>
      </table>
    </section>

    <section>
      <h2>5. Testes Realizados e Resultados Obtidos</h2>
      <h3>5.1 Verificações Automatizadas Executadas no Projeto</h3>
      <table>
        <thead>
          <tr>
            <th>Verificação</th>
            <th>Comando Executado</th>
            <th>Resultado Observado</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Suíte IoT Backend (API + LWT + ACK + Regras)</td>
            <td><code>python -m pytest backend/tests/test_iot_telemetria.py -v</code></td>
            <td><strong>9 passed in 0.63s</strong> (validado em modo <code>memory_fallback</code> com <code>MQTT_ENABLED=false</code>).</td>
            <td><span class="ok-pill">PASSOU</span></td>
          </tr>
          <tr>
            <td>Design Tokens Frontend</td>
            <td><code>npm run lint:tokens</code></td>
            <td><strong>52 arquivos verificados em <code>src/</code></strong> (0 cores/estilos fora de <code>tailwind.config.js</code>).</td>
            <td><span class="ok-pill">PASSOU</span></td>
          </tr>
          <tr>
            <td>Build de Produção Frontend</td>
            <td><code>npm run build</code></td>
            <td><strong>1553 módulos transformados</strong>, bundle gerado em <strong>3.35s</strong> sem erros.</td>
            <td><span class="ok-pill">PASSOU</span></td>
          </tr>
          <tr>
            <td>Validação de Circuito Wokwi</td>
            <td><code>python -m json.tool firmware/diagram.json</code> + checagem de pinos</td>
            <td><strong>13 componentes</strong>, <strong>30 conexões</strong> válidas, <strong>0 pinos inválidos</strong>.</td>
            <td><span class="ok-pill">PASSOU</span></td>
          </tr>
          <tr>
            <td>Análise de Segurança (Módulos IoT)</td>
            <td><code>security_scan.py</code> em <code>firmware/</code>, <code>docs/iot/</code> e testes</td>
            <td><strong>0 segredos expostos</strong> e <strong>0 vulnerabilidades</strong> nos novos arquivos IoT.</td>
            <td><span class="ok-pill">PASSOU</span></td>
          </tr>
        </tbody>
      </table>

      <h3>5.2 Evidências da Execução Simulada (Wokwi Web + MQTT + Dashboard React)</h3>
      {_embed_evidence_html(
          "evidencia_wokwi_circuito.png",
          "Figura 1 — Circuito ESP32 no Wokwi Web conectado a Wokwi-GUEST e broker.hivemq.com:1883, com LED verde (GPIO 14) aceso, OLED SSD1306 (WiFi:OK, MQTT:ON, IGN:LIB) e Serial Monitor publicando telemetria JSON.",
          "<strong>[Espaço para Print 1 — Circuito Wokwi Web]:</strong> Salve em <code>docs/iot/entrega_iot/evidencia_wokwi_circuito.png</code>."
      )}
      {_embed_evidence_html(
          "evidencia_dashboard_telemetria.png",
          "Figura 2 — Painel TelemetriaIotPage recebendo pacotes reais do ESP32 no Wokwi Web via broker.hivemq.com:1883 e streaming SSE em tempo real (VLC0A01).",
          "<strong>[Espaço para Print 2 — Dashboard TelemetriaIotPage]:</strong> Capture o painel com SSE ativo e telemetria contínua."
      )}
      {_embed_evidence_html(
          "evidencia_alerta_bloqueio.png",
          "Figura 3 — Disparo de alerta crítico (COLISÃO/IMPACTO) e execução do comando remoto BLOQUEAR_IGNICAO confirmado pelo Wokwi via MQTT ACK (status EXECUTADO e IGNIÇÃO BLOQUEADA).",
          "<strong>[Espaço para Print 3 — Alerta Crítico &amp; Bloqueio Remoto]:</strong> Capture o Dashboard com alerta CRITICO e comando BLOQUEAR_IGNICAO EXECUTADO."
      )}
    </section>

    <section>
      <h2>6. Limitações do Projeto e Possíveis Melhorias Futuras</h2>
      <h3>6.1 Limitações Atuais</h3>
      <ul>
        <li><strong>Sensores simulados em bancada virtual:</strong> velocidade e bateria são simuladas via potenciômetros no Wokwi; em veículos reais é necessário condicionamento de tensão automotiva (12–24 V) ou interface CAN/OBD-II.</li>
        <li><strong>Broker MQTT público sem TLS na demonstração:</strong> utilizado <code>broker.hivemq.com:1883</code> com isolamento por prefixo de tópico para viabilizar execução direta no Wokwi Web sem gestão de certificados.</li>
        <li><strong>Ausência de GNSS real e buffer em flash:</strong> o protótipo calcula deslocamento escalar (<code>delta_km</code>) sem coordenadas GPS reais e sem fila offline persistida em memória flash no ESP32.</li>
        <li><strong>Escopo da bancada ao vivo:</strong> a simulação ao vivo no Wokwi opera sobre 1 nó ativo (<code>VLC0A01</code>), sendo as demais placas (<code>VLC0A02</code>, <code>VLC0A03</code>) exercitadas via simulador CLI/API.</li>
      </ul>

      <h3>6.2 Melhorias Futuras</h3>
      <ul>
        <li><strong>MQTT sobre TLS/mTLS (porta 8883):</strong> adoção de broker privado com autenticação por usuário/ACL e certificados X.509 embarcados no ESP32.</li>
        <li><strong>Módulo GPS (NEO-6M) e Geofencing:</strong> rastreamento de rota em mapa e alertas automáticos por saída de área operacional (ATP).</li>
        <li><strong>Integração OBD-II / Barramento CAN (MCP2515):</strong> leitura direta de RPM, temperatura real do líquido de arrefecimento e códigos DTC da ECU.</li>
        <li><strong>Buffer Offline (LittleFS) e OTA:</strong> armazenamento local durante perda de conectividade celular/Wi-Fi e atualização remota de firmware.</li>
      </ul>
    </section>

    <footer class="footer">
      SGFrotas IoT • Relatório Técnico — Projeto de Extensão em Internet das Coisas (Engenharia da Computação)
    </footer>
  </div>
</body>
</html>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML_PATH.write_text(build_html(), encoding="utf-8")
    print(f"HTML gerado: {HTML_PATH}")

    browser = find_browser()
    if not browser:
        raise RuntimeError("Navegador Edge/Chrome não encontrado para exportação PDF.")

    with tempfile.TemporaryDirectory(prefix="iot_pdf_profile_") as tmp_profile:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={tmp_profile}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={PDF_PATH}",
            HTML_PATH.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    if res.returncode != 0 or not PDF_PATH.exists():
        raise RuntimeError(f"Falha ao gerar PDF (code={res.returncode}): {res.stderr}")

    print(f"PDF gerado: {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
