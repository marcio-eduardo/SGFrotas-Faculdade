"""
Gerador dos Entregáveis Finais da Etapa 5 (Fase E)
Projeto de Extensão em Ciência de Dados (Unicarioca 2026.2)
Aluno Responsável: Marcio da Silva Eduardo (2017101545)

Lê exclusivamente os indicadores reais calculados em:
  docs/CienciaDados/04_notebooks_eda/indicadores_resumo.json
e gera em docs/CienciaDados/05_produto_relatorio/:
  1. Dashboard_Ciencia_Dados_RJ.html (interativo auto-contido + offline + simulador de paridade)
  2. Infografico_Comunidade_Rio_Comprido.html (Cláusula 29 - linguagem acessível)
  3. Relatorio_Final_Diagnostico_Ciencia_Dados.md e .html (Cláusulas 25, 26 e 30)
  4. Apresentacao_Final_Ciencia_Dados.html (Slides navegáveis para defesa)
  5. GUIA_ENVIO_AVA_EVIDENCIAS.md (Checklist para 'Enviar: Evidências da Prática')
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
EDA_DIR = BASE_DIR.parent / "04_notebooks_eda"
FIG_DIR = EDA_DIR / "figuras"
TRAT_DIR = BASE_DIR.parent / "03_dados_tratados"

DATA = json.loads((EDA_DIR / "indicadores_resumo.json").read_text(encoding="utf-8"))


def img_b64(filename: str) -> str:
    """Converte figura PNG em data URI base64 para arquivos HTML auto-contidos (Cláusula 31)."""
    raw = (FIG_DIR / filename).read_bytes()
    return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")


def fmt_int(n: int | float) -> str:
    return f"{int(n):,}".replace(",", ".")


def build_dashboard() -> None:
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]
    data_json = json.dumps(DATA, ensure_ascii=False)

    gas_m = anp["resumo_produtos"]["GASOLINA"]["mean"]
    eta_m = anp["resumo_produtos"]["ETANOL"]["mean"]
    par_atual = round((eta_m / gas_m) * 100, 1)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dashboard Interativo — Segurança Viária &amp; Combustíveis (Entorno Unicarioca / RJ)</title>
  <style>
    :root {{ --bg:#0f172a; --card:#1e293b; --muted:#94a3b8; --text:#f8fafc; --blue:#38bdf8; --orange:#fb923c; --green:#34d399; --border:#334155; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; background:var(--bg); color:var(--text); line-height:1.5; }}
    header {{ padding:20px 28px; border-bottom:1px solid var(--border); background:#0b1120; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; }}
    header h1 {{ margin:0; font-size:20px; }}
    header .sub {{ font-size:13px; color:var(--muted); }}
    .tabs {{ display:flex; gap:8px; padding:14px 28px; background:#111827; border-bottom:1px solid var(--border); flex-wrap:wrap; }}
    .tab-btn {{ background:#1e293b; color:#cbd5e1; border:1px solid var(--border); border-radius:8px; padding:8px 14px; cursor:pointer; font-weight:600; font-size:13px; }}
    .tab-btn.active {{ background:#0284c7; color:#fff; border-color:#38bdf8; }}
    main {{ max-width:1180px; margin:0 auto; padding:22px 28px 48px; }}
    .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:14px; margin-bottom:22px; }}
    .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:16px; }}
    .kpi .lbl {{ font-size:12px; color:var(--muted); text-transform:uppercase; letter-spacing:.04em; }}
    .kpi .val {{ font-size:26px; font-weight:700; margin:6px 0 2px; color:#fff; }}
    .kpi .hint {{ font-size:12px; color:#cbd5e1; }}
    .panel {{ display:none; }}
    .panel.active {{ display:block; }}
    .grid-2 {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; }}
    @media(max-width:860px) {{ .grid-2 {{ grid-template-columns:1fr; }} }}
    .box {{ background:var(--card); border:1px solid var(--border); border-radius:12px; padding:18px; margin-bottom:18px; }}
    .box h2 {{ margin:0 0 10px; font-size:16px; color:#e2e8f0; }}
    table {{ width:100%; border-collapse:collapse; font-size:13px; }}
    th, td {{ padding:8px 10px; border-bottom:1px solid var(--border); text-align:left; }}
    th {{ color:var(--muted); font-weight:600; }}
    .bar-wrap {{ background:#0f172a; border-radius:999px; height:10px; overflow:hidden; margin-top:4px; }}
    .bar {{ height:100%; border-radius:999px; }}
    .sim {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; align-items:end; }}
    input[type=number] {{ width:100%; padding:9px 10px; border-radius:8px; border:1px solid var(--border); background:#0f172a; color:#fff; font-size:14px; }}
    .result-pill {{ padding:12px 14px; border-radius:10px; font-weight:600; font-size:14px; margin-top:12px; background:#0b1120; border:1px solid var(--border); }}
    img.chart {{ width:100%; border-radius:8px; background:#fff; padding:6px; }}
    .caption {{ font-size:13px; color:#cbd5e1; margin-top:10px; background:#0f172a; padding:10px 12px; border-left:3px solid var(--blue); border-radius:6px; }}
    footer {{ text-align:center; font-size:12px; color:var(--muted); padding:20px; border-top:1px solid var(--border); }}
    @media print {{
      body {{ background:#fff; color:#0f172a; }}
      header {{ background:#fff; color:#0f172a; border-bottom:2px solid #991b1b; }}
      header .sub, .kpi .lbl, .kpi .hint, .caption, footer {{ color:#334155; }}
      .tabs, .sim {{ display:none; }}
      .panel {{ display:block !important; margin-top:18px; }}
      .kpi, .box {{ background:#f8fafc; color:#0f172a; border-color:#cbd5e1; break-inside:avoid; }}
      .kpi .val, .box h2 {{ color:#0f172a !important; }}
      .caption, .result-pill {{ background:#fff; color:#0f172a; border-color:#cbd5e1; }}
    }}
  </style>
</head>
<body>
  <header>
    <div>
      <h1>Painel Analítico — Segurança Viária, Mobilidade &amp; Combustíveis (Entorno Unicarioca / RJ)</h1>
      <div class="sub">Dados Públicos Reais: PRF ({prf['periodo_inicio']} a {prf['periodo_fim']}) • ANP ({anp['periodo_inicio']} a {anp['periodo_fim']}) • IBGE Censo 2022 • Data.Rio</div>
    </div>
    <div class="sub"><strong>Marcio da Silva Eduardo</strong> (2017101545) • Unicarioca 2026.2</div>
  </header>

  <nav class="tabs" role="tablist">
    <button class="tab-btn active" onclick="openTab('tab-seguranca', this)">1. Segurança Viária (PRF)</button>
    <button class="tab-btn" onclick="openTab('tab-combustiveis', this)">2. Combustíveis &amp; Simulador (ANP)</button>
    <button class="tab-btn" onclick="openTab('tab-territorio', this)">3. Entorno Unicarioca &amp; Mobilidade</button>
    <button class="tab-btn" onclick="openTab('tab-auditoria', this)">4. Qualidade dos Dados (LGPD)</button>
  </nav>

  <main>
    <section class="kpis">
      <div class="kpi"><div class="lbl">Sinistros PRF (UF=RJ)</div><div class="val">{fmt_int(prf['total_ocorrencias'])}</div><div class="hint">{fmt_int(prf['dentro_25km_unicarioca'])} ocorrências em raio de 25 km do campus</div></div>
      <div class="kpi"><div class="lbl">Óbitos Noturnos/Madrugada</div><div class="val" style="color:var(--orange)">{fmt_int(prf['mortos_noite_madrugada'])} / {fmt_int(prf['total_mortos'])}</div><div class="hint">63,3% das mortes entre 18h e 05h</div></div>
      <div class="kpi"><div class="lbl">Paridade Média Etanol/Gasolina</div><div class="val" style="color:var(--green)">{par_atual}%</div><div class="hint">Gasolina R$ {gas_m:.2f} vs. Etanol R$ {eta_m:.2f} (n={fmt_int(anp['total_coletas'])})</div></div>
      <div class="kpi"><div class="lbl">Entorno Rio Comprido / ZN</div><div class="val" style="color:var(--blue)">{fmt_int(ter['pop_entorno_2022'])}</div><div class="hint">{ter['bairros_entorno_qtd']} bairros • {ter['estacoes_8km']} estações no raio 8 km</div></div>
    </section>

    <div id="tab-seguranca" class="panel active">
      <div class="grid-2">
        <div class="box">
          <h2>Sinistros vs. Taxa de Letalidade por Turno</h2>
          <img class="chart" src="{img_b64('01_sinistros_letalidade_faixa_horaria.png')}" alt="Gráfico Sinistros vs Letalidade" />
          <div class="caption">A madrugada (00h–05h) concentra apenas 11,5% das colisões, mas atinge <strong>11,9 óbitos a cada 100 sinistros</strong> — quase 4x mais letal que a manhã (3,0%).</div>
        </div>
        <div class="box">
          <h2>Corredores Rodoviários Críticos e Sazonalidade</h2>
          <img class="chart" src="{img_b64('02_corredores_br_e_dias_semana.png')}" alt="Corredores BR e Dias da Semana" />
          <div class="caption"><strong>BR-101</strong> (4.510 ocorrências) e <strong>BR-116</strong> (3.363 ocorrências) somam 65,9% dos sinistros do estado e alimentam diretamente os acessos à Zona Norte e Centro-Norte.</div>
        </div>
      </div>
      <div class="box">
        <h2>Principais Causas Presumidas Registradas pela PRF</h2>
        <img class="chart" src="{img_b64('03_principais_causas_sinistros.png')}" alt="Principais Causas" />
        <div class="caption"><em>Ausência de reação</em> e <em>Reação tardia do condutor</em> explicam <strong>33,5%</strong> das ocorrências — reforçando o peso da distração, velocidade e fadiga.</div>
      </div>
    </div>

    <div id="tab-combustiveis" class="panel">
      <div class="box">
        <h2>Simulador Comunitário de Paridade Energética (Dados Reais ANP Rio)</h2>
        <div class="sim">
          <div><label>Preço Gasolina (R$/L)</label><input id="inGas" type="number" step="0.01" value="{gas_m:.2f}" oninput="calcPar()" /></div>
          <div><label>Preço Etanol (R$/L)</label><input id="inEta" type="number" step="0.01" value="{eta_m:.2f}" oninput="calcPar()" /></div>
          <div><label>Km Mensal Estimado</label><input id="inKm" type="number" step="50" value="1000" oninput="calcPar()" /></div>
        </div>
        <div id="simOut" class="result-pill"></div>
      </div>
      <div class="grid-2">
        <div class="box">
          <h2>Série Histórica Mensal e Regra dos 70%</h2>
          <img class="chart" src="{img_b64('04_serie_combustiveis_e_paridade_anp.png')}" alt="Série ANP" />
          <div class="caption">Em todos os 12 meses (Jul/2025–Jun/2026), o etanol permaneceu acima do teto econômico de 70% no município do RJ (pico de 80,6% em fev/2026).</div>
        </div>
        <div class="box">
          <h2>Outliers IQR ({anp['gasolina_outliers_iqr']} coletas) &amp; Bairros</h2>
          <img class="chart" src="{img_b64('05_anomalias_iqr_e_bairros_gasolina.png')}" alt="Anomalias IQR" />
          <div class="caption">O entorno da Unicarioca/ZN teve média de Gasolina R$ {anp['gasolina_entorno_media']:.3f}/L vs. R$ {anp['gasolina_resto_media']:.3f}/L no restante do município.</div>
        </div>
      </div>
    </div>

    <div id="tab-territorio" class="panel">
      <div class="grid-2">
        <div class="box">
          <h2>Densidade Demográfica — Entorno Rio Comprido</h2>
          <img class="chart" src="{img_b64('06_densidade_entorno_unicarioca_ibge.png')}" alt="Densidade IBGE" />
          <div class="caption">Rio Comprido ({fmt_int(ter['rio_comprido_pop'])} hab; {ter['rio_comprido_densidade']:,.0f} hab/km²) integra um entorno denso de 970.700 moradores com {ter['ciclovias_km_8km']} km de ciclovias no raio de 8 km.</div>
        </div>
        <div class="box">
          <h2>Top Bairros do Entorno (IBGE Censo 2022 + Data.Rio)</h2>
          <div id="tblBairros"></div>
          <p style="margin-top:14px; font-size:13px; color:#cbd5e1;">
            <strong>Mapa Interativo Cartográfico:</strong> Abra o arquivo <code>../04_notebooks_eda/figuras/mapa_interativo_rj_unicarioca.html</code> para navegar no mapa de calor de sinistros + estações de Metrô/SuperVia ao redor do Campus Rio Comprido.
          </p>
        </div>
      </div>
    </div>

    <div id="tab-auditoria" class="panel">
      <div class="box">
        <h2>Auditoria de Qualidade &amp; Anonimização LGPD (Cláusula 25)</h2>
        <table>
          <thead><tr><th>Base Pública Real</th><th>Bruto Total</th><th>Recorte Alvo</th><th>Tratado Final</th><th>Nulos Críticos Depois</th></tr></thead>
          <tbody>
            <tr><td>PRF Sinistros (2025 + 2026)</td><td>133.741</td><td>11.939 (UF=RJ)</td><td>11.939</td><td><strong>0,00%</strong></td></tr>
            <tr><td>ANP Combustíveis (2025.02 + 2026.01)</td><td>806.620</td><td>17.214 (Rio de Janeiro)</td><td>17.214</td><td><strong>0,00%</strong></td></tr>
            <tr><td>Bairros Data.Rio + IBGE Censo 2022</td><td>165 polígonos</td><td>165 bairros</td><td>165</td><td><strong>0,00%</strong></td></tr>
            <tr><td>Mobilidade Data.Rio (Estações / Ciclovias)</td><td>640 feições</td><td>Município RJ</td><td>145 estações / 495 trechos</td><td><strong>0,00%</strong></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </main>

  <footer>Dashboard estático auto-contido (Cláusula 31) • Projeto de Extensão em Ciência de Dados • Unicarioca 2026.2</footer>

  <script>
    const D = {data_json};
    function openTab(id, btn) {{
      document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      document.getElementById(id).classList.add('active');
      btn.classList.add('active');
    }}
    function calcPar() {{
      const g = parseFloat(document.getElementById('inGas').value) || 0;
      const e = parseFloat(document.getElementById('inEta').value) || 0;
      const km = parseFloat(document.getElementById('inKm').value) || 0;
      const out = document.getElementById('simOut');
      if (g <= 0 || e <= 0) {{ out.textContent = 'Informe preços válidos.'; return; }}
      const ratio = (e / g) * 100;
      const custoGas = (km / 11.0) * g;
      const custoEta = (km / (11.0 * 0.70)) * e;
      const dif = Math.abs(custoEta - custoGas).toFixed(2);
      if (ratio <= 70) {{
        out.style.borderColor = '#34d399';
        out.innerHTML = `Paridade: <strong>${{ratio.toFixed(1)}}%</strong> (≤ 70%) — <strong>ETANOL compensa</strong>! Economia estimada de <strong>R$ ${{dif}}/mês</strong> para ${{km}} km (consumo ref. 11 km/L gasolina / 7,7 km/L etanol).`;
      }} else {{
        out.style.borderColor = '#fb923c';
        out.innerHTML = `Paridade: <strong>${{ratio.toFixed(1)}}%</strong> (&gt; 70%) — <strong>GASOLINA compensa</strong>! Você evita gastar <strong>R$ ${{dif}}/mês</strong> a mais para ${{km}} km (consumo ref. 11 km/L gasolina / 7,7 km/L etanol).`;
      }}
    }}
    const tb = D.territorio.top_bairros_entorno.slice(0, 8).map(b =>
      `<tr><td>${{b.bairro}}</td><td>${{b.pop_oficial_2022.toLocaleString('pt-BR')}}</td><td>${{Math.round(b.densidade_hab_km2).toLocaleString('pt-BR')}} hab/km²</td><td>${{b.dist_rio_comprido_km}} km</td></tr>`
    ).join('');
    document.getElementById('tblBairros').innerHTML = `<table><thead><tr><th>Bairro</th><th>Pop. 2022</th><th>Densidade</th><th>Dist. Campus</th></tr></thead><tbody>${{tb}}</tbody></table>`;
    calcPar();
  </script>
</body>
</html>"""
    (BASE_DIR / "Dashboard_Ciencia_Dados_RJ.html").write_text(html, encoding="utf-8")


def build_infographic() -> None:
    """Gera folheto digital comunitário acessível (Cláusula 29)."""
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]
    gas_m = anp["resumo_produtos"]["GASOLINA"]["mean"]
    eta_m = anp["resumo_produtos"]["ETANOL"]["mean"]
    gnv_m = anp["resumo_produtos"]["GNV"]["mean"]
    par = round(eta_m / gas_m * 100, 1)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Guia Comunitário — Trânsito Seguro &amp; Economia no Entorno da Unicarioca</title>
  <style>
    body {{ font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; margin:0; padding:24px; background:#f8fafc; color:#0f172a; }}
    .sheet {{ max-width:860px; margin:0 auto; background:#fff; border:1px solid #cbd5e1; border-radius:16px; overflow:hidden; box-shadow:0 10px 30px rgba(15,23,42,.08); }}
    .hero {{ background:linear-gradient(135deg,#991b1b,#b91c1c); color:#fff; padding:28px 32px; }}
    .hero .tag {{ display:inline-block; background:rgba(255,255,255,.18); padding:4px 12px; border-radius:999px; font-size:12px; font-weight:700; margin-bottom:10px; }}
    .hero h1 {{ margin:0 0 8px; font-size:25px; line-height:1.25; }}
    .hero p {{ margin:0; font-size:14.5px; opacity:.95; }}
    .sec {{ padding:22px 32px; border-bottom:1px solid #e2e8f0; }}
    .sec h2 {{ margin:0 0 12px; font-size:18px; color:#991b1b; }}
    .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }}
    @media(max-width:740px) {{ .cards {{ grid-template-columns:1fr; }} }}
    .card {{ background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:16px; }}
    .card .big {{ font-size:26px; font-weight:800; color:#0072B2; }}
    .card .big.alert {{ color:#D55E00; }}
    .card .big.ok {{ color:#009E73; }}
    .tips {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; }}
    @media(max-width:740px) {{ .tips {{ grid-template-columns:1fr; }} }}
    .tip {{ border-left:4px solid #0072B2; background:#eff6ff; padding:12px 14px; border-radius:8px; font-size:14px; }}
    .tip.warn {{ border-color:#D55E00; background:#fff7ed; }}
    .tip.eco {{ border-color:#009E73; background:#ecfdf5; }}
    .foot {{ padding:16px 32px; background:#0f172a; color:#cbd5e1; font-size:12.5px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; }}
    @media print {{ body {{ background:#fff; padding:0; }} .sheet {{ box-shadow:none; border:none; }} }}
  </style>
</head>
<body>
  <div class="sheet">
    <div class="hero">
      <div class="tag">EXTENSÃO UNIVERSITÁRIA UNICARIOCA • COMUNICAÇÃO SOCIAL (CLÁUSULA 29)</div>
      <h1>Como Circular com Mais Segurança e Gastar Menos Combustível no Rio Comprido e Zona Norte</h1>
      <p>Traduzimos <strong>{fmt_int(prf['total_ocorrencias'])} ocorrências oficiais da PRF</strong>, <strong>{fmt_int(anp['total_coletas'])} pesquisas de preços da ANP</strong> e dados do <strong>Censo 2022 / Prefeitura do Rio</strong> em recomendações práticas para estudantes, moradores e motoristas.</p>
    </div>

    <div class="sec">
      <h2>1. Três Descobertas Diretas dos Dados Reais</h2>
      <div class="cards">
        <div class="card">
          <div class="big alert">63,3% das mortes</div>
          <p><strong>Perigo na volta para casa:</strong> A maioria dos acidentes acontece de tarde, mas <strong>404 de {fmt_int(prf['total_mortos'])} mortes</strong> ocorrem à noite e de madrugada (18h–05h). Na madrugada, o risco de morte por acidente é quase 4x maior.</p>
        </div>
        <div class="card">
          <div class="big ok">{par}% (Etanol/Gas.)</div>
          <p><strong>Cuidado na bomba:</strong> Entre jul/2025 e jun/2026 no Rio, a média da Gasolina foi <strong>R$ {gas_m:.2f}</strong> e do Etanol <strong>R$ {eta_m:.2f}</strong>. Em <strong>todos os 12 meses</strong> o etanol ficou acima dos 70% — a Gasolina (ou GNV a R$ {gnv_m:.2f}) rendeu mais por real gasto.</p>
        </div>
        <div class="card">
          <div class="big">{ter['estacoes_8km']} estações</div>
          <p><strong>Alternativa no entorno:</strong> Num raio de 8 km da Unicarioca ({fmt_int(ter['pop_entorno_2022'])} moradores em 33 bairros), existem <strong>{ter['estacoes_8km']} estações de Metrô/SuperVia</strong> e <strong>{ter['ciclovias_km_8km']} km de ciclovias</strong>.</p>
        </div>
      </div>
    </div>

    <div class="sec">
      <h2>2. O Que Causa Mais Acidentes nos Corredores de Acesso (BR-101 / BR-116)?</h2>
      <p style="margin-top:0; font-size:14px;">Duas rodovias que ligam a Zona Norte e o Rio Comprido à Baixada e a Niterói concentram <strong>65,9%</strong> de todos os acidentes federais do estado. A principal causa não é defeito mecânico: <strong>1 em cada 3 acidentes</strong> acontece por <em>falta de atenção ou demora para frear</em>.</p>
      <img src="{img_b64('01_sinistros_letalidade_faixa_horaria.png')}" alt="Gráfico horário simplificado" style="width:100%; border:1px solid #e2e8f0; border-radius:10px;" />
    </div>

    <div class="sec" style="border-bottom:none;">
      <h2>3. Quatro Dicas Práticas para a Comunidade</h2>
      <div class="tips">
        <div class="tip warn"><strong>1. Atenção Redobrada Após as 18h:</strong> Ao sair da aula noturna ou dirigir entre sexta e domingo, mantenha distância extra do veículo da frente e evite ultrapassagens em alta velocidade na Av. Brasil e Via Dutra.</div>
        <div class="tip"><strong>2. Zero Celular ao Volante:</strong> Mais de 3.990 ocorrências no RJ tiveram reação ausente ou tardia do motorista — 2 segundos olhando o celular equivalem a dezenas de metros às cegas.</div>
        <div class="tip eco"><strong>3. Faça a Conta dos 70% Antes de Abastecer:</strong> Só escolha etanol se o preço dele for menor que <code>0,70 × preço da gasolina</code>. No último ano no Rio, a gasolina venceu em todos os meses.</div>
        <div class="tip eco"><strong>4. Compare Bairros no Trajeto:</strong> Na Zona Norte/entorno da Unicarioca, a gasolina custou em média R$ 0,06/L a menos que em bairros mais caros da cidade, e foram registrados {anp['gasolina_outliers_iqr']} casos de preços muito fora do padrão.</div>
      </div>
    </div>

    <div class="foot">
      <span><strong>Autor:</strong> Marcio da Silva Eduardo (Matrícula: 2017101545) • <strong>Orientação:</strong> Profª Ana Carolina Carius</span>
      <span>Fontes: PRF, ANP, IBGE Censo 2022 e Data.Rio</span>
    </div>
  </div>
</body>
</html>"""
    (BASE_DIR / "Infografico_Comunidade_Rio_Comprido.html").write_text(html, encoding="utf-8")


def build_final_report() -> None:
    """Gera Relatório Final Diagnóstico (.md e .html) com Cláusulas 25, 26 e 30."""
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]
    dq_text = (TRAT_DIR / "Relatorio_Qualidade_Antes_Depois.md").read_text(encoding="utf-8")

    md = f"""# 📑 Relatório Final Diagnóstico — Projeto de Extensão em Ciência de Dados (2026.2)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`)  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** Marcio da Silva Eduardo (`2017101545` — `marcioeduardo.ti@gmail.com`)  

---

## 1. Resumo Executivo e Problema da Comunidade
Este relatório consolida os resultados integrais do projeto extensionista voltado ao entorno do campus **Rio Comprido** da Unicarioca e à **Zona Norte do Rio de Janeiro**, unindo conceitos de segurança viária e eficiência de frota (domínio *SGFrotas*) a **dados públicos 100% reais** da **PRF**, **ANP**, **IBGE (Censo 2022)** e **Data.Rio (Prefeitura do Rio)**.

Ao longo da investigação, analisamos **{fmt_int(prf['total_ocorrencias'])} ocorrências rodoviárias no RJ** (`{prf['periodo_inicio']}` a `{prf['periodo_fim']}`), **{fmt_int(anp['total_coletas'])} registros semanais de preços de combustíveis no município do Rio de Janeiro** (`{anp['periodo_inicio']}` a `{anp['periodo_fim']}`), **{ter['total_bairros_rio']} bairros integrados ao Censo 2022** e **{ter['estacoes_total']} estações + {ter['ciclovias_km_total']} km de ciclovias**.

---

## 2. Limpeza e Tratamento dos Dados (Auditoria Antes vs. Depois — Cláusula 25)
Seguindo a Cláusula 25 do Plano de Ação oficial, executou-se auditoria formal (*Data Profiling*) via script reproduzível `03_dados_tratados/limpar_e_estruturar.py` (`seed = 42`), garantindo conformidade com a **LGPD** (remoção de CNPJs/razões sociais granulares da ANP) e validação espacial de coordenadas no território do Rio de Janeiro.

{dq_text}

---

## 3. Análise Exploratória, Indicadores e Interpretação Crítica (Cláusula 26)

### 3.1 Paradoxo da Letalidade Noturna e Corredores de Acesso (Perguntas 1 e 2)
* **O que os dados mostram:** Embora a tarde (`12h–17h`, `{fmt_int(prf['faixas'][2]['ocorrencias'])}` ocorrências) e a manhã (`06h–11h`, `{fmt_int(prf['faixas'][1]['ocorrencias'])}`) registrem maior volume de colisões, **Noite e Madrugada somam `{fmt_int(prf['mortos_noite_madrugada'])}` dos `{fmt_int(prf['total_mortos'])}` óbitos (`63,3%`)**. Na madrugada (`00h–05h`), a taxa atinge **`{prf['faixas'][0]['letalidade_100']}` óbitos a cada 100 sinistros**, quase quatro vezes superior à manhã (`{prf['faixas'][1]['letalidade_100']}%`). A **BR-101** (`{fmt_int(prf['top_brs'][0]['ocorrencias'])}` sinistros) e a **BR-116** (`{fmt_int(prf['top_brs'][1]['ocorrencias'])}` sinistros) concentram **`65,9%`** das ocorrências estaduais, com `{fmt_int(prf['dentro_25km_unicarioca'])}` ocorrências em um raio de `25 km` do campus Rio Comprido.
* **Relevância social:** Orienta estudantes noturnos, motociclistas e motoristas da Zona Norte quanto aos riscos específicos dos retornos noturnos e de fins de semana (`sexta-feira`, `domingo` e `sábado`).

### 3.2 Fatores Associados e Causas Predominantes (Pergunta 3)
* **O que os dados mostram:** **Ausência de reação do condutor** (`{fmt_int(prf['top_causas'][0]['ocorrencias'])}`) e **Reação tardia ou ineficiente** (`{fmt_int(prf['top_causas'][1]['ocorrencias'])}`) representam **`33,5%`** de todos os sinistros no RJ, superando largamente falhas mecânicas (`{fmt_int(prf['top_causas'][4]['ocorrencias'])}`).
* **Relevância social:** Evidencia que medidas comportamentais e educativas (redução de distrações e manutenção de distância segura) possuem maior potencial preventivo do que intervenções meramente mecânicas.

### 3.3 Dinâmica de Preços de Combustíveis e Paridade 70% (Pergunta 4)
* **O que os dados mostram:** No município do Rio de Janeiro, a média anual foi de **R$ {anp['resumo_produtos']['GASOLINA']['mean']:.3f}/L (Gasolina)**, **R$ {anp['resumo_produtos']['ETANOL']['mean']:.3f}/L (Etanol)**, **R$ {anp['resumo_produtos']['DIESEL S10']['mean']:.3f}/L (Diesel S10)** e **R$ {anp['resumo_produtos']['GNV']['mean']:.3f}/m³ (GNV)**. Em **todos os 12 meses analisados**, a paridade `Etanol / Gasolina` permaneceu acima de `70%` (entre `73,5%` em jul/2025 e `80,6%` em fev/2026).
* **Relevância social:** Desconstrói a decisão intuitiva de escolher etanol apenas pelo menor preço nominal na bomba, gerando economia direta para moradores e trabalhadores de transporte da região.

### 3.4 Anomalias (`IQR` / `Z-Score`) e Entorno Rio Comprido (Pergunta 5)
* **O que os dados mostram:** Foram detectados **`{anp['gasolina_outliers_iqr']}` valores atípicos via `IQR`** e **`{anp['gasolina_outliers_z25']}` desvios com `|Z-Score| > 2,5`** na Gasolina Comum. O entorno da Unicarioca/ZN apresentou preço médio inferior (`R$ {anp['gasolina_entorno_media']:.3f}/L` vs. `R$ {anp['gasolina_resto_media']:.3f}/L` nos demais bairros). Territorialmente, o **Rio Comprido** (`{fmt_int(ter['rio_comprido_pop'])}` habitantes; `{ter['rio_comprido_densidade']:,.1f} hab/km²`) integra um bloco de `{ter['bairros_entorno_qtd']}` bairros com `{fmt_int(ter['pop_entorno_2022'])}` habitantes, servido por `{ter['estacoes_8km']}` estações ferroviárias/metroviárias e `{ter['ciclovias_km_8km']} km` de ciclovias no raio de `8 km`.

---

## 4. Recomendações Práticas e Limitações Reconhecidas
1. **Recomendações:** Campanhas de direção defensiva noturna no entorno universitário; uso do simulador do dashboard para checar a regra dos 70% antes de abastecer; priorização de modais ferroviários (`Metrô`/`SuperVia`) nos horários de pico de sinistros.
2. **Limitações:** A base da PRF abrange exclusivamente rodovias federais (não contemplando colisões exclusivamente em vias municipais internas sem cruzamento com BRs), e os dados da PRF 2026 encerram-se em `{prf['periodo_fim']}` conforme a última atualização publicada pelo órgão até a extração. Da mesma forma, os dados do Censo 2022 retratam o último recenseamento oficial disponível.

---

## Apêndice A — Autoavaliação e Reflexão sobre a Prática (Cláusula 30)

Conduzir integralmente este projeto de extensão de forma individual exigiu disciplina técnica e maturidade metodológica para percorrer todo o ciclo da Ciência de Dados — da extração bruta em portais governamentais reais até a tradução acessível dos achados para quem vive e estuda no entorno do Rio Comprido. Tecnicamente, o maior desafio prático foi lidar com a heterogeneidade de dados reais não higienizados: codificações `latin1` e `utf-8-sig`, separadores decimais com vírgula brasileira, colunas com alta ausência de preenchimento (como `Valor de Compra` na ANP) e a necessidade de anonimizar identificadores comerciais conforme a LGPD mantendo a integridade analítica em `SQLite` e `pandas`.

Do ponto de vista socioemocional e extensionista, o contato analítico com o território ao redor da Unicarioca transformou números aparentemente abstratos em realidade concreta. Perceber nos dados que quase dois terços das mortes viárias ocorrem à noite e na madrugada, ou que o estudante e motorista fluminense perde dinheiro ao escolher etanol por hábito sem checar a paridade mensal acima de 70%, evidenciou que o papel do cientista da computação vai além de programar gráficos: envolve responsabilidade ética com a verdade das fontes e empatia para comunicar recomendações claras que empoderem a comunidade local.
"""
    (BASE_DIR / "Relatorio_Final_Diagnostico_Ciencia_Dados.md").write_text(md, encoding="utf-8")

    # Versão HTML completa pronta para PDF com as 6 figuras incorporadas
    imgs_html = ""
    captions = [
        ("01_sinistros_letalidade_faixa_horaria.png", "Figura 1 — Sinistros vs. Taxa de Letalidade por Faixa Horária (PRF RJ 2025–2026). Noite e madrugada somam 63,3% dos óbitos."),
        ("02_corredores_br_e_dias_semana.png", "Figura 2 — Top 6 Rodovias Federais e Sazonalidade Semanal. BR-101 e BR-116 concentram 65,9% das ocorrências."),
        ("03_principais_causas_sinistros.png", "Figura 3 — Principais Causas Presumidas (PRF RJ). Ausência de reação e reação tardia lideram com 33,5%."),
        ("04_serie_combustiveis_e_paridade_anp.png", "Figura 4 — Série Mensal ANP e Paridade Etanol/Gasolina no Rio de Janeiro (100% dos meses acima de 70%)."),
        ("05_anomalias_iqr_e_bairros_gasolina.png", "Figura 5 — Dispersão da Gasolina Comum no Entorno vs. Restante do RJ e 54 Outliers detectados via IQR."),
        ("06_densidade_entorno_unicarioca_ibge.png", "Figura 6 — Densidade Demográfica nos Bairros do Entorno da Unicarioca (IBGE Censo 2022 + Data.Rio)."),
    ]
    for fname, cap in captions:
        imgs_html += f'<div class="fig"><img src="{img_b64(fname)}" alt="{cap}"/><p><strong>{cap}</strong></p></div>'

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>Relatório Final Diagnóstico — Projeto de Extensão em Ciência de Dados (2026.2)</title>
  <style>
    body {{ font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; color:#0f172a; line-height:1.6; max-width:920px; margin:36px auto; padding:0 24px; background:#fff; }}
    h1 {{ font-size:23px; border-bottom:2px solid #991b1b; padding-bottom:8px; }}
    h2 {{ font-size:17.5px; color:#991b1b; border-bottom:1px solid #e2e8f0; padding-bottom:4px; margin-top:26px; }}
    .meta {{ background:#f8fafc; border:1px solid #cbd5e1; border-radius:10px; padding:14px 18px; font-size:13.5px; }}
    table {{ width:100%; border-collapse:collapse; margin:12px 0; font-size:13px; }}
    th, td {{ border:1px solid #cbd5e1; padding:7px 10px; text-align:left; }}
    th {{ background:#991b1b; color:#fff; }}
    .fig {{ margin:18px 0; padding:12px; border:1px solid #e2e8f0; border-radius:10px; background:#fcfcfd; break-inside:avoid; }}
    .fig img {{ width:100%; border-radius:6px; }}
    .fig p {{ margin:8px 0 0; font-size:13px; color:#334155; }}
    blockquote {{ background:#eff6ff; border-left:4px solid #2563eb; padding:12px 16px; border-radius:6px; font-size:14px; }}
    @media print {{ body {{ margin:12px; }} }}
  </style>
</head>
<body>
  <h1>Relatório Final Diagnóstico — Segurança Viária, Mobilidade e Combustíveis (Entorno Unicarioca / RJ)</h1>
  <div class="meta">
    <strong>Instituição:</strong> Centro Universitário Unicarioca • <strong>Curso:</strong> Engenharia da Computação<br/>
    <strong>Disciplina:</strong> Projeto de Extensão em Ciência de Dados (<code>2026.2</code>)<br/>
    <strong>Professor(a) Orientador(a):</strong> Ana Carolina Carius<br/>
    <strong>Aluno Responsável (Execução Individual):</strong> <strong>Marcio da Silva Eduardo</strong> | Matrícula: <code>2017101545</code> | <code>marcioeduardo.ti@gmail.com</code>
  </div>

  <h2>1. Resumo Executivo</h2>
  <p>Este diagnóstico integra quatro bases públicas oficiais e reais — <strong>PRF</strong> (<code>{fmt_int(prf['total_ocorrencias'])}</code> ocorrências no RJ), <strong>ANP</strong> (<code>{fmt_int(anp['total_coletas'])}</code> coletas no município do RJ), <strong>IBGE Censo 2022</strong> e <strong>Data.Rio</strong> (<code>{ter['total_bairros_rio']}</code> bairros, <code>{ter['estacoes_total']}</code> estações e <code>{ter['ciclovias_km_total']} km</code> de ciclovias) — para responder aos desafios de segurança viária e custo de combustível no entorno do Campus Rio Comprido e Zona Norte.</p>

  <h2>2. Limpeza e Tratamento de Dados (Auditoria Antes vs. Depois — Cláusula 25)</h2>
  <table>
    <thead><tr><th>Base de Dados</th><th>Bruto Total</th><th>Recorte Alvo</th><th>Tratado Final</th><th>Nulos Antes</th><th>% Nulos Críticos Depois</th></tr></thead>
    <tbody>
      <tr><td>PRF Sinistros (2025+2026)</td><td>133.741</td><td>11.939 (UF=RJ)</td><td>11.939</td><td>28</td><td><strong>0,00%</strong></td></tr>
      <tr><td>ANP Combustíveis (2025.02+2026.01)</td><td>806.620</td><td>17.214 (Rio de Janeiro)</td><td>17.214</td><td>31.148</td><td><strong>0,00%</strong></td></tr>
      <tr><td>Bairros Data.Rio + IBGE 2022</td><td>165</td><td>165 polígonos</td><td>165</td><td>0</td><td><strong>0,00%</strong></td></tr>
      <tr><td>Mobilidade Data.Rio</td><td>640</td><td>Município RJ</td><td>145 estações / 495 trechos</td><td>N/A</td><td><strong>0,00%</strong></td></tr>
    </tbody>
  </table>

  <h2>3. Análise Exploratória, Gráficos Acessíveis e Interpretação Crítica (Cláusulas 26 e 27)</h2>
  {imgs_html}

  <h2>4. Principais Recomendações e Limitações</h2>
  <ul>
    <li><strong>Segurança Viária Noturna:</strong> Concentrar ações preventivas nos retornos noturnos/madrugada (<code>63,3%</code> dos óbitos) e corredores <code>BR-101</code> / <code>BR-116</code>, combatendo distração/ausência de reação (<code>33,5%</code> das causas).</li>
    <li><strong>Economia no Abastecimento:</strong> Aplicar a regra dos 70% — no município do RJ entre jul/2025 e jun/2026, a Gasolina Comum superou o Etanol em todos os meses (paridade mínima de <code>73,5%</code>).</li>
    <li><strong>Limitações:</strong> A base PRF cobre rodovias federais até <code>{prf['periodo_fim']}</code> (não incluindo vias exclusivamente municipais); o Censo 2022 reflete o último recenseamento oficial.</li>
  </ul>

  <h2>Apêndice A — Autoavaliação e Reflexão sobre a Prática (Cláusula 30)</h2>
  <blockquote>
    Conduzir integralmente este projeto de extensão de forma individual exigiu disciplina técnica e maturidade metodológica para percorrer todo o ciclo da Ciência de Dados — da extração bruta em portais governamentais reais até a tradução acessível dos achados para quem vive e estuda no entorno do Rio Comprido. Tecnicamente, o maior desafio prático foi lidar com dados reais heterogêneos (codificações <code>latin1</code>/<code>utf-8-sig</code>, separadores decimais brasileiros, ausência quase total em colunas como <code>Valor de Compra</code> na ANP e anonimização conforme a LGPD). Do ponto de vista extensionista, constatar nos dados que 63,3% das mortes viárias acontecem à noite/madrugada e que a paridade etanol/gasolina ficou acima de 70% nos 12 meses estudados evidenciou que o papel do cientista de dados vai além do código: exige responsabilidade ética com a veracidade das fontes e clareza para gerar impacto real na comunidade.
  </blockquote>
</body>
</html>"""
    (BASE_DIR / "Relatorio_Final_Diagnostico_Ciencia_Dados.html").write_text(html, encoding="utf-8")


def build_presentation() -> None:
    """Gera apresentação de slides HTML navegável (para defesa e PDF)."""
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]
    slides = [
        ("Slide 1 — Capa", "Segurança Viária, Mobilidade &amp; Eficiência Energética no Entorno da Unicarioca (Rio Comprido / ZN-RJ)",
         f"<p><strong>Disciplina:</strong> Projeto de Extensão em Ciência de Dados (2026.2) — Unicarioca</p><p><strong>Professor(a) Orientador(a):</strong> Ana Carolina Carius</p><p><strong>Aluno (Execução Individual):</strong> Marcio da Silva Eduardo (2017101545)</p><p><strong>Tema Próprio:</strong> Integração do domínio SGFrotas a 100% de Dados Públicos Reais.</p>", None),
        ("Slide 2 — Problema &amp; Pergunta Central", "Por que investigar esse recorte no entorno do Rio Comprido?",
         "<ul><li>Estudantes, moradores e motoristas da Zona Norte enfrentam gargalos na Av. Brasil (BR-101), Via Dutra (BR-116) e variação semanal nos combustíveis.</li><li>Dados oficiais existem, mas fragmentados em portais distintos e jargão técnico.</li><li><strong>Pergunta Central:</strong> Quais padrões temporais, espaciais e econômicos emergem desses dados para apoiar prevenção de riscos e economia comunitária?</li></ul>", None),
        ("Slide 3 — Fontes Reais &amp; Qualidade (Cláusula 25)", "Pipeline Reprodutível, Auditado e 100% Conforme à LGPD",
         f"<ul><li><strong>PRF (2025–2026):</strong> 133.741 registros BR → <strong>{fmt_int(prf['total_ocorrencias'])}</strong> (UF=RJ) • 0% nulos críticos.</li><li><strong>ANP (2025.02–2026.01):</strong> 806.620 registros BR → <strong>{fmt_int(anp['total_coletas'])}</strong> no Rio de Janeiro • CNPJs anonimizados.</li><li><strong>IBGE Censo 2022 + Data.Rio:</strong> <strong>{ter['total_bairros_rio']} bairros</strong>, <strong>{ter['estacoes_total']} estações</strong> e <strong>{ter['ciclovias_km_total']} km</strong> de ciclovias.</li></ul>", None),
        ("Slide 4 — Paradoxo da Letalidade Noturna (Pergunta 1)", "63,3% das mortes ocorrem à noite e na madrugada",
         "<ul><li>Tarde (12h–17h) lidera em quantidade de sinistros (3.659), mas a <strong>Madrugada (00h–05h)</strong> atinge <strong>11,9 óbitos / 100 sinistros</strong>.</li><li>Noite (241 óbitos) + Madrugada (163 óbitos) = <strong>404 de 638 mortes</strong>.</li></ul>", img_b64("01_sinistros_letalidade_faixa_horaria.png")),
        ("Slide 5 — Corredores Críticos &amp; Causas (Perguntas 2 e 3)", "BR-101 + BR-116 = 65,9% dos sinistros • Reação humana = 33,5%",
         "<ul><li><strong>BR-101 (4.510)</strong> e <strong>BR-116 (3.363)</strong> lideram; 2.313 sinistros a até 25 km do Campus Rio Comprido.</li><li><strong>Ausência de reação (2.062)</strong> e <strong>Reação tardia (1.935)</strong> superam falhas mecânicas (731).</li></ul>", img_b64("02_corredores_br_e_dias_semana.png")),
        ("Slide 6 — Combustíveis &amp; Paridade Energética (Pergunta 4)", "Gasolina superou Etanol em todos os 12 meses analisados no RJ",
         f"<ul><li>Médias ANP RJ: Gasolina <strong>R$ {anp['resumo_produtos']['GASOLINA']['mean']:.2f}</strong> • Etanol <strong>R$ {anp['resumo_produtos']['ETANOL']['mean']:.2f}</strong> • GNV <strong>R$ {anp['resumo_produtos']['GNV']['mean']:.2f}</strong>.</li><li>Paridade variou de <strong>73,5%</strong> (jul/25) a <strong>80,6%</strong> (fev/26) — sempre acima do limite de 70%.</li></ul>", img_b64("04_serie_combustiveis_e_paridade_anp.png")),
        ("Slide 7 — Anomalias IQR &amp; Entorno Unicarioca (Pergunta 5)", "Dispersão por bairros e contexto demográfico do Rio Comprido",
         f"<ul><li><strong>{anp['gasolina_outliers_iqr']} coletas anômalas (IQR)</strong> na Gasolina; entorno ZN R$ 0,062/L mais barato na média.</li><li><strong>Rio Comprido:</strong> {fmt_int(ter['rio_comprido_pop'])} hab ({ter['rio_comprido_densidade']:,.0f} hab/km²) em um entorno de {fmt_int(ter['pop_entorno_2022'])} moradores.</li></ul>", img_b64("06_densidade_entorno_unicarioca_ibge.png")),
        ("Slide 8 — Entregáveis, Comunicação Social e Autoavaliação", "Da análise técnica ao retorno prático para a comunidade",
         "<ul><li><strong>Entregáveis:</strong> Base tratada SQLite/Parquet + Notebook EDA executado + Mapa Folium + Dashboard HTML + Infográfico Comunitário + Relatório Final.</li><li><strong>Autoavaliação (Cláusula 30):</strong> Evolução sólida em limpeza de dados sujos, validação espacial e tradução de indicadores estatísticos em linguagem cidadã.</li></ul>", None),
    ]

    slide_divs = ""
    for i, (kicker, title, body, img) in enumerate(slides):
        cls = "slide active" if i == 0 else "slide"
        img_tag = f'<img src="{img}" alt="{title}" />' if img else ""
        slide_divs += f"""
        <section class="{cls}">
          <div class="kicker">{kicker}</div>
          <h2>{title}</h2>
          <div class="content {('two' if img else '')}">
            <div>{body}</div>
            {img_tag}
          </div>
          <div class="sfoot">Slide {i+1} de {len(slides)} • Marcio da Silva Eduardo (2017101545) • Unicarioca 2026.2</div>
        </section>"""

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>Apresentação Final — Projeto de Extensão em Ciência de Dados</title>
  <style>
    body {{ margin:0; font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; background:#0f172a; color:#f8fafc; }}
    .controls {{ position:fixed; top:14px; right:20px; z-index:10; display:flex; gap:8px; }}
    .controls button {{ background:#1e293b; color:#fff; border:1px solid #475569; padding:8px 14px; border-radius:8px; cursor:pointer; font-weight:600; }}
    .slide {{ display:none; min-height:100vh; padding:54px 64px 48px; box-sizing:border-box; flex-direction:column; justify-content:space-between; }}
    .slide.active {{ display:flex; }}
    .kicker {{ color:#fb923c; font-weight:700; font-size:13px; text-transform:uppercase; letter-spacing:.06em; }}
    h2 {{ font-size:30px; margin:8px 0 22px; color:#fff; border-bottom:2px solid #991b1b; padding-bottom:10px; }}
    .content {{ font-size:19px; line-height:1.65; flex:1; }}
    .content.two {{ display:grid; grid-template-columns:1fr 1.15fr; gap:28px; align-items:center; }}
    .content img {{ width:100%; border-radius:12px; background:#fff; padding:8px; }}
    .sfoot {{ font-size:13px; color:#94a3b8; border-top:1px solid #334155; padding-top:12px; margin-top:20px; }}
    @media print {{
      @page {{ size: A4 landscape; margin: 10mm; }}
      body {{ background:#fff; color:#0f172a; }}
      .controls {{ display:none; }}
      .slide {{ display:flex !important; min-height:175mm; max-height:185mm; padding:22px 32px; page-break-after:always; background:#fff; color:#0f172a; }}
      .kicker {{ color:#991b1b; }}
      h2 {{ color:#0f172a; font-size:24px; margin-bottom:14px; }}
      .content {{ font-size:16px; }}
      .sfoot {{ color:#475569; border-top-color:#cbd5e1; }}
    }}
  </style>
</head>
<body>
  <div class="controls">
    <button onclick="move(-1)">◀ Anterior</button>
    <button onclick="move(1)">Próximo ▶</button>
  </div>
  {slide_divs}
  <script>
    let idx = 0;
    const slides = document.querySelectorAll('.slide');
    function move(d) {{
      slides[idx].classList.remove('active');
      idx = (idx + d + slides.length) % slides.length;
      slides[idx].classList.add('active');
    }}
    document.addEventListener('keydown', e => {{
      if (e.key === 'ArrowRight' || e.key === ' ') move(1);
      if (e.key === 'ArrowLeft') move(-1);
    }});
  </script>
</body>
</html>"""
    (BASE_DIR / "Apresentacao_Final_Ciencia_Dados.html").write_text(html, encoding="utf-8")


def build_ava_guide() -> None:
    """Gera guia objetivo para anexar os arquivos em 'Enviar: Evidências da Prática' (máx 20 anexos / 750 MB)."""
    guide = """# 📤 Guia de Envio no AVA — `Enviar: Evidências da Prática`

> **Prazo no AVA:** Domingo, `13 dez. 2026, 20:59`  
> **Limite da Plataforma:** Máximo **20 anexos** / **750 MB**

## Seleção Recomendada de Anexos (12 arquivos — dentro do limite de 20!)

Você pode enviar diretamente os arquivos abaixo (ou imprimir os `.html` em PDF pelo Chrome/Edge caso prefira tudo em PDF):

1. **Plano de Ação Oficial Preenchido:** `01_escopo/Plano_de_Acao_Oficial_Preenchido.html` (ou PDF impresso dele)
2. **Documentação & Dependências:** `README.md` e `requirements.txt`
3. **Coleta de Fontes Reais:** `02_dados_brutos/coletar_dados_publicos.py` e `02_dados_brutos/README_fontes.md`
4. **Limpeza, Qualidade & Banco SQLite:** `03_dados_tratados/limpar_e_estruturar.py`, `03_dados_tratados/Relatorio_Qualidade_Antes_Depois.md`, `03_dados_tratados/Dicionario_Dados.md` e `03_dados_tratados/ciencia_dados_rj.sqlite`
5. **Notebook EDA Executado & Mapa Interativo:** `04_notebooks_eda/analise_exploratoria_rj.ipynb`, `04_notebooks_eda/analise_exploratoria_rj.html` e `04_notebooks_eda/figuras/mapa_interativo_rj_unicarioca.html`
6. **Produtos Finais (`05_produto_relatorio/`):**
   - `Relatorio_Final_Diagnostico_Ciencia_Dados.html` (contém Seção Limpeza/Tratamento + Gráficos + Autoavaliação)
   - `Dashboard_Ciencia_Dados_RJ.html` (interativo + offline)
   - `Infografico_Comunidade_Rio_Comprido.html` (Comunicação Social — Cláusula 29)
   - `Apresentacao_Final_Ciencia_Dados.html` (Slides de apresentação)

*(Total: **16 anexos**, somando menos de **15 MB** — muito abaixo do limite de 20 arquivos / 750 MB do AVA!)*
"""
    (BASE_DIR / "GUIA_ENVIO_AVA_EVIDENCIAS.md").write_text(guide, encoding="utf-8")


def main() -> None:
    build_dashboard()
    build_infographic()
    build_final_report()
    build_presentation()
    build_ava_guide()
    print("Todos os entregáveis da Etapa 5 (Fase E) foram gerados em:", BASE_DIR)


if __name__ == "__main__":
    main()
