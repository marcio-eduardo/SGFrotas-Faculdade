# 📊 Plano de Trabalho — Projeto de Extensão em Ciência de Dados (2026.2)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`)  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> **Pasta Exclusiva do Projeto:** `docs/CienciaDados/`  
> **Estratégia Definida:** Tema Próprio conectado ao domínio **SGFrotas** + **Dados Públicos Reais** (PRF Dados Abertos / DataRio / ANP / IBGE), recorte **Rio Comprido / Zona Norte RJ** e corredores metropolitanos do RJ.  
> **Ponto de Partida:** Gerar primeiro o **Documento de Escopo e Plano de Trabalho (Etapa 1)** para aprovação da professora.

---

## 🎯 1. Enquadramento Proposto

* **Título Proposto:** *Ciência de Dados Aplicada à Segurança Viária, Infrações de Trânsito e Eficiência de Frotas no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e Corredores Metropolitanos*
* **Pergunta Central:** *Quais padrões temporais, espaciais e operacionais caracterizam as infrações/sinistros viários e os desvios de eficiência em frotas no entorno da Zona Norte do Rio de Janeiro, e como indicadores estatísticos em dashboard podem apoiar a prevenção de riscos e transparência?*

---

## 🛠️ 2. Etapas de Execução (Em `docs/CienciaDados/`)

1. **Etapa 1 (`01_escopo/`):** Documento de Escopo e Plano de Trabalho (`.md` e `.html` para submissão à Profª Ana Carolina Carius), cobrindo todas as 10 decisões da Seção 7 do Briefing com cronograma individual realista para **Marcio da Silva Eduardo (`2017101545`)**.
2. **Etapa 2 (`02_dados_brutos/`):** Scripts Python de coleta de dados públicos reais (PRF, DataRio/CET-Rio, ANP combustíveis RJ, IBGE) + registro de fontes e modelo de TCLE caso haja pesquisa complementar.
3. **Etapa 3 (`03_dados_tratados/`):** Pipeline `pandas` + `SQLite` para limpeza, normalização, documentação de dicionário de dados e relatório Antes vs. Depois.
4. **Etapa 4 (`04_notebooks_eda/`):** Jupyter/Colab Notebook (`.ipynb`) com análise exploratória (EDA), séries temporais, mapas `Folium`, detecção estatística de outliers (`IQR`/`Z-Score`) e indicadores.
5. **Etapa 5 (`05_produto_relatorio/`):** Relatório Diagnóstico final em linguagem acessível, dashboard interativo conectado aos dados tratados e material de apresentação à turma/comunidade.
