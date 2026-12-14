# 📊 Ciência de Dados Aplicada à Segurança Viária, Infraestrutura Urbana e Eficiência Energética — Rio Comprido / Zona Norte RJ

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`)  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** Marcio da Silva Eduardo (`2017101545` — `marcioeduardo.ti@gmail.com`)  

---

## 🎯 Objetivo
Integrar, limpar, auditar e analisar **dados públicos reais e abertos** (**PRF**, **ANP**, **IBGE** e **Data.Rio / OpenStreetMap**) para diagnosticar padrões de sinistros viários, contexto territorial de mobilidade e eficiência energética/preços de combustíveis no entorno do campus **Rio Comprido** da Unicarioca, na **Zona Norte do Rio de Janeiro** e nos corredores metropolitanos de acesso.

---

## 📁 Estrutura de Pastas

```text
docs/CienciaDados/
├── README.md                              # Este guia de reprodutibilidade
├── requirements.txt                       # Dependências Python fixadas
├── 01_escopo/                             # Plano de Ação Oficial preenchido e TCLE LGPD
├── 02_dados_brutos/                       # Scripts de coleta oficial + datasets brutos + README_fontes.md
├── 03_dados_tratados/                     # Pipeline pandas/SQLite + base tratada + Dicionário + Antes vs Depois
├── 04_notebooks_eda/                      # Notebook .ipynb executado + figuras acessíveis + mapas Folium
└── 05_produto_relatorio/                  # Dashboard HTML, Infográfico Comunitário, Relatório Final e Slides
```

---

## ⚙️ Pré-requisitos e Passo a Passo para Reproduzir

1. **Ambiente Python (`3.11+` ou `3.13`):**
   ```bash
   pip install -r docs/CienciaDados/requirements.txt
   ```
2. **Etapa 2 — Coleta dos Dados Públicos Reais:**
   ```bash
   python docs/CienciaDados/02_dados_brutos/coletar_dados_publicos.py
   ```
3. **Etapa 3 — Limpeza, Qualidade (Antes vs. Depois) e Banco SQLite:**
   ```bash
   python docs/CienciaDados/03_dados_tratados/limpar_e_estruturar.py
   ```
4. **Etapa 4 — Análise Exploratória (EDA), Gráficos Acessíveis e Mapas:**
   ```bash
   jupyter nbconvert --to notebook --execute --inplace docs/CienciaDados/04_notebooks_eda/analise_exploratoria_rj.ipynb
   ```
5. **Etapa 5 — Visualização pela Comunidade:**
   Abrir diretamente no navegador qualquer um dos arquivos HTML auto-contidos em `docs/CienciaDados/05_produto_relatorio/`:
   - `Dashboard_Ciencia_Dados_RJ.html`
   - `Infografico_Comunidade_Rio_Comprido.html`
   - `Relatorio_Final_Diagnostico_Ciencia_Dados.html`
   - `Apresentacao_Final_Ciencia_Dados.html`

---

## 🛡️ Ética, LGPD e Integridade
* **100% Dados Reais e Públicos:** Proibição integral de fabricação de dados (Cláusula 12).
* **LGPD (Lei nº 13.709/2018):** Ausência total de dados pessoais identificáveis (CPF, CNH, placas ou nomes individuais).
* **Reprodutibilidade:** Todos os scripts possuem comentários explicativos e utilizam `seed = 42`.
