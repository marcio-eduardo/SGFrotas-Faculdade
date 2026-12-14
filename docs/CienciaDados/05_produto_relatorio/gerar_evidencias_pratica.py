"""
Gerador do Documento Mestre 'Evidências da prática.pdf'
Contextualiza todos os registros de execução conforme o card do AVA e o Briefing.
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
EDA_DIR = BASE_DIR.parent / "04_notebooks_eda"
FIG_DIR = EDA_DIR / "figuras"
DATA = json.loads((EDA_DIR / "indicadores_resumo.json").read_text(encoding="utf-8"))


def img_b64(fname: str) -> str:
    return "data:image/png;base64," + base64.b64encode((FIG_DIR / fname).read_bytes()).decode("ascii")


def main() -> None:
    prf = DATA["prf"]
    anp = DATA["anp"]
    ter = DATA["territorio"]

    evidences = [
        (
            "Evidência 01 — Definição de Escopo, TCLE e Plano de Ação Oficial",
            "01_Plano_de_Acao_Oficial_Preenchido.pdf",
            "Elaboração completa do escopo em Tema Próprio (Segurança Viária, Mobilidade e Eficiência Energética no entorno do Rio Comprido / Zona Norte RJ), preenchimento integral das Seções 1 a 11 do Modelo Oficial de Plano de Ação, definição das 5 perguntas investigáveis e do modelo de TCLE LGPD.",
            "Garantir governança do projeto, delimitação geográfica realista (raio de 8 km da Unicarioca + corredores BR-101/BR-116), aprovação docente da execução individual e conformidade ética prévia.",
            "Atende diretamente às Seções 1 a 11 (Planejamento — Semanas 1–3) e às Cláusulas 12 e 23 do Plano de Ação Oficial.",
            "Documento PDF de 7 páginas entregue sem pendências ou campos em aberto.",
        ),
        (
            "Evidência 02 — Engenharia de Coleta de Dados Públicos Reais e Catálogo SHA-256",
            "14_coletar_dados_publicos.py • 13_README_fontes.md • 16_README.md • 17_requirements.txt",
            "Desenvolvimento e execução de script Python reproduzível que baixou e validou 9 arquivos oficiais gratuitos: PRF Sinistros (2025 e 2026), ANP Série Histórica de Preços de Combustíveis (2025.02 e 2026.01), IBGE SIDRA Censo 2022 por bairro (Tabela 9923) e 4 camadas GeoJSON do Data.Rio/IPP (Bairros, Ciclovias, Metrô e SuperVia), registrando URLs, licenças e hashes SHA-256.",
            "Assegurar 100% de dados reais e auditáveis (zero dados sintéticos ou fabricados) com reprodutibilidade técnica completa por terceiros.",
            "Executa a Seção 6 (Fontes de Dados, Etapa Coleta — S3–S6) e cumpre integralmente as Cláusulas 12, 13, 14, 24 e 28 (repositório, README.md e requirements.txt).",
            "Download validado: 133.741 registros PRF BR, 806.620 registros ANP BR, 163 itens JSON IBGE e 805 feições GeoJSON Data.Rio.",
        ),
        (
            "Evidência 03 — Auditoria Data Quality (Antes vs. Depois), LGPD e Banco SQLite",
            "15_limpar_e_estruturar.py • 10_ciencia_dados_rj.sqlite • 11_Relatorio_Qualidade_Antes_Depois.md • 12_Dicionario_Dados.md",
            "Pipeline em Python (pandas + sqlite3, seed=42) para filtragem geográfica (UF=RJ e Rio de Janeiro), tratamento de codificações latin1/utf-8-sig e vírgulas decimais, validação espacial dentro do quadrilátero oficial do RJ, anonimização de CNPJs/razões sociais da ANP por hash (LGPD), construção de 5 tabelas + 2 views SQL no banco ciencia_dados_rj.sqlite e geração do Dicionário de Dados.",
            "Eliminar ruídos e valores ausentes críticos (< 1%), garantir integridade espacial das coordenadas e disponibilizar base estruturada e documentada para análise.",
            "Executa a Seção 7 (Limpeza e Integração — S6–S8), atinge os critérios quantitativos da Seção 9.2 (0,00% nulos críticos) e cumpre as Cláusulas 6.4 (LGPD) e 25 (Auditoria Antes vs. Depois).",
            "Antes vs. Depois: PRF RJ 11.939 linhas (28 nulos → 0); ANP Rio 17.214 linhas (31.148 nulos → 0); 165 bairros, 145 estações e 495 trechos cicloviários validados com 0 outliers fora do RJ.",
        ),
        (
            "Evidência 04 — Notebook Exploratório (EDA), Indicadores e Visualizações Acessíveis",
            "07_analise_exploratoria_rj.ipynb • 08_analise_exploratoria_rj.pdf",
            "Construção e execução integral do notebook Jupyter respondendo à pergunta central e às 5 perguntas secundárias, com séries temporais horárias/mensais, cálculo da paridade Etanol/Gasolina (regra dos 70%), detecção de anomalias estatísticas (IQR e Z-Score) e geração de 6 gráficos PNG com paleta acessível a daltonismo (Okabe-Ito) acompanhados de interpretação crítica.",
            "Extrair padrões acionáveis dos dados limpos — revelando o paradoxo da letalidade noturna (63,3% dos óbitos entre 18h e 05h) e o comportamento anual da paridade Etanol/Gasolina acima de 70% no Rio de Janeiro.",
            "Executa a Seção 3.4–3.5 (Perguntas de Investigação — Etapa Análise S8–S11) e cumpre as Cláusulas 26 (Interpretação Crítica) e 27 (Design e Acessibilidade Visual).",
            f"Achados reais: {prf['mortos_noite_madrugada']}/{prf['total_mortos']} óbitos à noite/madrugada; BR-101 ({prf['top_brs'][0]['ocorrencias']}) + BR-116 ({prf['top_brs'][1]['ocorrencias']}) = 65,9% dos sinistros; {anp['gasolina_outliers_iqr']} outliers IQR e {anp['gasolina_outliers_z25']} desvios |Z|>2,5 na Gasolina.",
        ),
        (
            "Evidência 05 — Cartografia Digital e Mapa Interativo do Entorno Unicarioca",
            "09_mapa_interativo_rj_unicarioca.html",
            "Geração de mapa interativo em Folium/OpenStreetMap centrado no bairro Rio Comprido (lat -22.9292, lon -43.2075), com círculo de raio de 8 km cobrindo 33 bairros do entorno, camada de mapa de calor (HeatMap) dos sinistros da PRF na Região Metropolitana e marcadores das estações de Metrô e SuperVia.",
            "Permitir à comunidade acadêmica e local visualizar espacialmente a relação entre o campus Unicarioca, os corredores críticos de acidentes e a oferta de transporte ferroviário/cicloviário.",
            "Atende à Seção 5.1 (Área Geográfica — raio de 8 km) e à Seção 5.3 (entrega obrigatória de mapa interativo georreferenciado).",
            f"Mapeamento validado: {ter['estacoes_8km']} de {ter['estacoes_total']} estações ferroviárias/metroviárias e {ter['ciclovias_km_8km']} km de ciclovias dentro do raio de 8 km do Rio Comprido.",
        ),
        (
            "Evidência 06 — Dashboard Auto-Contido, Infográfico Comunitário e Relatório Final",
            "02_Relatorio_Final_Diagnostico_Ciencia_Dados.pdf • 03_Infografico_Comunidade_Rio_Comprido.pdf • 04_Dashboard_Ciencia_Dados_RJ.pdf • 05_Dashboard_Ciencia_Dados_RJ.html",
            "Desenvolvimento de Dashboard HTML interativo offline (4 abas temáticas + simulador de paridade Etanol/Gasolina) com versão estática PDF, criação do Infográfico Comunitário em linguagem cotidiana sem jargão técnico e consolidação do Relatório Final Diagnóstico com Seção de Limpeza e Apêndice de Autoavaliação.",
            "Traduzir resultados estatísticos em utilidade pública acessível para estudantes, motoristas e moradores do entorno da Unicarioca e garantir disponibilidade permanente sem dependência de servidor externo.",
            "Executa a Seção 4 e 5.3 (Produto — S11–S14) e cumpre integralmente as Cláusulas 29 (Comunicação Social), 30 (Autoavaliação) e 31 (Manutenção e Versão Estática).",
            "Produtos prontos em HTML e PDF para distribuição imediata à comunidade e preservação institucional.",
        ),
        (
            "Evidência 07 — Apresentação Executiva para Defesa Final",
            "06_Apresentacao_Final_Ciencia_Dados.pdf",
            "Elaboração de deck estruturado em 8 slides em formato paisagem sintetizando problema, pipeline auditado, descobertas visuais, impacto territorial no Rio Comprido/Zona Norte e reflexão sobre a prática.",
            "Comunicar de forma objetiva e visual os achados do projeto na apresentação final da disciplina.",
            "Executa a Seção 8 (Etapa Apresentação — S15) e cumpre a meta de apresentação final prevista na Seção 5 do Briefing.",
            "8 slides completos em PDF paisagem com gráficos embutidos de alta resolução.",
        ),
    ]

    cards_html = ""
    for title, files, act, obj, rel, proof in evidences:
        cards_html += f"""
        <div class="ev-card">
          <div class="ev-head">
            <h3>{title}</h3>
            <span class="files">{files}</span>
          </div>
          <table class="ev-tbl">
            <tr><td class="k">Atividade realizada</td><td>{act}</td></tr>
            <tr><td class="k">Objetivo</td><td>{obj}</td></tr>
            <tr><td class="k">Relação com o Plano de Ação</td><td>{rel}</td></tr>
            <tr><td class="k">Resultado / Registro comprovado</td><td><strong>{proof}</strong></td></tr>
          </table>
        </div>"""

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>Evidências da prática — Projeto de Extensão em Ciência de Dados (2026.2)</title>
  <style>
    body {{ font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #0f172a; line-height: 1.55; max-width: 920px; margin: 32px auto; padding: 0 22px; background: #fff; }}
    h1 {{ font-size: 24px; color: #0b1120; border-bottom: 2px solid #991b1b; padding-bottom: 8px; margin-bottom: 12px; }}
    h2 {{ font-size: 17px; color: #991b1b; border-bottom: 1px solid #e2e8f0; padding-bottom: 5px; margin-top: 24px; }}
    .meta {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 12px 16px; font-size: 13.5px; margin-bottom: 18px; }}
    .intro {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 11px 15px; border-radius: 6px; font-size: 13.5px; margin-bottom: 18px; }}
    .ev-card {{ border: 1px solid #cbd5e1; border-radius: 10px; overflow: hidden; margin-bottom: 16px; break-inside: avoid; }}
    .ev-head {{ background: #991b1b; color: #fff; padding: 10px 14px; }}
    .ev-head h3 {{ margin: 0 0 3px; font-size: 14.5px; color: #fff; }}
    .ev-head .files {{ font-size: 11.5px; opacity: 0.92; font-family: "JetBrains Mono", Consolas, monospace; }}
    .ev-tbl {{ width: 100%; border-collapse: collapse; font-size: 12.8px; }}
    .ev-tbl td {{ border-top: 1px solid #e2e8f0; padding: 7px 12px; vertical-align: top; }}
    .ev-tbl td.k {{ width: 210px; font-weight: 700; background: #f8fafc; color: #1e293b; border-right: 1px solid #e2e8f0; }}
    .figs {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }}
    .fig {{ border: 1px solid #e2e8f0; border-radius: 8px; padding: 8px; background: #fcfcfd; break-inside: avoid; }}
    .fig img {{ width: 100%; border-radius: 4px; }}
    .fig p {{ margin: 6px 0 0; font-size: 11.5px; color: #334155; }}
    @media print {{ body {{ margin: 12px; max-width: 100%; }} }}
  </style>
</head>
<body>
  <h1>Evidências da Prática — Projeto de Extensão em Ciência de Dados</h1>

  <div class="meta">
    <strong>Instituição:</strong> Centro Universitário Unicarioca • <strong>Curso:</strong> Engenharia da Computação<br/>
    <strong>Disciplina:</strong> Projeto de Extensão em Ciência de Dados (<code>2026.2</code>) • <strong>Modalidade:</strong> Presencial / Híbrida<br/>
    <strong>Professor(a) Orientador(a):</strong> Ana Carolina Carius<br/>
    <strong>Aluno Responsável (Execução Individual):</strong> <strong>Marcio da Silva Eduardo</strong> | Matrícula: <code>2017101545</code> | <code>marcioeduardo.ti@gmail.com</code>
  </div>

  <div class="intro">
    <strong>Contextualização Geral:</strong> Este documento organiza e contextualiza todas as evidências práticas produzidas ao longo do semestre para o projeto <em>"Segurança Viária, Mobilidade e Eficiência Energética no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ)"</em>, detalhando para cada entrega a <strong>atividade realizada</strong>, o <strong>objetivo</strong>, a <strong>relação direta com o Plano de Ação</strong> e os <strong>resultados reais verificados</strong> sobre dados públicos oficiais (PRF, ANP, IBGE e Data.Rio).
  </div>

  <h2>1. Contextualização das Evidências por Etapa do Plano de Ação</h2>
  {cards_html}

  <h2>2. Amostra Visual das Produções Geradas (Dados Reais Auditados)</h2>
  <div class="figs">
    <div class="fig">
      <img src="{img_b64('01_sinistros_letalidade_faixa_horaria.png')}" alt="Figura 1"/>
      <p><strong>Evidência Visual 1 (PRF RJ):</strong> Pico de letalidade noturna/madrugada (63,3% dos óbitos entre 18h e 05h).</p>
    </div>
    <div class="fig">
      <img src="{img_b64('02_corredores_br_e_dias_semana.png')}" alt="Figura 2"/>
      <p><strong>Evidência Visual 2 (PRF RJ):</strong> Concentração de 65,9% dos sinistros na BR-101 e BR-116 e pico de sexta a domingo.</p>
    </div>
    <div class="fig">
      <img src="{img_b64('04_serie_combustiveis_e_paridade_anp.png')}" alt="Figura 3"/>
      <p><strong>Evidência Visual 3 (ANP Rio):</strong> Paridade Etanol/Gasolina acima de 70% em todos os 12 meses (Jul/2025–Jun/2026).</p>
    </div>
    <div class="fig">
      <img src="{img_b64('06_densidade_entorno_unicarioca_ibge.png')}" alt="Figura 4"/>
      <p><strong>Evidência Visual 4 (IBGE + Data.Rio):</strong> Densidade demográfica nos bairros do entorno da Unicarioca (Rio Comprido destacado).</p>
    </div>
  </div>

  <p style="text-align:center; font-size:12px; color:#475569; margin-top:20px;">Rio de Janeiro, 08 de dezembro de 2026 • Marcio da Silva Eduardo (2017101545) • Centro Universitário Unicarioca</p>
</body>
</html>"""

    out_html = BASE_DIR / "Evidencias_da_pratica.html"
    out_html.write_text(html, encoding="utf-8")
    print("HTML gerado:", out_html)


if __name__ == "__main__":
    main()
