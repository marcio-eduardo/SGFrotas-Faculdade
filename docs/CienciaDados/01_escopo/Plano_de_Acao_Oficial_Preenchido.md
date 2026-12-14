# 📋 Plano de Ação do Projeto — Projeto de Extensão em Ciência de Dados

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`) • **Modalidade:** Presencial / Híbrida  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** **Marcio da Silva Eduardo** | Matrícula: `2017101545` | `marcioeduardo.ti@gmail.com`  

---

## 1. Fundamentação e Alinhamento ao Modelo Oficial

Este documento preenche integralmente o **Modelo Oficial de Plano de Ação do Projeto** da disciplina *Projeto de Extensão em Ciência de Dados* (Centro Universitário Unicarioca), consolidando o escopo, o plano de dados públicos reais, as técnicas analíticas, a gestão de riscos, o cronograma e a adesão integral às **Cláusulas 12 a 32** (ética, LGPD, qualidade de dados, acessibilidade visual, reprodutibilidade e comunicação social).

---

## 2. Identificação do Proponente e Distribuição de Competências

| Campo | Informação |
|---|---|
| **Nome do grupo / projeto** | **Mobilidade Segura & Eficiência Viária — Núcleo Individual SGFrotas-Dados (Rio Comprido / ZN-RJ)** |
| **Tema escolhido** | **Tema Próprio** *(com aderência transversal ao Tema 4 — Mapeamento da Mobilidade Urbana)*: *Ciência de Dados Aplicada à Segurança Viária, Padrões de Ocorrências de Trânsito e Eficiência Energética no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e Corredores Metropolitanos* |
| **Integrantes** | **Marcio da Silva Eduardo** — `2017101545` — `marcioeduardo.ti@gmail.com` *(Execução Individual)* |
| **Líder / Responsável** | **Marcio da Silva Eduardo** (`marcioeduardo.ti@gmail.com`) |
| **Data de entrega** | `08/12/2026` *(Referência oficial do semestre `2026.2`)* |

> **Nota Formal de Execução Individual à Profª Ana Carolina Carius:** Conforme alinhado no planejamento da disciplina, todo o ciclo técnico e extensionista deste projeto está sendo conduzido **individualmente** pelo estudante **Marcio da Silva Eduardo (`2017101545`)**, assumindo integralmente as frentes abaixo com escopo dimensionado para entrega completa, reprodutível e de alta qualidade no semestre `2026.2`.

| Nome do Aluno | Papel Principal | Etapas de Maior Envolvimento | Nível Técnico |
|---|---|---|---|
| **Marcio da Silva Eduardo** (`2017101545`) | Responsável Único (Engenharia de Dados, Análise Estatística/EDA, Visualização e Comunicação Social) | Todas as etapas: Planejamento (`S1–S3`), Coleta (`S3–S6`), Tratamento SQL/Pandas (`S6–S8`), EDA/Mapas (`S8–S11`) e Produto Final/Apresentação (`S11–S15`) | Avançado em Desenvolvimento/Dados (`Python`, `SQL`, `Git`) |

---

## 3. Definição do Problema e Justificativa Social

### 3.1 Problema selecionado
No entorno do campus **Rio Comprido** do Centro Universitário Unicarioca e nos bairros adjacentes da **Zona Norte do Rio de Janeiro** (como Tijuca, Estácio, São Cristóvão, Maracanã, Méier e Bonsucesso), milhares de moradores, estudantes universitários, trabalhadores e condutores de veículos leves ou motocicletas dependem diariamente de corredores viários de alta densidade, como a Av. Paulo de Frontin, o Elevado Engenheiro Freyssinet, a Av. Radial Oeste, o Túnel Rebouças e os acessos à **Av. Brasil (BR-101)** e à **Rodovia Presidente Dutra (BR-116)**. Essa dinâmica gera dois desafios cotidianos concretos: a concentração desigual de sinistros/ocorrências de trânsito em faixas horárias e trechos críticos, e a volatilidade nos custos de abastecimento automotivo na capital fluminense.

Embora órgãos públicos como a Polícia Rodoviária Federal (PRF), a Agência Nacional do Petróleo (ANP), a Prefeitura do Rio (Data.Rio) e o IBGE publiquem regularmente microdados e séries históricas abertas sobre acidentes, infraestrutura urbana e preços de combustíveis, essas informações permanecem fragmentadas em tabelas extensas, codificações heterogêneas e portais técnicos distintos. Para o cidadão comum, o estudante que se desloca à faculdade ou o pequeno prestador de serviço com veículo próprio, não existe um painel unificado e em linguagem cotidiana que traduza esses registros oficiais em orientações práticas de prevenção de risco viário e economia operacional.

A Ciência de Dados permite integrar, limpar, georreferenciar e cruzar essas fontes públicas reais para revelar padrões ocultos — como horários e dias da semana de maior gravidade viária, causas mais frequentes em corredores de acesso ao Rio Comprido/Zona Norte, e janelas econômicas de paridade energética entre Etanol e Gasolina — transformando dados brutos em utilidade pública verificável.

### 3.2 Justificativa da escolha
A escolha deste Tema Próprio une a relevância social direta para quem circula pelo entorno da Unicarioca com a aplicação madura de competências adquiridas em Engenharia da Computação, aproveitando conceitos de domínio estruturados previamente no projeto acadêmico **SGFrotas** (gestão preventiva de segurança viária e eficiência de combustível), porém construindo um **pipeline analítico 100% novo, real e auditável** — sem dados fictícios ou sintéticos.

Do ponto de vista de viabilidade em um semestre letivo sob execução individual, o tema apoia-se em bases governamentais abertas, gratuitas e consolidadas (PRF, ANP, IBGE e Data.Rio), eliminando riscos de inviabilização por ausência de parcerias privadas formais (Seção 8 do Briefing) e permitindo entregas quantitativas verificáveis para a comunidade e para a avaliação docente.

### 3.3 Público-alvo beneficiado
* **Beneficiários Diretos:** Estudantes, docentes e colaboradores que transitam diariamente pelo campus **Rio Comprido** da Unicarioca, além de moradores, motociclistas e motoristas (incluindo trabalhadores de aplicativo e pequenos prestadores de serviços autônomos) dos bairros da **Zona Norte e Centro-Norte do RJ** (perfil predominante de classe média e trabalhadora urbana, altamente sensível ao custo de transporte/combustível e à segurança nos deslocamentos noturnos e de pico).
* **Beneficiários Indiretos e Forma de Entrega do Valor:** Associações locais de bairro e pequenos gestores/operadores de veículos de serviço da região. Os resultados chegarão até esse público por meio de um **Infográfico / Folheto Digital em linguagem cotidiana** (sem jargão estatístico), um **Dashboard HTML interativo auto-contido** (executável em qualquer navegador sem instalação de código) e o **Relatório Diagnóstico Final**.

### 3.4 Pergunta central de investigação
> *"Quais padrões temporais, espaciais e operacionais caracterizam os sinistros viários e a dinâmica dos preços de combustíveis no entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e em seus principais corredores metropolitanos de acesso, e como indicadores estatísticos em um dashboard acessível podem orientar a prevenção de riscos e decisões mais econômicas para a comunidade?"*

### 3.5 Perguntas secundárias
1. **Distribuição Temporal Crítica:** Quais dias da semana, faixas horárias e turnos (madrugada, pico matutino, pico vespertino/noturno de saída universitária) concentram maior frequência e maior taxa de gravidade (feridos/óbitos) nos corredores rodoviários ligados à Região Metropolitana do Rio de Janeiro?
2. **Hotspots Espaciais e Proximidade Territorial:** Quais rodovias e trechos quilométricos (`BR-101`, `BR-116`, Ponte Rio-Niterói e acessos à Av. Brasil / Zona Norte) e quais zonas urbanas mapeadas no Data.Rio concentram maior densidade de ocorrências e equipamentos de mobilidade ao redor do Rio Comprido?
3. **Fatores de Risco e Perfis Veiculares:** Qual a associação entre condições meteorológicas/iluminação (pleno dia vs. noite), causas presumidas registradas pela PRF e tipos de veículos envolvidos nas ocorrências mais severas?
4. **Dinâmica de Preços e Paridade Energética (ANP RJ):** Como evoluíram os preços médios semanais de Gasolina Comum, Etanol Hidratado e Óleo Diesel no município do Rio de Janeiro, e em quais períodos o indicador de paridade `Preço Etanol / Preço Gasolina ≤ 0,70` tornou o Etanol financeiramente vantajoso?
5. **Detecção de Anomalias e Dispersão Regional:** Existem bairros/postos ou períodos de preço atípicos (`outliers` por `IQR` e `Z-Score`) e assimetrias entre a infraestrutura cicloviária/de transporte e a densidade populacional (IBGE) nos bairros do entorno da Unicarioca?

---

## 4. Objetivos do Projeto

### 4.1 Objetivo geral
Desenvolver um diagnóstico analítico reprodutível, apoiado em base de dados pública tratada, notebook exploratório, dashboard interativo e material informativo acessível à comunidade, sobre os padrões de sinistros viários, infraestrutura de mobilidade e dinâmica dos preços de combustíveis no município do Rio de Janeiro com foco no entorno da Unicarioca (Rio Comprido e Zona Norte).

### 4.2 Objetivos específicos
1. **Coletar e catalogar** microdados oficiais reais de sinistros (PRF), preços de combustíveis no município do Rio de Janeiro (ANP), malha urbana/mobilidade (Data.Rio) e indicadores demográficos por bairro/RA (IBGE), documentando URLs, datas de extração e licenças.
2. **Construir e auditar** um pipeline reprodutível de limpeza e integração em `Python (pandas)` e `SQLite`, executando *Data Profiling* com validação espacial de coordenadas no território do RJ e relatório quantitativo **Antes vs. Depois** (`< 1%` de valores nulos não tratados nos campos analíticos).
3. **Calcular e explorar** indicadores estatísticos e geoespaciais em `Jupyter Notebook`, respondendo integralmente às cinco perguntas secundárias com detecção de anomalias (`IQR` / `Z-Score`), séries temporais e cálculo de paridade energética de combustíveis.
4. **Produzir visualizações acessíveis e interpretadas**, adotando paletas seguras para daltonismo (*colorblind-safe*), anotações visuais claras, mapas interativos (`Folium`/Leaflet) e parágrafos explicativos sob cada figura sem jargão excessivo.
5. **Entregar e comunicar** à comunidade acadêmica e local os produtos finais completos (Relatório Diagnóstico com apêndice de autoavaliação, Dashboard HTML auto-contido, Infográfico de Comunicação Social e Apresentação Final).

---

## 5. Delimitação do Escopo e Limitações

### 5.1 Área geográfica de estudo
* **Núcleo Local:** Bairro do **Rio Comprido** (sede do campus Unicarioca) e bairros limítrofes da **Zona Norte e Centro-Norte do Município do Rio de Janeiro** (Estácio, Catumbi, Tijuca, Praça da Bandeira, Maracanã, São Cristóvão, Vila Isabel, Engenho Novo, Méier e Bonsucesso), abrangendo um raio urbano aproximado de `8 km` ao redor do campus nos dados municipais/IBGE.
* **Corredores Metropolitanos de Integração:** Registros da PRF filtrados para a **Região Metropolitana / Município do Rio de Janeiro (`UF = RJ`)**, cobrindo as rodovias federais **BR-101** e **BR-116** que conectam diretamente a Zona Norte e o acesso ao Rio Comprido.
* **Justificativa:** Garante pertinência comunitária imediata para o entorno da Unicarioca ao mesmo tempo em que preserva massa estatística robusta e auditável nos microdados federais e municipais.

### 5.2 Recorte temático
* **Nicho 1 — Segurança Viária:** Ocorrências e sinistros rodoviários/urbanos registrados com variáveis de tempo, local, causa, gravidade e tipo de veículo.
* **Nicho 2 — Mobilidade e Contexto Territorial:** Densidade populacional por bairro/RA (IBGE) e infraestrutura de mobilidade municipal (Data.Rio).
* **Nicho 3 — Eficiência de Abastecimento:** Série oficial de preços de combustíveis automotivos (Gasolina Comum, Etanol e Diesel S10/Comum) praticados no município do **Rio de Janeiro - RJ** (ANP).

### 5.3 O que está dentro do escopo (Metas Quantitativas)
* Coleta automatizada via Python de **4 fontes públicas oficiais distintas** (PRF, ANP, IBGE e Data.Rio);
* Geração de **1 banco relacional SQLite** + **arquivos tratados CSV/Parquet** documentados em **1 Dicionário de Dados completo** e **1 relatório de qualidade Antes vs. Depois**;
* Execução de **1 Notebook EDA completo** respondendo a **1 pergunta central e 5 perguntas secundárias**, gerando ao menos **6 gráficos estatísticos acessíveis** + **1 mapa interativo georreferenciado (`Folium`/Leaflet)**;
* Construção de **1 Dashboard HTML interativo auto-contido** (com **4+ visões/filtros** e versão estática de preservação), **1 Infográfico/Folheto Digital Comunitário** (Cláusula 29), **1 Relatório Final Diagnóstico** (~12–18 páginas equivalentes em HTML/PDF com Apêndice de Autoavaliação) e **1 Apresentação em Slides**.

### 5.4 O que está fora do escopo
* **Não** serão utilizados dados privados, corporativos ou sintéticos/fabricados (proibição da Cláusula 12);
* **Não** serão analisados sinistros ou postos de outros estados fora do recorte **RJ / Região Metropolitana / Município do Rio de Janeiro**;
* **Não** serão treinados modelos complexos de *Deep Learning* ou redes neurais preditivas (foco em EDA, estatística descritiva, detecção de anomalias `IQR`/`Z-Score` e indicadores práticos, conforme Seção 8 do Briefing);
* **Não** será construído aplicativo nativo iOS/Android neste projeto (a entrega interativa será um Dashboard Web HTML auto-contido);
* **Não** serão expostos dados pessoais identificáveis (placas, CPFs, CNHs ou nomes de condutores).

---

## 6. Plano de Dados e Fontes de Informação

### 6.1 Fontes de dados selecionadas

| # | Fonte de Dados | Tipo | URL / Portal Oficial | Status |
|---|---|---|---|---|
| **1** | **Polícia Rodoviária Federal (PRF) — Sinistros por Ocorrência** | Dados Abertos Governamentais (`CSV` / `.zip`) | `https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf` e API/Datasets `dados.gov.br` | A coletar e validar na Fase B |
| **2** | **ANP — Série Histórica de Preços de Combustíveis Automotivos** | Dados Abertos Governamentais (`CSV`) | `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis` / `dados.gov.br` | A coletar e validar na Fase B |
| **3** | **IBGE — API de Localidades e Censo / Agregados (SIDRA)** | API REST Pública Oficial (`JSON` / `CSV`) | `https://servicodados.ibge.gov.br/api/v1/localidades` e `https://apisidra.ibge.gov.br` | A coletar e validar na Fase B |
| **4** | **Data.Rio / Prefeitura do Rio (IPP / CET-Rio)** | Portal de Dados Abertos / GeoJSON (`CSV` / `GeoJSON` / ArcGIS REST) | `https://www.data.rio/` e serviços `pgeo3.rio.rj.gov.br` / API CKAN | A coletar e confirmar disponibilidade na Fase B |

### 6.2 Descrição dos dados esperados
* **Fonte 1 (PRF — Sinistros):** Variáveis esperadas: `id`, `data_inversa`, `dia_semana`, `horario`, `uf`, `br`, `km`, `municipio`, `causa_acidente`, `tipo_acidente`, `classificacao_acidente`, `fase_dia`, `condicao_metereologica`, `ilesos`, `feridos_leves`, `feridos_graves`, `mortos`, `latitude`, `longitude`. Granularidade: **por ocorrência**, formato `CSV`, recorte esperado de milhares de registros no estado/RM do RJ. Contribui diretamente para as **Perguntas 1, 2 e 3**.
* **Fonte 2 (ANP — Combustíveis):** Variáveis esperadas: `Regiao - Sigla`, `Estado - Sigla`, `Municipio`, `Revenda`, `CNPJ`, `Bairro`, `Produto`, `Data da Coleta`, `Valor de Venda`, `Bandeira`. Granularidade: **por coleta semanal em revenda no município do Rio de Janeiro**, formato `CSV`, milhares de registros por semestre. Contribui diretamente para as **Perguntas 4 e 5**.
* **Fonte 3 (IBGE — População e Bairros/Municípios):** Variáveis esperadas: código IBGE, nome territorial, população residente e densidade. Granularidade: **por município / bairro / região**, formato `JSON` convertido para `CSV`. Contribui para normalização territorial na **Pergunta 5**.
* **Fonte 4 (Data.Rio — Bairros e Infraestrutura de Mobilidade do Rio):** Variáveis esperadas: nome de bairro (`Rio Comprido`, `Tijuca`, etc.), Região Administrativa, coordenadas/polígonos e pontos de mobilidade (ciclovias, estações ou infraestrutura viária). Granularidade: **por bairro / equipamento urbano**, formato `GeoJSON`/`CSV`. Contribui para o recorte local na **Pergunta 2 e 5**.

### 6.3 Estratégia de coleta primária
* **Caráter Opcional e Complementar:** Toda a análise estatística central será viabilizada pelas 4 bases oficiais públicas acima, evitando dependência de parcerias externas incertas. Caso haja aplicação complementar de pesquisa comunitária com estudantes/moradores do Rio Comprido, será utilizado formulário digital anônimo via Google Forms mediante **TCLE prévio** (Anexo A de `Documento_Escopo_Ciencia_Dados.md`), sem coleta de PII e com amostra estimada de 20 a 40 respostas.

### 6.4 Questões éticas e de privacidade (LGPD — Lei nº 13.709/2018)
* Utilização exclusiva de bases públicas governamentais agregadas ou previamente anonimizadas pelos órgãos emissores;
* Remoção ou mascaramento de qualquer identificador sensível individualizado (ex.: nomes pessoais inexistentes nas bases; na base ANP pública de revendas, análise sempre agregada por bairro/bandeira/município);
* Armazenamento local controlado e versionado em GitHub apenas com dados públicos tratados e código auditável;
* Zero fabricação ou alteração artificial de resultados (Cláusula 12).

### 6.5 Plano alternativo de dados (Plano B)
Caso qualquer portal apresente instabilidade temporária ou mudança de endpoint durante a coleta:
1. Se o serviço **Data.Rio** estiver temporariamente indisponível via API direta, utilizar consultas oficiais à **Overpass API / OpenStreetMap** (dados abertos ODbL da malha viária, pontos de ônibus/metrô e limites do Rio Comprido / Zona Norte RJ) somadas à malha de distritos/subdistritos do **IBGE**;
2. Se o servidor direto da **PRF** bloquear download automatizado em algum ano específico, utilizar o espelho oficial publicado no portal **dados.gov.br (CKAN API)** ou o período anual imediatamente anterior disponível integralmente no portal oficial;
3. Se o arquivo semestral mais recente da **ANP** estiver em manutenção no site principal, consultar o dataset espelho oficial da ANP no **dados.gov.br**, preservando 100% da veracidade dos dados reais (jamais recorrendo a dados simulados).

---

## 7. Metodologia e Técnicas de Ciência de Dados

### 7.1 Fluxo metodológico previsto
```
[Ingestão Reprodutível] → [Auditoria & Limpeza (Data Quality)] → [Base SQLite / Parquet] → [EDA & Mapas] → [Comunicação Social]
```
1. **Ingestão (`02_dados_brutos/`):** Scripts Python documentados baixam os arquivos originais, registram timestamp, URL oficial e checksum SHA-256 em `README_fontes.md`.
2. **Limpeza e Integração (`03_dados_tratados/`):** Execução de *Data Profiling* inicial; normalização de codificação (`utf-8`/`latin1`), datas ISO-8601, separadores decimais brasileiros (`,` → `.`), deduplicação, validação espacial de coordenadas dentro dos limites do RJ (`lat ∈ [-23.4, -20.7]`, `lon ∈ [-44.9, -40.9]`), cálculo do percentual de nulos antes/depois (`< 1%`) e persistência em banco `SQLite` e arquivos `CSV`/`Parquet`.
3. **Análise Exploratória e Visualização (`04_notebooks_eda/` e `05_produto_relatorio/`):** Estatística descritiva (média, mediana, desvio padrão, quartis), séries temporais, agrupamentos por faixa horária/bairro, cálculo de paridade energética (`Etanol / Gasolina`), detecção de outliers (`IQR` e `Z-Score`), mapas interativos `Folium`/Leaflet e publicação do Dashboard + Infográfico Comunitário. Reprodutibilidade garantida via `requirements.txt`, `README.md` e `seed = 42` em qualquer operação que utilize amostragem.

### 7.2 Técnicas de Ciência de Dados a serem aplicadas

| Técnica | Descrição da Aplicação | Ferramenta | Responsável |
|---|---|---|---|
| **Limpeza e Auditoria (Data Quality)** | Padronização de datas/números BR, deduplicação, tratamento documentado de nulos, filtro geográfico RJ e validação espacial de coordenadas | `Python 3.13` + `pandas` + `SQLite` | Marcio da Silva Eduardo |
| **Análise Exploratória (EDA) e Anomalias** | Distribuições temporais, agregações por corredor/bairro, regra de paridade Etanol/Gasolina (`0,70`) e detecção de outliers via `IQR` e `Z-Score` | `pandas` + `NumPy` + `Jupyter Notebook` | Marcio da Silva Eduardo |
| **Visualização Acessível e Cartografia** | Gráficos de barras/linhas/boxplots com paleta *colorblind-safe*, anotações visuais, mapas de calor/marcadores e Dashboard HTML interativo | `Matplotlib` + `Seaborn` + `Folium` + `HTML/JS` | Marcio da Silva Eduardo |

### 7.3 Ferramentas e tecnologias
Stack 100% gratuito e acessível: `Python 3.13`, `pandas`, `NumPy`, `Matplotlib`, `Seaborn`, `Folium`, `SQLite (sqlite3)`, `Jupyter Notebook`, `requests`, `pyarrow`, `HTML5/CSS/JS` para o dashboard estático/interativo e `Git/GitHub`. Todos os requisitos serão congelados em `docs/CienciaDados/requirements.txt` e documentados em `docs/CienciaDados/README.md`.

---

## 8. Cronograma Detalhado de Execução

| Semana | Etapa | Atividade Específica | Entregável |
|---|---|---|---|
| **S1–S3** | Planejamento | Preenchimento integral do Plano de Ação oficial e validação do escopo | `Plano_de_Acao_Oficial_Preenchido.md/.html` (`01_escopo/`) |
| **S3–S6** | Coleta | Execução dos scripts de extração oficial (PRF, ANP, IBGE, Data.Rio/OSM) + registro de fontes | Base Bruta + `README_fontes.md` (`02_dados_brutos/`) |
| **S6–S8** | Tratamento | Auditoria *Data Profiling*, limpeza, validação espacial RJ, carga `SQLite` e Dicionário de Dados | Base Tratada + `Relatorio_Qualidade_Antes_Depois.md` (`03_dados_tratados/`) |
| **S8–S11** | Análise | Execução integral do Notebook EDA, indicadores, anomalias e mapas interativos acessíveis | Notebook `.ipynb` executado + figuras (`04_notebooks_eda/`) |
| **S11–S14** | Produto | Dashboard HTML interativo, Infográfico comunitário e Relatório Final com Autoavaliação | Relatório + Dashboard + Infográfico (`05_produto_relatorio/`) |
| **S15** | Apresentação | Preparação dos slides e guia final de submissão no AVA (`Evidências da Prática`) | Slides / Apresentação + Checklist AVA (`05_produto_relatorio/`) |

---

## 9. Entregáveis e Critérios de Qualidade

### 9.1 Lista de entregáveis
1. **Plano de Ação Oficial Preenchido** (`01_escopo/`);
2. **`requirements.txt` e `README.md`** com instruções completas de reprodução (Cláusulas 14, 24 e 28);
3. **Scripts de Coleta + Registro de Fontes Reais** (`02_dados_brutos/`);
4. **Base de Dados Tratada (`CSV`, `Parquet`, `SQLite`) + Dicionário de Dados + Auditoria Antes vs. Depois** (`03_dados_tratados/`);
5. **Notebook EDA `.ipynb` executado + Gráficos *colorblind-safe* + Mapas Interativos** (`04_notebooks_eda/`);
6. **Dashboard Interativo HTML + Infográfico Comunitário + Relatório Final Diagnóstico (com Apêndice de Autoavaliação) + Apresentação Final** (`05_produto_relatorio/`).

### 9.2 Critérios de qualidade dos entregáveis
* **Qualidade da Base Tratada:** Dicionário de Dados cobrindo 100% das colunas finais, **menos de 1% de valores nulos não tratados** nas variáveis analíticas essenciais, zero linhas duplicadas e 100% das coordenadas mapeadas validadas dentro dos limites geográficos do Rio de Janeiro;
* **Reprodutibilidade:** Qualquer avaliador consegue instalar `requirements.txt` e reexecutar coleta, limpeza e notebook sem erros ou passos ocultos;
* **Acessibilidade e Análise Crítica:** Zero gráficos 3D ou decorativos; toda visualização traz título, eixos, legenda, paleta segura para daltonismo e parágrafo explicativo respondendo *"O que este dado diz?"* e *"Por que importa para a comunidade?"*.

---

## 10. Gestão de Riscos e Mitigação

| # | Risco Identificado | Probabilidade | Impacto | Estratégia de Mitigação |
|---|---|---|---|---|
| **1** | Indisponibilidade temporária ou alteração de link de uma fonte pública (ex.: Data.Rio ou portal PRF) | Média | Alto | Acionamento imediato do **Plano B (Seção 6.5)** com espelhos oficiais em `dados.gov.br` (CKAN) e OpenStreetMap/IBGE — sempre mantendo dados 100% reais |
| **2** | Divergência de codificação (`latin1`/`utf-8`), formatos decimais (`,`) ou nulos elevados nos CSVs públicos | Alta | Médio | Tratamento explícito no pipeline `pandas` com detecção de encoding, normalização numérica e auditoria Antes vs. Depois |
| **3** | Sobrecarga de execução por atuar individualmente (`1` integrante) no prazo até `13/12/2026` | Média | Alto | Escopo enxuto e quantitativo (Seção 5.3), automação integral em Python e entrega direta de Dashboard HTML auto-contido sem dependência de servidores pagos |
| **4** | Perda de links externos de dashboard após o término do semestre (Cláusula 31) | Baixa | Médio | Entrega de Dashboard HTML estático/auto-contido arquivável diretamente no repositório e no AVA, preservando funcionamento indefinidamente |

---

## 11. Organização da Equipe, Repositório e Registro de Decisões

* **11.1 Rotina de Acompanhamento:** Como o projeto é conduzido individualmente por **Marcio da Silva Eduardo (`2017101545`)**, os marcos seguem checklists semanais de verificação entre as etapas, confrontando cada entrega com os critérios de qualidade da Seção 9.2.
* **11.2 Relacionamento com a Professora Orientadora:** Dúvidas metodológicas e validações de entrega são registradas e encaminhadas via **AVA da disciplina (Fórum/Chat)** e nos encontros presenciais/síncronos com a **Profª Ana Carolina Carius**.
* **11.3 Repositório e Versionamento:** Todos os artefatos da disciplina ficam centralizados em `docs/CienciaDados/` no repositório Git/GitHub do projeto (`SGFrotas-Faculdade`), acompanhados de `README.md` e `requirements.txt` (atendendo à Cláusula 24).
* **11.4 Registro de Decisões (Log):**
  * **Decisão 01 (08/12/2026):** Opção por Tema Próprio conectando conceitos do domínio SGFrotas exclusivamente a dados públicos reais (PRF, ANP, IBGE, Data.Rio/OSM), descartando uso de dados sintéticos do MVP de Engenharia de Software.
  * **Decisão 02 (08/12/2026):** Execução individual formalizada por Marcio da Silva Eduardo (`2017101545`) com escopo ajustado e foco territorial no entorno da Unicarioca (Rio Comprido / Zona Norte RJ) + RM/RJ.
  * **Decisão 03 (08/12/2026):** Adequação integral às Cláusulas 12–32 do `Plano de Ação Ciência de Dados.pdf` (incluindo `requirements.txt`, `README.md`, auditoria espacial/Data Quality, gráficos *colorblind-safe*, Infográfico comunitário e Autoavaliação).

---

## 12–23. Adesão às Cláusulas Normativas

Ao submeter este Plano de Ação, o estudante proponente declara ciência e compromisso integral com todas as cláusulas do documento oficial **Modelo de Plano de Ação do Projeto** (Unicarioca, págs. 13–33):
* **Cláusula 12:** Compromisso ético, extensionista e proibição absoluta de fabricação de dados ou plágio;
* **Cláusula 13:** Propriedade intelectual compartilhada com a Unicarioca e respeito às licenças de dados abertos;
* **Cláusulas 14, 24 e 28:** Documentação integral, código comentado, versionamento GitHub, `README.md` e `requirements.txt` para reprodutibilidade científica;
* **Cláusulas 15, 29 e 31:** Comunicação acessível sem jargão, material de síntese comunitário e preservação perene dos dashboards;
* **Cláusulas 25, 26, 27 e 30:** Auditoria formal de qualidade dos dados, interpretação crítica das figuras, acessibilidade visual (daltonismo) e autoavaliação reflexiva no relatório final.

---

*Rio de Janeiro, 08 de dezembro de 2026 • Centro Universitário Unicarioca — Projeto de Extensão em Ciência de Dados — Plano de Ação*
