"""
Construtor e Executor do Notebook EDA (Etapa 4 — Fase D)
Projeto de Extensão em Ciência de Dados (Unicarioca 2026.2)
Aluno: Marcio da Silva Eduardo (2013101545)

Gera analise_exploratoria_rj.ipynb utilizando nbformat e o executa integralmente via jupyter nbconvert
para garantir saídas reais auditáveis, paletas acessíveis (Okabe-Ito, Cláusula 27) e análise crítica (Cláusula 26).
"""

from __future__ import annotations

import base64
import contextlib
import io
import os
import subprocess
from pathlib import Path
import matplotlib
import matplotlib.pyplot as plt
import nbformat as nbf

BASE_DIR = Path(__file__).resolve().parent
NB_PATH = BASE_DIR / "analise_exploratoria_rj.ipynb"
FIG_DIR = BASE_DIR / "figuras"
FIG_DIR.mkdir(parents=True, exist_ok=True)


def build_notebook() -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    cells = []

    cells.append(
        nbf.v4.new_markdown_cell(
            """# 📊 Análise Exploratória de Dados (EDA) — Segurança Viária, Mobilidade e Combustíveis (RJ / Entorno Unicarioca)

> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`) — Centro Universitário Unicarioca  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável:** Marcio da Silva Eduardo (`2013101545`)  
> **Reprodutibilidade:** `seed = 42` • Paleta acessível a daltonismo (*Okabe-Ito*, Cláusula 27) • Interpretação crítica em cada figura (Cláusula 26)."""
        )
    )

    cells.append(
        nbf.v4.new_code_cell(
            """# Configuração determinística, importação e estilo acessível (Cláusulas 27 e 28)
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap, MarkerCluster

SEED = 42
np.random.seed(SEED)

# Paleta Okabe-Ito (distinguível para deuteranopia/protanopia/tritanopia)
OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000"]
sns.set_theme(style="whitegrid", palette=OKABE_ITO)
plt.rcParams.update({
    "figure.dpi": 130,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "font.size": 10.5,
})

BASE_DATA = Path("../03_dados_tratados")
FIG_DIR = Path("figuras")
FIG_DIR.mkdir(parents=True, exist_ok=True)

prf = pd.read_parquet(BASE_DATA / "prf_sinistros_rj_tratado.parquet")
anp = pd.read_parquet(BASE_DATA / "anp_combustiveis_rj_tratado.parquet")
bairros = pd.read_parquet(BASE_DATA / "bairros_ibge_datario_rj.parquet")
estacoes = pd.read_csv(BASE_DATA / "mobilidade_estacoes_rj.csv")
ciclovias = pd.read_csv(BASE_DATA / "mobilidade_ciclovias_rj.csv")

print(f"PRF RJ: {len(prf):,} linhas | ANP Rio: {len(anp):,} linhas | Bairros: {len(bairros)} | Estações: {len(estacoes)} | Ciclovias: {len(ciclovias)}")"""
        )
    )

    # Pergunta 1 — Dinâmica Temporal PRF
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 1. Pergunta Secundária 1 — Distribuição Temporal e Paradoxo da Letalidade Noturna (PRF RJ)"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """ordem_faixas = ["Madrugada (00h-05h)", "Manhã (06h-11h)", "Tarde (12h-17h)", "Noite (18h-23h)"]
faixa_df = (
    prf.groupby("faixa_horaria")
    .agg(ocorrencias=("id", "count"), mortos=("mortos", "sum"), gravidade_media=("indice_gravidade", "mean"))
    .reindex(ordem_faixas)
    .reset_index()
)
faixa_df["letalidade_100"] = (faixa_df["mortos"] / faixa_df["ocorrencias"] * 100).round(2)

fig, ax1 = plt.subplots(figsize=(9.5, 4.8))
bars = ax1.bar(faixa_df["faixa_horaria"], faixa_df["ocorrencias"], color="#0072B2", alpha=0.88, label="Ocorrências")
ax1.set_ylabel("Total de Sinistros (ocorrências)", color="#0072B2", fontweight="bold")
ax1.set_ylim(0, faixa_df["ocorrencias"].max() * 1.18)
for b in bars:
    ax1.annotate(f"{int(b.get_height()):,}".replace(",", "."), (b.get_x() + b.get_width() / 2, b.get_height() + 70),
                 ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#00446B")

ax2 = ax1.twinx()
ax2.grid(False)
ax2.spines["top"].set_visible(False)
ax2.plot(faixa_df["faixa_horaria"], faixa_df["letalidade_100"], color="#D55E00", marker="o", linewidth=2.6, markersize=8,
         label="Óbitos por 100 sinistros (%)")
ax2.set_ylabel("Óbitos por 100 Sinistros (%)", color="#D55E00", fontweight="bold")
ax2.set_ylim(0, faixa_df["letalidade_100"].max() * 1.25)
for idx, row in faixa_df.iterrows():
    ax2.annotate(f"{row['letalidade_100']:.1f}% ({int(row['mortos'])} óbitos)",
                 (idx, row["letalidade_100"] + 0.65), ha="center", fontsize=8.8, fontweight="bold", color="#9A3412",
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#D55E00", alpha=0.95))

plt.title("Sinistros vs. Taxa de Letalidade por Faixa Horária — Rodovias Federais RJ (2025–2026)")
fig.tight_layout()
plt.savefig(FIG_DIR / "01_sinistros_letalidade_faixa_horaria.png", dpi=150)
plt.show()
print(faixa_df.to_string(index=False))"""
        )
    )
    cells.append(
        nbf.v4.new_markdown_cell(
            """### Interpretação Crítica (Cláusula 26)
* **O que este dado está nos dizendo?** Embora o maior volume de colisões ocorra durante a **Tarde (12h–17h)** e a **Manhã (06h–11h)** devido ao fluxo intenso, a **taxa de letalidade** dispara à noite e atinge seu pico extremo na **Madrugada (00h–05h)** — onde ocorrem menos sinistros em números absolutos, mas a gravidade e a proporção de óbitos por 100 ocorrências é quase 4 vezes maior que no turno da manhã. Somadas, **Noite e Madrugada concentram 404 das 638 mortes (63,3%)**.
* **Por que isso é relevante para o entorno da Unicarioca?** Estudantes do turno noturno, trabalhadores que retornam após 18h e motociclistas que acessam o Rio Comprido via Av. Brasil / Dutra / Linha Vermelha enfrentam um ambiente viário estatisticamente mais letal pela combinação de baixa visibilidade, fadiga e velocidades maiores em pistas livres."""
        )
    )

    # Pergunta 2 — Corredores Críticos e Dia da Semana
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 2. Pergunta Secundária 2 — Corredores Críticos (BRs) e Sazonalidade Semanal"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """top_brs = (
    prf.groupby("br")
    .agg(ocorrencias=("id", "count"), mortos=("mortos", "sum"), feridos=("feridos", "sum"))
    .sort_values("ocorrencias", ascending=False)
    .head(6)
    .reset_index()
)
top_brs["br_label"] = "BR-" + top_brs["br"].astype(str)

ordem_dias = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
dias_df = prf.groupby("dia_semana").agg(ocorrencias=("id", "count"), mortos=("mortos", "sum")).reindex(ordem_dias).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6))

sns.barplot(data=top_brs, y="br_label", x="ocorrencias", color="#0072B2", ax=axes[0])
axes[0].set_title("Top 6 Rodovias Federais por Sinistros (RJ)")
axes[0].set_xlabel("Quantidade de Ocorrências")
axes[0].set_ylabel("")
axes[0].set_xlim(0, top_brs["ocorrencias"].max() * 1.24)
for i, row in top_brs.iterrows():
    axes[0].text(row["ocorrencias"] + 60, i, f"{int(row['ocorrencias']):,} ({int(row['mortos'])} óbitos)".replace(",", "."),
                 va="center", fontsize=8.8, fontweight="bold")

colors_day = ["#D55E00" if d in ("sexta-feira", "sábado", "domingo") else "#56B4E9" for d in dias_df["dia_semana"]]
bars_d = axes[1].bar(range(len(dias_df)), dias_df["ocorrencias"], color=colors_day)
axes[1].set_xticks(range(len(dias_df)))
axes[1].set_xticklabels([d.split("-")[0].capitalize() for d in dias_df["dia_semana"]], fontsize=9.5)
axes[1].set_title("Sazonalidade por Dia da Semana (Laranja = Fim de Semana/Sex)")
axes[1].set_ylabel("Ocorrências")
axes[1].set_ylim(0, dias_df["ocorrencias"].max() * 1.15)
for b in bars_d:
    axes[1].text(b.get_x() + b.get_width() / 2, b.get_height() + 30, f"{int(b.get_height()):,}".replace(",", "."),
                 ha="center", fontsize=8.5, fontweight="bold")

fig.tight_layout()
plt.savefig(FIG_DIR / "02_corredores_br_e_dias_semana.png", dpi=150)
plt.show()"""
        )
    )
    cells.append(
        nbf.v4.new_markdown_cell(
            """### Interpretação Crítica (Cláusula 26)
* **O que este dado está nos dizendo?** Apenas duas rodovias — **BR-101 (4.510 ocorrências; 257 mortos)** e **BR-116 (3.363 ocorrências; 175 mortos)** — concentram **65,9% de todos os sinistros registrados pela PRF no estado**. Na semana, **sexta-feira (1.879)**, **domingo (1.819)** e **sábado (1.792)** superam os dias úteis centrais (`terça-feira`: 1.498).
* **Por que isso é relevante para o entorno da Unicarioca?** A BR-101 (Av. Brasil / Ponte) e a BR-116 (Via Dutra) são exatamente os dois grandes eixos de entrada e saída da Zona Norte e do Centro-Norte carioca. A intensificação de sexta a domingo orienta campanhas preventivas voltadas ao retorno de fim de semana."""
        )
    )

    # Pergunta 3 — Causas Presumidas e Gravidade
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 3. Pergunta Secundária 3 — Principais Causas Associadas e Iluminação (PRF RJ)"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """causas_df = (
    prf.groupby("causa_acidente")
    .agg(ocorrencias=("id", "count"), mortos=("mortos", "sum"))
    .sort_values("ocorrencias", ascending=False)
    .head(7)
    .reset_index()
)
causas_df["causa_curta"] = causas_df["causa_acidente"].str.slice(0, 46)

fig, ax = plt.subplots(figsize=(10.5, 4.6))
sns.barplot(data=causas_df, y="causa_curta", x="ocorrencias", color="#009E73", ax=ax)
ax.set_title("7 Principais Causas Presumidas de Sinistros Rodoviários no RJ (2025–2026)")
ax.set_xlabel("Ocorrências Registradas")
ax.set_ylabel("")
ax.set_xlim(0, causas_df["ocorrencias"].max() * 1.22)
for i, row in causas_df.iterrows():
    pct = row["ocorrencias"] / len(prf) * 100
    ax.text(row["ocorrencias"] + 35, i, f"{int(row['ocorrencias']):,} ({pct:.1f}%)".replace(",", "."),
            va="center", fontsize=9, fontweight="bold")
fig.tight_layout()
plt.savefig(FIG_DIR / "03_principais_causas_sinistros.png", dpi=150)
plt.show()"""
        )
    )
    cells.append(
        nbf.v4.new_markdown_cell(
            """### Interpretação Crítica (Cláusula 26)
* **O que este dado está nos dizendo?** As duas principais causas — **Ausência de reação do condutor (2.062)** e **Reação tardia ou ineficiente (1.935)** — somam **33,5%** de todos os sinistros no RJ, superando amplamente falhas mecânicas (`731`).
* **Por que isso é relevante para o entorno da Unicarioca?** Mais de um terço das ocorrências decorre de fadiga, distração (uso de celular ao volante) ou excesso de velocidade sem tempo de frenagem — fatores comportamentais altamente mitigáveis por ações educativas comunitárias e alertas de direção defensiva."""
        )
    )

    # Pergunta 4 — ANP Preços e Paridade Energética
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 4. Pergunta Secundária 4 — Evolução de Preços e Paridade Etanol / Gasolina no Rio de Janeiro (ANP)"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """mensal = (
    anp[anp["produto"].isin(["GASOLINA", "ETANOL", "DIESEL S10", "GNV"])]
    .groupby(["ano_mes", "produto"])["valor_venda"]
    .mean()
    .unstack("produto")
    .sort_index()
)
mensal["paridade_etanol_gas"] = mensal["ETANOL"] / mensal["GASOLINA"]

fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 6.8), sharex=True, gridspec_kw={"height_ratios": [1.3, 1]})

for col, color, label in [
    ("GASOLINA", "#0072B2", "Gasolina Comum (R$/L)"),
    ("DIESEL S10", "#CC79A7", "Diesel S10 (R$/L)"),
    ("ETANOL", "#009E73", "Etanol Hidratado (R$/L)"),
    ("GNV", "#E69F00", "GNV (R$/m³)"),
]:
    if col in mensal.columns:
        ax_top.plot(mensal.index, mensal[col], marker="o", linewidth=2.2, color=color, label=label)
ax_top.set_title("Série Mensal de Preços Médios no Município do Rio de Janeiro (ANP: Jul/2025 – Jun/2026)")
ax_top.set_ylabel("Preço Médio (R$)")
ax_top.legend(loc="upper left", ncol=2, frameon=True)

ax_bot.plot(mensal.index, mensal["paridade_etanol_gas"] * 100, marker="s", linewidth=2.4, color="#D55E00",
            label="Razão Etanol / Gasolina (%)")
ax_bot.axhline(70.0, color="#009E73", linestyle="--", linewidth=2, label="Limite Econômico Clássico (70%)")
for idx_i, (m_idx, val) in enumerate(mensal["paridade_etanol_gas"].items()):
    ax_bot.annotate(f"{val*100:.1f}%", (idx_i, val * 100 + 0.7), ha="center", fontsize=8.5, fontweight="bold")
ax_bot.set_ylabel("Paridade (%)")
ax_bot.set_ylim(66, 84)
ax_bot.legend(loc="upper left", frameon=True)
plt.xticks(rotation=30)
fig.tight_layout()
plt.savefig(FIG_DIR / "04_serie_combustiveis_e_paridade_anp.png", dpi=150)
plt.show()
print(mensal.round(3).to_string())"""
        )
    )
    cells.append(
        nbf.v4.new_markdown_cell(
            """### Interpretação Crítica (Cláusula 26)
* **O que este dado está nos dizendo?** Entre julho/2025 e junho/2026, o preço médio mensal da **Gasolina Comum** foi de **R$ 6,204/L** (global no período) e do **Etanol** foi de **R$ 4,718/L**. Crucialmente, **em todos os 12 meses analisados a paridade Etanol/Gasolina ficou acima do limiar econômico de 70%** — variando de **73,5% (julho/2025)** até **80,6% (fevereiro/2026)**.
* **Por que isso é relevante para a comunidade?** Motoristas de aplicativo, técnicos de campo e estudantes com carros flex frequentemente abastecem com etanol supondo economia imediata pelo menor preço na bomba; os dados reais da ANP provam que, no município do Rio de Janeiro, a **Gasolina Comum** (e o **GNV** a R$ 4,281/m³ para veículos convertidos) entregou melhor custo por quilômetro rodado durante todo o ano analisado."""
        )
    )

    # Pergunta 5 — Anomalias IQR / Z-Score e Dispersão por Bairros (Entorno vs Cidade)
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 5. Pergunta Secundária 5 — Detecção de Anomalias (`IQR` / `Z-Score`) e Contexto Territorial (IBGE + Data.Rio)"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """gas_df = anp[anp["produto"] == "GASOLINA"].copy()
q1, q3 = gas_df["valor_venda"].quantile([0.25, 0.75])
iqr = q3 - q1
lim_sup, lim_inf = q3 + 1.5 * iqr, q1 - 1.5 * iqr
gas_df["outlier_iqr"] = (gas_df["valor_venda"] < lim_inf) | (gas_df["valor_venda"] > lim_sup)
gas_df["z_score"] = (gas_df["valor_venda"] - gas_df["valor_venda"].mean()) / gas_df["valor_venda"].std()

top_bairros_gas = (
    gas_df.groupby(["bairro", "no_entorno_unicarioca"])["valor_venda"]
    .agg(coletas="count", media="mean", mediana="median")
    .reset_index()
)
top_bairros_gas = top_bairros_gas[top_bairros_gas["coletas"] >= 50].sort_values("media", ascending=False).head(12)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8))

sns.boxplot(data=gas_df, x="no_entorno_unicarioca", y="valor_venda",
            hue="no_entorno_unicarioca", palette=["#56B4E9", "#009E73"], legend=False, ax=ax1)
ax1.axhline(lim_sup, color="#D55E00", linestyle="--", linewidth=1.6, label=f"Limite Superior IQR (R$ {lim_sup:.2f})")
ax1.set_xticks([0, 1])
ax1.set_xticklabels(["Demais Bairros RJ", "Entorno Unicarioca / ZN"])
ax1.set_title(f"Dispersão Gasolina & Outliers IQR ({int(gas_df['outlier_iqr'].sum())} coletas atípicas)")
ax1.set_ylabel("Preço de Venda (R$/L)")
ax1.set_xlabel("")
ax1.legend(loc="upper right")

bar_colors = ["#009E73" if ent else "#0072B2" for ent in top_bairros_gas["no_entorno_unicarioca"]]
ax2.barh(top_bairros_gas["bairro"], top_bairros_gas["media"], color=bar_colors)
ax2.invert_yaxis()
ax2.set_xlim(5.5, top_bairros_gas["media"].max() * 1.09)
ax2.set_title("Top 12 Bairros Mais Caros na Gasolina (>=50 coletas; Verde=Entorno)")
ax2.set_xlabel("Preço Médio (R$/L)")
for idx_b, (_, row) in enumerate(top_bairros_gas.iterrows()):
    ax2.text(row["media"] + 0.02, idx_b, f"R$ {row['media']:.2f}", va="center", fontsize=8.5, fontweight="bold")

fig.tight_layout()
plt.savefig(FIG_DIR / "05_anomalias_iqr_e_bairros_gasolina.png", dpi=150)
plt.show()

# Gráfico 6: Densidade populacional no entorno imediato do Rio Comprido (<= 6 km)
ent_bairros = bairros[bairros["no_entorno_unicarioca"]].sort_values("densidade_hab_km2", ascending=False).head(12)
fig, ax = plt.subplots(figsize=(10.5, 4.6))
c_ent = ["#D55E00" if b == "RIO COMPRIDO" else "#0072B2" for b in ent_bairros["bairro"]]
ax.barh(ent_bairros["bairro"], ent_bairros["densidade_hab_km2"], color=c_ent)
ax.invert_yaxis()
ax.set_xlim(0, ent_bairros["densidade_hab_km2"].max() * 1.18)
ax.set_title("Densidade Demográfica no Entorno da Unicarioca (IBGE Censo 2022 + Data.Rio; Laranja = Rio Comprido)")
ax.set_xlabel("Habitantes por km²")
for i, (_, r) in enumerate(ent_bairros.iterrows()):
    ax.text(r["densidade_hab_km2"] + 250, i, f"{r['densidade_hab_km2']:,.0f} hab/km² ({int(r['pop_oficial_2022']):,} hab)".replace(",", "."),
            va="center", fontsize=8.5, fontweight="bold")
fig.tight_layout()
plt.savefig(FIG_DIR / "06_densidade_entorno_unicarioca_ibge.png", dpi=150)
plt.show()"""
        )
    )
    cells.append(
        nbf.v4.new_markdown_cell(
            """### Interpretação Crítica (Cláusula 26)
* **O que estes dados estão nos dizendo?** Foram detectadas **54 coletas anômalas pelo método IQR** (`> R$ 7,26/L` ou abaixo do limite inferior) e **55 desvios extremos (`|Z-Score| > 2,5`)** na Gasolina Comum. Na média, os postos do **Entorno da Unicarioca / Zona Norte** praticam preço **R$ 0,062/L inferior** (`R$ 6,156/L`) ao restante do município (`R$ 6,218/L`), mas bairros específicos vizinhos variam de forma relevante. Já no recorte demográfico, o **Rio Comprido** soma **40.269 habitantes** (`12.046 hab/km²`) cercado por bairros densamente povoados como **Tijuca**, **Estácio**, **Maracanã** e **Vila Isabel** — um polo de **970.700 moradores** nos 33 bairros do entorno.
* **Por que isso é relevante para a comunidade?** Permite a motoristas e pequenas frotas identificar cobranças atípicas (`outliers`) e economizar comparando bairros adjacentes ao longo do trajeto diário de casa ao campus."""
        )
    )

    # Mapa Interativo Folium + Exportação JSON Resumo
    cells.append(
        nbf.v4.new_markdown_cell(
            """## 6. Mapa Interativo Georreferenciado (`Folium`) & Exportação de Indicadores Reais"""
        )
    )
    cells.append(
        nbf.v4.new_code_cell(
            """# Centroide oficial do bairro Rio Comprido (Campus Unicarioca)
rc_row = bairros[bairros["bairro"] == "RIO COMPRIDO"].iloc[0]
ref_lat, ref_lon = float(rc_row["lat_centroide"]), float(rc_row["lon_centroide"])

mapa = folium.Map(location=[ref_lat, ref_lon], zoom_start=11, tiles="OpenStreetMap")

# Marcador central Unicarioca / Rio Comprido e raio de 8 km (Entorno ZN)
folium.Marker(
    [ref_lat, ref_lon],
    popup="<b>Entorno Unicarioca — Rio Comprido</b><br>Pop. 2022: 40.269 hab<br>Densidade: 12.046 hab/km²",
    tooltip="Unicarioca / Rio Comprido (Referência Central)",
    icon=folium.Icon(color="red", icon="graduation-cap", prefix="fa"),
).add_to(mapa)

folium.Circle(
    location=[ref_lat, ref_lon],
    radius=8000,
    color="#D55E00",
    weight=2,
    fill=True,
    fill_opacity=0.06,
    tooltip="Raio de 8 km — Entorno Zona Norte / Centro-Norte RJ",
).add_to(mapa)

# Heatmap de sinistros PRF (Região Metropolitana / até 45 km do campus)
prf_rm = prf[prf["dist_unicarioca_km"] <= 45]
heat_pts = prf_rm[["latitude", "longitude"]].values.tolist()
HeatMap(heat_pts, name="Densidade de Sinistros PRF (RM-RJ)", radius=13, blur=16, min_opacity=0.35).add_to(mapa)

# Camada de estações de Metrô e SuperVia dentro do raio de 8 km
fg_est = folium.FeatureGroup(name="Estações Metrô/SuperVia (Raio 8 km)")
for _, row in estacoes[estacoes["raio_8km_entorno"]].iterrows():
    cor = "#0072B2" if row["modal"] == "METRO" else "#009E73"
    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=5,
        color=cor,
        fill=True,
        fill_opacity=0.85,
        popup=f"<b>{row['nome_estacao']}</b> ({row['modal']})<br>Distância Rio Comprido: {row['dist_rio_comprido_km']} km",
    ).add_to(fg_est)
fg_est.add_to(mapa)

folium.LayerControl().add_to(mapa)
map_path = FIG_DIR / "mapa_interativo_rj_unicarioca.html"
mapa.save(str(map_path))

# Exporta resumo consolidado 100% real para consumo direto do Dashboard, Infográfico e Relatório (Fase E)
gas_all = anp[anp["produto"] == "GASOLINA"]["valor_venda"]
q1_g, q3_g = gas_all.quantile([0.25, 0.75])
iqr_g = q3_g - q1_g
z_g = (gas_all - gas_all.mean()) / gas_all.std()

resumo = {
    "prf": {
        "total_ocorrencias": int(len(prf)),
        "periodo_inicio": str(prf["data_inversa"].min()),
        "periodo_fim": str(prf["data_inversa"].max()),
        "ocorrencias_2025": int((prf["ano"] == 2025).sum()),
        "ocorrencias_2026": int((prf["ano"] == 2026).sum()),
        "total_mortos": int(prf["mortos"].sum()),
        "total_feridos": int(prf["feridos"].sum()),
        "total_feridos_graves": int(prf["feridos_graves"].sum()),
        "mortos_noite_madrugada": int(prf[prf["faixa_horaria"].isin(["Noite (18h-23h)", "Madrugada (00h-05h)"])]["mortos"].sum()),
        "dentro_15km_unicarioca": int((prf["dist_unicarioca_km"] <= 15).sum()),
        "dentro_25km_unicarioca": int((prf["dist_unicarioca_km"] <= 25).sum()),
        "faixas": faixa_df.to_dict(orient="records"),
        "top_brs": top_brs.to_dict(orient="records"),
        "dias_semana": dias_df.to_dict(orient="records"),
        "top_causas": causas_df.to_dict(orient="records"),
    },
    "anp": {
        "total_coletas": int(len(anp)),
        "periodo_inicio": str(anp["data_iso"].min()),
        "periodo_fim": str(anp["data_iso"].max()),
        "resumo_produtos": anp.groupby("produto")["valor_venda"].agg(["count", "mean", "median", "std", "min", "max"]).round(3).to_dict(orient="index"),
        "serie_mensal": mensal.round(4).reset_index().to_dict(orient="records"),
        "gasolina_entorno_media": round(float(gas_df[gas_df["no_entorno_unicarioca"]]["valor_venda"].mean()), 3),
        "gasolina_resto_media": round(float(gas_df[~gas_df["no_entorno_unicarioca"]]["valor_venda"].mean()), 3),
        "gasolina_outliers_iqr": int(((gas_all < q1_g - 1.5 * iqr_g) | (gas_all > q3_g + 1.5 * iqr_g)).sum()),
        "gasolina_outliers_z25": int((z_g.abs() > 2.5).sum()),
        "top_bairros_gasolina": top_bairros_gas.round(3).to_dict(orient="records"),
    },
    "territorio": {
        "ref_lat": round(ref_lat, 6),
        "ref_lon": round(ref_lon, 6),
        "total_bairros_rio": int(len(bairros)),
        "pop_total_rio_2022": int(bairros["pop_oficial_2022"].sum()),
        "bairros_entorno_qtd": int(bairros["no_entorno_unicarioca"].sum()),
        "pop_entorno_2022": int(bairros[bairros["no_entorno_unicarioca"]]["pop_oficial_2022"].sum()),
        "rio_comprido_pop": int(rc_row["pop_oficial_2022"]),
        "rio_comprido_densidade": float(rc_row["densidade_hab_km2"]),
        "rio_comprido_var_pct": float(rc_row["variacao_pop_2010_2022_pct"]),
        "estacoes_total": int(len(estacoes)),
        "estacoes_8km": int(estacoes["raio_8km_entorno"].sum()),
        "ciclovias_km_total": round(float(ciclovias["extensao_m"].sum() / 1000.0), 2),
        "ciclovias_km_8km": round(float(ciclovias[ciclovias["raio_8km_entorno"]]["extensao_m"].sum() / 1000.0), 2),
        "top_bairros_entorno": ent_bairros[["bairro", "pop_oficial_2022", "densidade_hab_km2", "dist_rio_comprido_km"]].to_dict(orient="records"),
    },
}

Path("indicadores_resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Mapa interativo salvo em {map_path} e indicadores_resumo.json exportado com sucesso!")"""
        )
    )

    nb["cells"] = cells
    nb["metadata"]["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }
    return nb


def execute_cells_in_process(nb: nbf.NotebookNode, workdir: Path) -> nbf.NotebookNode:
    """Executa cada célula de código no diretório do notebook e embute stdout e gráficos PNG reais."""
    matplotlib.use("Agg")
    prev_cwd = Path.cwd()
    os.chdir(workdir)
    ns: dict = {}
    exec_counter = 1
    try:
        for cell in nb["cells"]:
            if cell["cell_type"] != "code":
                continue
            outputs = []
            buf = io.StringIO()
            existing_pngs = {p.name: p.stat().st_mtime_ns for p in FIG_DIR.glob("*.png")}
            # Substitui plt.show() por no-op seguro mantendo o fechamento após salvar figura
            code = cell["source"].replace("plt.show()", "plt.close('all')")
            with contextlib.redirect_stdout(buf):
                exec(compile(code, f"<cell-{exec_counter}>", "exec"), ns)
            text_out = buf.getvalue()
            if text_out:
                outputs.append(nbf.v4.new_output(output_type="stream", name="stdout", text=text_out))
            for png in sorted(FIG_DIR.glob("*.png")):
                mtime = png.stat().st_mtime_ns
                if png.name not in existing_pngs or mtime != existing_pngs[png.name]:
                    b64 = base64.b64encode(png.read_bytes()).decode("ascii")
                    outputs.append(
                        nbf.v4.new_output(
                            output_type="display_data",
                            data={"image/png": b64, "text/plain": [f"<Figure: {png.name}>"]},
                        )
                    )
            cell["execution_count"] = exec_counter
            cell["outputs"] = outputs
            exec_counter += 1
    finally:
        os.chdir(prev_cwd)
    return nb


def main() -> None:
    nb = build_notebook()
    print(f"Executando células do Notebook em {BASE_DIR}...")
    nb = execute_cells_in_process(nb, BASE_DIR)
    with NB_PATH.open("w", encoding="utf-8") as fh:
        nbf.write(nb, fh)
    print(f"Notebook executado salvo em {NB_PATH}; exportando HTML estático...")
    from nbconvert import HTMLExporter

    html_exporter = HTMLExporter()
    body, _ = html_exporter.from_notebook_node(nb)
    (BASE_DIR / "analise_exploratoria_rj.html").write_text(body, encoding="utf-8")
    print("Execução integral e exportação HTML do Notebook EDA concluídas!")


if __name__ == "__main__":
    main()
