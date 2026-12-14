"""
Gerador do Arquivo Único Consolidado: Projeto_Finalizado_Ciencia_Dados.html -> .pdf
Reúne integralmente:
  - Identificação + Link Oficial do Repositório GitHub (Cláusula 24)
  - Contextualização, Pergunta Central e 5 Perguntas Secundárias
  - Metodologia, Fontes Reais e Arquitetura de Reprodutibilidade
  - Limpeza, Dicionário Resumido e Auditoria Antes vs. Depois (Cláusula 25)
  - Todas as 6 Figuras Acessíveis (Okabe-Ito) com Interpretação Crítica (Cláusulas 26–27)
  - Síntese Comunitária / Infográfico (Cláusula 29) e Visão do Dashboard (Cláusula 31)
  - Recomendações, Limitações e Autoavaliação Reflexiva (Cláusula 30)
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
EDA_DIR = BASE_DIR.parent / "04_notebooks_eda"
FIG_DIR = EDA_DIR / "figuras"
DATA = json.loads((EDA_DIR / "indicadores_resumo.json").read_text(encoding="utf-8"))

GITHUB_URL = "https://github.com/marcio-eduardo/SGFrotas-Faculdade/tree/entrega-main/docs/CienciaDados"


def img_b64(fname: str) -> str:
    return "data:image/png;base64," + base64.b64encode((FIG_DIR / fname).read_bytes()).decode("ascii")


def fmt_int(n: int | float) -> str:
    return f"{int(n):,}".replace(",", ".")


def main() -> None:
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]
    gas_m = anp["resumo_produtos"]["GASOLINA"]["mean"]
    eta_m = anp["resumo_produtos"]["ETANOL"]["mean"]
    die_m = anp["resumo_produtos"]["DIESEL S10"]["mean"]
    gnv_m = anp["resumo_produtos"]["GNV"]["mean"]
    par_media = round(eta_m / gas_m * 100, 1)

    figs = [
        (
            "01_sinistros_letalidade_faixa_horaria.png",
            "Figura 1 — Sinistros vs. Taxa de Letalidade por Faixa Horária (PRF RJ 2025–2026)",
            f"O que este dado diz: Embora Tarde ({fmt_int(prf['faixas'][2]['ocorrencias'])}) e Manhã ({fmt_int(prf['faixas'][1]['ocorrencias'])}) tenham maior volume de ocorrências, Noite e Madrugada somam {fmt_int(prf['mortos_noite_madrugada'])} dos {fmt_int(prf['total_mortos'])} óbitos (63,3%). Na madrugada (00h–05h), a taxa chega a {prf['faixas'][0]['letalidade_100']}% (quase 4x a da manhã). Relevância social: Alerta diretamente estudantes do turno noturno, motociclistas e condutores que retornam ao Rio Comprido e Zona Norte após as 18h.",
        ),
        (
            "02_corredores_br_e_dias_semana.png",
            "Figura 2 — Corredores Críticos (BRs) e Sazonalidade Semanal (PRF RJ)",
            f"O que este dado diz: Apenas BR-101 ({fmt_int(prf['top_brs'][0]['ocorrencias'])} sinistros; {prf['top_brs'][0]['mortos']} óbitos) e BR-116 ({fmt_int(prf['top_brs'][1]['ocorrencias'])}; {prf['top_brs'][1]['mortos']} óbitos) concentram 65,9% das ocorrências do estado, com pico de sexta a domingo e {fmt_int(prf['dentro_25km_unicarioca'])} sinistros num raio de 25 km da Unicarioca. Relevância social: Mapeia exatamente os eixos de chegada/saída (Av. Brasil e Via Dutra) utilizados pela comunidade da região.",
        ),
        (
            "03_principais_causas_sinistros.png",
            "Figura 3 — Principais Causas Presumidas de Sinistros (PRF RJ)",
            f"O que este dado diz: Ausência de reação do condutor ({fmt_int(prf['top_causas'][0]['ocorrencias'])}) e Reação tardia ou ineficiente ({fmt_int(prf['top_causas'][1]['ocorrencias'])}) explicam 33,5% de todos os sinistros, superando falhas mecânicas ({fmt_int(prf['top_causas'][4]['ocorrencias'])}). Relevância social: Mostra que ações educativas sobre distração, uso de celular e distância de seguimento reduzem mais riscos do que medidas exclusivamente mecânicas.",
        ),
        (
            "04_serie_combustiveis_e_paridade_anp.png",
            "Figura 4 — Série Mensal de Preços e Paridade Etanol / Gasolina no Rio de Janeiro (ANP)",
            f"O que este dado diz: Com base em {fmt_int(anp['total_coletas'])} coletas oficiais no município do Rio (Jul/2025–Jun/2026), a Gasolina teve média de R$ {gas_m:.2f}/L, o Etanol R$ {eta_m:.2f}/L, o Diesel S10 R$ {die_m:.2f}/L e o GNV R$ {gnv_m:.2f}/m³. Em todos os 12 meses a razão Etanol/Gasolina ficou acima de 70% (73,5% a 80,6%). Relevância social: Evita que moradores e motoristas de aplicativo escolham etanol acreditando economizar quando a Gasolina (ou GNV) compensou em todo o período.",
        ),
        (
            "05_anomalias_iqr_e_bairros_gasolina.png",
            "Figura 5 — Dispersão por Bairros e Detecção de Outliers (IQR e Z-Score)",
            f"O que este dado diz: Foram identificadas {anp['gasolina_outliers_iqr']} coletas atípicas pelo método IQR e {anp['gasolina_outliers_z25']} desvios extremos (|Z-Score| > 2,5) na Gasolina Comum. Os postos do Entorno Unicarioca/ZN tiveram média de R$ {anp['gasolina_entorno_media']:.3f}/L contra R$ {anp['gasolina_resto_media']:.3f}/L no restante do município. Relevância social: Permite comparar preços atípicos no trajeto diário.",
        ),
        (
            "06_densidade_entorno_unicarioca_ibge.png",
            "Figura 6 — Densidade Demográfica no Entorno da Unicarioca (IBGE Censo 2022 + Data.Rio)",
            f"O que este dado diz: O bairro Rio Comprido soma {fmt_int(ter['rio_comprido_pop'])} habitantes ({ter['rio_comprido_densidade']:,.0f} hab/km²) inserido em um recorte de {ter['bairros_entorno_qtd']} bairros adjacentes com {fmt_int(ter['pop_entorno_2022'])} moradores, servido por {ter['estacoes_8km']} estações ferroviárias/metroviárias e {ter['ciclovias_km_8km']} km de ciclovias no raio de 8 km. Relevância social: Contextualiza a demanda potencial de mobilidade segura e alternativas sobre trilhos.",
        ),
    ]

    figs_html = ""
    for fname, title, interp in figs:
        figs_html += f"""
        <div class="fig-box">
          <h3>{title}</h3>
          <img src="{img_b64(fname)}" alt="{title}" />
          <p class="interp">{interp}</p>
        </div>"""

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>Projeto Finalizado — Projeto de Extensão em Ciência de Dados (2026.2)</title>
  <style>
    body {{ font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #0f172a; line-height: 1.56; max-width: 920px; margin: 30px auto; padding: 0 22px; background: #fff; }}
    h1 {{ font-size: 23px; color: #0b1120; border-bottom: 2px solid #991b1b; padding-bottom: 8px; margin-bottom: 10px; }}
    h2 {{ font-size: 17px; color: #991b1b; border-bottom: 1px solid #e2e8f0; padding-bottom: 5px; margin-top: 24px; }}
    h3 {{ font-size: 14px; color: #1e293b; margin: 0 0 8px; }}
    .badge {{ display: inline-block; background: #fef2f2; color: #991b1b; border: 1px solid #fecaca; border-radius: 999px; padding: 2px 10px; font-size: 11.5px; font-weight: 700; margin-bottom: 8px; }}
    .meta {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 13px 17px; font-size: 13px; margin-bottom: 16px; }}
    .kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 14px 0; }}
    .kpi {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 10px 12px; }}
    .kpi .lbl {{ font-size: 11px; color: #475569; text-transform: uppercase; font-weight: 600; }}
    .kpi .val {{ font-size: 19px; font-weight: 800; color: #0f172a; margin: 3px 0; }}
    .kpi .sub {{ font-size: 11px; color: #334155; }}
    table {{ width: 100%; border-collapse: collapse; margin: 10px 0 16px; font-size: 12.5px; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 6px 9px; text-align: left; vertical-align: top; }}
    th {{ background: #991b1b; color: #fff; }}
    tr:nth-child(even) td {{ background: #f8fafc; }}
    .fig-box {{ border: 1px solid #e2e8f0; border-radius: 10px; padding: 12px; margin-bottom: 14px; background: #fcfcfd; break-inside: avoid; }}
    .fig-box img {{ width: 100%; border-radius: 6px; }}
    .interp {{ margin: 8px 0 0; font-size: 12.5px; color: #1e293b; background: #eff6ff; border-left: 3px solid #2563eb; padding: 8px 10px; border-radius: 4px; }}
    .tips {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 10px; }}
    .tip {{ background: #ecfdf5; border-left: 4px solid #009E73; padding: 9px 12px; border-radius: 6px; font-size: 12.5px; break-inside: avoid; }}
    .tip.warn {{ background: #fff7ed; border-color: #D55E00; }}
    blockquote {{ background: #f8fafc; border-left: 4px solid #991b1b; padding: 11px 15px; border-radius: 6px; font-size: 13px; margin: 12px 0; break-inside: avoid; }}
    code {{ font-family: "JetBrains Mono", Consolas, monospace; background: #f1f5f9; padding: 1px 4px; border-radius: 4px; font-size: 88%; }}
    @media print {{ body {{ margin: 12px; max-width: 100%; }} table, .kpi-grid, .meta {{ break-inside: avoid; }} }}
  </style>
</head>
<body>
  <span class="badge">Centro Universitário Unicarioca • Entrega Final Consolidada (Projeto Finalizado)</span>
  <h1>Ciência de Dados Aplicada à Segurança Viária, Mobilidade e Eficiência Energética no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ)</h1>

  <div class="meta">
    <strong>Instituição:</strong> Centro Universitário Unicarioca • <strong>Curso:</strong> Engenharia da Computação<br/>
    <strong>Disciplina:</strong> Projeto de Extensão em Ciência de Dados (<code>2026.2</code>) • <strong>Modalidade:</strong> Presencial / Híbrida<br/>
    <strong>Professor(a) Orientador(a):</strong> Ana Carolina Carius<br/>
    <strong>Aluno Responsável (Execução Individual):</strong> <strong>Marcio da Silva Eduardo</strong> | Matrícula: <code>2017101545</code> | <code>marcioeduardo.ti@gmail.com</code><br/>
    <strong>Repositório GitHub Reprodutível (Cláusula 24):</strong> <a href="{GITHUB_URL}">{GITHUB_URL}</a>
  </div>

  <div class="kpi-grid">
    <div class="kpi"><div class="lbl">Sinistros PRF (RJ)</div><div class="val">{fmt_int(prf['total_ocorrencias'])}</div><div class="sub">{fmt_int(prf['dentro_25km_unicarioca'])} até 25 km do campus</div></div>
    <div class="kpi"><div class="lbl">Óbitos 18h–05h</div><div class="val">{fmt_int(prf['mortos_noite_madrugada'])} / {fmt_int(prf['total_mortos'])}</div><div class="sub">63,3% à noite/madrugada</div></div>
    <div class="kpi"><div class="lbl">Paridade Etanol/Gas.</div><div class="val">{par_media}%</div><div class="sub">12 meses acima de 70%</div></div>
    <div class="kpi"><div class="lbl">Entorno Unicarioca</div><div class="val">{fmt_int(ter['pop_entorno_2022'])}</div><div class="sub">{ter['bairros_entorno_qtd']} bairros • {ter['estacoes_8km']} estações (8km)</div></div>
  </div>

  <h2>1. Contextualização, Pergunta Central e Escopo</h2>
  <p>Este documento consolida o <strong>Projeto Finalizado</strong> antes da defesa oral, integrando o domínio conceitual de auditoria de frotas e trânsito (<em>SGFrotas</em>) a <strong>100% de dados públicos reais e abertos</strong> (PRF, ANP, IBGE Censo 2022 e Data.Rio). A investigação foca o entorno do campus <strong>Rio Comprido</strong> e bairros da <strong>Zona Norte do RJ</strong> (raio de 8 km) e os corredores metropolitanos de acesso (<code>BR-101</code> e <code>BR-116</code>).</p>
  <p><strong>Pergunta Central:</strong> <em>Quais padrões temporais, espaciais e operacionais caracterizam os sinistros viários e a dinâmica dos preços de combustíveis no entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e em seus principais corredores metropolitanos de acesso, e como indicadores estatísticos em um dashboard acessível podem orientar a prevenção de riscos e decisões mais econômicas para a comunidade?</em></p>

  <h2>2. Fontes Reais, Reprodutibilidade e Auditoria de Dados (Antes vs. Depois — Cláusulas 14, 24, 25 e 28)</h2>
  <p>Todo o pipeline foi versionado no GitHub com <code>README.md</code>, <code>requirements.txt</code>, semente determinística <code>seed = 42</code>, scripts comentados (<code>coletar_dados_publicos.py</code>, <code>limpar_e_estruturar.py</code>, <code>construir_notebook_eda.py</code>), banco relacional <code>ciencia_dados_rj.sqlite</code> (5 tabelas + 2 views SQL), arquivos <code>CSV/Parquet</code>, <code>Dicionario_Dados.md</code> e conformidade LGPD (anonimização de CNPJs/razões sociais por hash de 12 hex e zero PII).</p>
  <table>
    <thead><tr><th>Base Pública Real</th><th>Bruto Total</th><th>Recorte Alvo</th><th>Tratado Final</th><th>Nulos Antes</th><th>% Nulos Críticos Depois</th></tr></thead>
    <tbody>
      <tr><td><strong>PRF Sinistros</strong> (<code>2025-01-01</code> a <code>2026-10-31</code>)</td><td>133.741</td><td>11.939 (UF=RJ)</td><td>11.939 (0 outliers geo)</td><td>28</td><td><strong>0,00%</strong></td></tr>
      <tr><td><strong>ANP Combustíveis</strong> (<code>2025-07-02</code> a <code>2026-06-29</code>)</td><td>806.620</td><td>17.214 (Rio de Janeiro)</td><td>17.214 (anonimizado)</td><td>31.148</td><td><strong>0,00%</strong></td></tr>
      <tr><td><strong>Bairros Data.Rio + IBGE Censo 2022</strong></td><td>165</td><td>165 polígonos</td><td>165 bairros únicos</td><td>0</td><td><strong>0,00%</strong></td></tr>
      <tr><td><strong>Mobilidade Data.Rio</strong> (Metrô/SuperVia/Ciclovias)</td><td>640</td><td>Município RJ</td><td>145 estações / 495 trechos</td><td>N/A</td><td><strong>0,00%</strong></td></tr>
    </tbody>
  </table>

  <h2>3. Análise Exploratória, Gráficos Acessíveis (Okabe-Ito) e Interpretação Crítica (Cláusulas 26–27)</h2>
  {figs_html}

  <h2>4. Produto Interativo, Cartografia e Comunicação Social à Comunidade (Cláusulas 29 e 31)</h2>
  <p>Além do Notebook executado (<code>analise_exploratoria_rj.ipynb</code>), o projeto entrega no repositório e no pacote final: <strong>(a)</strong> o mapa interativo georreferenciado <code>Folium/OpenStreetMap</code> (<code>mapa_interativo_rj_unicarioca.html</code>) com heatmap de sinistros e as <code>{ter['estacoes_8km']}</code> estações no raio de 8 km; <strong>(b)</strong> o <strong>Dashboard HTML auto-contido offline</strong> (<code>Dashboard_Ciencia_Dados_RJ.html</code> e versão estática <code>.pdf</code>, com simulador de paridade Etanol/Gasolina); e <strong>(c)</strong> o <strong>Infográfico Comunitário</strong> em linguagem cotidiana resumido nas 4 recomendações práticas abaixo:</p>
  <div class="tips">
    <div class="tip warn"><strong>1. Atenção Após as 18h e Sexta–Domingo:</strong> 63,3% das mortes na PRF RJ ocorrem à noite/madrugada. Redobre cuidados na volta das aulas noturnas via BR-101 e BR-116.</div>
    <div class="tip warn"><strong>2. Combate à Distração ao Volante:</strong> 33,5% dos sinistros decorrem de ausência de reação ou reação tardia — manter distância segura e evitar celular salva vidas.</div>
    <div class="tip"><strong>3. Regra dos 70% Antes de Abastecer:</strong> Nos 12 meses analisados no Rio, o Etanol ficou entre 73,5% e 80,6% da Gasolina — Gasolina Comum (ou GNV a R$ {gnv_m:.2f}) rendeu mais.</div>
    <div class="tip"><strong>4. Compare Bairros e Use Trilhos no Pico:</strong> O entorno da Unicarioca teve gasolina R$ 0,06/L menor que outros bairros e concentra {ter['estacoes_8km']} estações de Metrô/SuperVia em 8 km.</div>
  </div>

  <h2>5. Limitações Reconhecidas</h2>
  <p>A base da PRF registra ocorrências em rodovias federais (até <code>{prf['periodo_fim']}</code>), não englobando colisões ocorridas exclusivamente em vias municipais internas sem interseção com BRs. O recorte demográfico utiliza o Censo Demográfico 2022 do IBGE (último levantamento censitário oficial completo).</p>

  <h2>6. Apêndice — Autoavaliação e Reflexão sobre a Prática (Cláusula 30)</h2>
  <blockquote>
    Conduzir integralmente este projeto de extensão de forma individual exigiu disciplina técnica e maturidade metodológica para percorrer todo o ciclo da Ciência de Dados — da extração bruta em portais governamentais reais até a tradução acessível dos achados para quem vive e estuda no entorno do Rio Comprido. Tecnicamente, o maior desafio prático foi lidar com dados reais heterogêneos (codificações <code>latin1</code>/<code>utf-8-sig</code>, separadores decimais brasileiros, ausência quase total em colunas como <code>Valor de Compra</code> na ANP e anonimização conforme a LGPD). Do ponto de vista extensionista e socioemocional, constatar nos dados que 63,3% das mortes viárias acontecem à noite/madrugada e que a paridade etanol/gasolina ficou acima de 70% nos 12 meses estudados evidenciou que o papel do cientista de dados vai além do código: exige responsabilidade ética com a veracidade das fontes e empatia para comunicar recomendações claras que gerem impacto real na comunidade.
  </blockquote>

  <p style="text-align:center; font-size:12px; color:#475569; margin-top:18px;">Rio de Janeiro, 08 de dezembro de 2026 • Marcio da Silva Eduardo (2017101545) • Centro Universitário Unicarioca</p>
</body>
</html>"""

    out_html = BASE_DIR / "Projeto_Finalizado_Ciencia_Dados.html"
    out_html.write_text(html, encoding="utf-8")
    print("HTML gerado:", out_html)


if __name__ == "__main__":
    main()
