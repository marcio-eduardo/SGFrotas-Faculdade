# 📋 Etapa 1 — Documento de Escopo e Plano de Trabalho

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`) • **Modalidade:** Presencial / Híbrida  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** **Marcio da Silva Eduardo** | Matrícula: `2017101545`  

---

## 1. Identificação e Enquadramento do Projeto

### 1.1 Título Proposto
**Ciência de Dados Aplicada à Segurança Viária, Padrões de Ocorrências de Trânsito e Eficiência Energética no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e Corredores Metropolitanos**

### 1.2 Justificativa do Tema Próprio (Convergência com o SGFrotas)
Em conformidade com a **Seção 4 do Briefing** (*"Caso não queiram optar por um dos temas a seguir, os alunos podem trazer suas próprias ideias para a elaboração do projeto"*), propõe-se um **Tema Próprio** que aproveita a bagagem de domínio construída no projeto **SGFrotas** (gestão de frota, prevenção de infrações/multas e eficiência de abastecimento) e a traduz rigorosamente para um **problema real de extensão em Ciência de Dados**, utilizando **exclusivamente dados públicos reais e abertos** — sem reutilização de dados sintéticos ou fictícios.

Na prática, o projeto guarda forte aderência transversal com o **Tema 4 do Briefing (Mapeamento da Mobilidade Urbana)**, pois investiga gargalos viários, concentração de sinistros/infrações e custos de deslocamento/combustível no entorno do campus **Rio Comprido** e da **Zona Norte do Rio de Janeiro**, devolvendo à comunidade (motoristas, motociclistas, técnicos em deslocamento, moradores e gestores locais) mapas claros de risco, horários críticos e recomendações práticas de prevenção e eficiência.

### 1.3 Pergunta Central de Ciência de Dados
> *"Quais padrões temporais, espaciais e operacionais caracterizam os sinistros/ocorrências viárias e a dinâmica dos preços e custos de abastecimento no entorno do Rio Comprido, da Zona Norte do Rio de Janeiro e dos principais corredores metropolitanos que conectam a região, e como indicadores estatísticos em um dashboard acessível podem apoiar a prevenção de riscos e decisões mais econômicas para a comunidade?"*

### 1.4 Perguntas Secundárias Investigáveis
1. **Concentração Temporal:** Quais dias da semana, faixas horárias e turnos concentram maior incidência e gravidade de sinistros/ocorrências viárias nos corredores ligados ao entorno da Unicarioca e Zona Norte do RJ?
2. **Concentração Espacial:** Quais trechos viários, rodovias urbanas de acesso (ex.: BR-101/Avenida Brasil, BR-116/Dutra, Ponte Rio-Niterói, vias arteriais do Rio Comprido/Tijuca/São Cristóvão) e condições climáticas/de pista concentram mais ocorrências críticas?
3. **Fatores Associados:** Qual a relação entre tipos de veículo envolvidos, causas presumidas, iluminação/condição meteorológica e gravidade das ocorrências?
4. **Custo e Eficiência Energética:** Como evoluiu a série histórica oficial de preços médios de combustíveis (Gasolina Comum, Etanol e Diesel) no município do Rio de Janeiro (ANP), e qual o impacto prático na relação Etanol/Gasolina (regra de paridade energética) e no custo operacional de quem circula pela região?

---

## 2. Alinhamento com os Objetivos e Metas do Briefing (Seção 5)

| Objetivo / Meta do Briefing | Como Será Atendido neste Projeto |
|---|---|
| **Obj. 1 — Compreender problema real e traduzir em perguntas** | Mapeamento de segurança viária, mobilidade e custos de combustível no entorno Rio Comprido / Zona Norte RJ com 1 pergunta central e 4 subperguntas mensuráveis. |
| **Obj. 2 — Coletar dados públicos/APIs eticamente** | Scripts reproduzíveis em Python baixando datasets oficiais (PRF Dados Abertos, Data.Rio/CET-Rio, ANP e IBGE), registrando URL, data de extração e licença de uso. |
| **Obj. 3 — Tratar e limpar dados reais** | Pipeline em `pandas` + `SQLite` tratando nulos, formatos de data/hora, codificações (`latin1`/`utf-8`), duplicatas, padronização geográfica e geração de relatório Antes vs. Depois. |
| **Obj. 4 — EDA e construção de indicadores** | Notebook Jupyter/Colab com estatística descritiva, séries temporais, testes de dispersão/anomalias (`IQR` / `Z-Score`) e cálculo de KPIs territoriais e de eficiência. |
| **Obj. 5 — Visualizações claras para diferentes públicos** | Gráficos limpos em `Matplotlib`/`Seaborn`, mapas interativos em `Folium` e dashboard HTML/Streamlit sem sobrecarga visual. |
| **Obj. 6 — Padrões, lacunas e insights acionáveis** | Identificação de janelas horárias críticas, pontos quentes geográficos, sazonalidade e limiares econômicos de abastecimento. |
| **Obj. 7 — Comunicação acessível à comunidade** | Relatório diagnóstico em linguagem simples (sem jargão técnico excessivo), recomendações práticas de direção segura/economia e apresentação didática. |
| **Obj. 8 & Metas — Entregáveis obrigatórios** | Entrega integral dos 4 produtos: **(a)** Relatório Diagnóstico, **(b)** Dashboard/Visualizações, **(c)** Apresentação Final e **(d)** Base Tratada e Documentada. |

---

## 3. Consolidação das 10 Decisões do Projeto (Seção 7 do Briefing)

### Decisão 1 — Escolha do Tema e Solicitação de Aprovação
* **Decisão:** Adoção de **Tema Próprio** voltado à **Segurança Viária, Ocorrências de Trânsito e Eficiência de Deslocamento/Combustível** com dados públicos reais, aproveitando o conhecimento de domínio estruturado no SGFrotas.
* **Submissão dentro do prazo (2 semanas):** Este documento formaliza a proposta para apreciação e validação da **Profª Orientadora Ana Carolina Carius**.

### Decisão 2 — Delimitação Geográfica
* **Núcleo Primário (Entorno Imediato da Unicarioca):** Bairro do **Rio Comprido** e bairros adjacentes da **Zona Norte e Área Central-Norte do Município do Rio de Janeiro** (Tijuca, Estácio, São Cristóvão, Praça da Bandeira, Maracanã, Catumbi, Vila Isabel, Engenho Novo, Méier, Bonsucesso e corredores da Av. Paulo de Frontin / Elevado Engenheiro Freyssinet / Túnel Rebouças / Av. Radial Oeste / Av. Brasil).
* **Recorte Complementar (Corredores Rodoviários de Integração):** Trechos metropolitanos das rodovias federais no estado/região metropolitana do **Rio de Janeiro (`UF = RJ`)** nos dados da PRF (especialmente **BR-101** e **BR-116**), que alimentam o fluxo de veículos, trabalhadores, serviços e cargas que acessam a Zona Norte.
* **Justificativa:** Mantém forte vínculo com o território da Unicarioca (Rio Comprido / Zona Norte) sem perder massa estatística consistente nos dados oficiais federais e municipais.

### Decisão 3 — Delimitação Temática (Foco Realista)
O projeto **não** tentará abarcar todo o trânsito ou toda a logística do estado. O escopo temático concentra-se em **3 eixos objetivos**:
1. **Perfil e Dinâmica dos Sinistros/Ocorrências Viárias:** frequência por hora, dia da semana, condição climática, tipo de veículo e classificação de gravidade.
2. **Sinalização/Infraestrutura Urbana e Contexto Populacional:** localização de equipamentos e fluxo viário municipal integrados ao perfil populacional da área de abrangência.
3. **Economia e Eficiência Energética (Combustíveis):** variação de preços oficiais de Gasolina, Etanol e Diesel no município do RJ, detecção estatística de outliers e cálculo do ponto de equilíbrio Etanol/Gasolina (`≤ 70%`).

### Decisão 4 — Fontes de Dados Reais e Públicas
Todas as fontes serão **100% públicas, oficiais e gratuitas**, com verificação documental de acesso e termos de uso durante a **Etapa 2**:

| Fonte | Órgão / Portal | Conteúdo Esperado | Papel na Análise | Status de Verificação |
|---|---|---|---|---|
| **Dados Abertos PRF** | Polícia Rodoviária Federal (`dados.gov.br` / Portal PRF) | Ocorrências/sinistros rodoviários detalhados (data, hora, UF, município, BR, km, causa, tipo, vítimas, lat/lon) | Análise temporal, gravidade, perfis de veículos e mapas de calor na RM/RJ | *A baixar e validar schema/anos na Etapa 2* |
| **Data.Rio / Prefeitura RJ** | Instituto Pereira Passos / CET-Rio (`data.rio`) | Datasets georreferenciados de infraestrutura viária, limites de bairros/RAs e ocorrências/mobilidade no Rio Comprido e Zona Norte | Mapeamento local do entorno da Unicarioca e cruzamento por bairro | *A confirmar endpoints/arquivos CSV/GeoJSON na Etapa 2* |
| **Série Histórica de Preços de Combustíveis** | ANP — Agência Nacional do Petróleo (`dados.gov.br` / Portal ANP) | Preços médios semanais/semestrais por município (Rio de Janeiro - RJ), bandeira e produto | Indicadores de custo operacional, paridade Etanol/Gasolina e anomalias (`IQR`/`Z-Score`) | *A baixar arquivos semestrais recentes na Etapa 2* |
| **Censo / Estimativas Populacionais** | IBGE (`censo2022.ibge.gov.br` / API SIDRA) | População e indicadores territoriais por bairros / Regiões Administrativas do RJ | Normalização per capita e contextualização socioespacial | *A consultar via API/CSV na Etapa 2* |

> **Compromisso de Transparência (Seção 11 do Briefing):** Caso alguma base específica do Data.Rio ou endpoint da PRF apresente indisponibilidade temporária ou alteração de URL no momento da coleta, isso será documentado explicitamente em `docs/CienciaDados/02_dados_brutos/README_fontes.md`, priorizando o conjunto mais completo e auditável dentre as fontes oficiais acima.

### Decisão 5 — Estratégia de Coleta Primária (Opcional e Ética)
* **Caráter Complementar:** A viabilidade integral do projeto está **100% garantida pelas bases públicas reais** (PRF, Data.Rio, ANP, IBGE), evitando risco de bloqueio de cronograma por falta de respondentes (alinhado à Seção 8 do Briefing: *"o projeto deve ser viável mesmo sem parcerias formais"*).
* **Formulário Opcional de Percepção Comunitária:** Caso haja oportunidade durante as Semanas 4–5, poderá ser aplicado um questionário digital curto e **anônimo** via **Google Forms** com colegas da Unicarioca, motoristas e moradores do entorno sobre percepção de pontos críticos viários no Rio Comprido / Zona Norte (meta ilustrativa: `20 a 40 respostas`), utilizado apenas para validar qualitativamente os achados estatísticos das bases oficiais.
* **Instrumento e Consentimento:** Qualquer coleta primária só ocorrerá mediante **Termo de Consentimento Livre e Esclarecido (TCLE)** na primeira tela do formulário (Anexo A deste documento), sem coleta de nome, CPF, placa ou e-mail.

### Decisão 6 — Ferramentas e Tecnologias Escolhidas (100% Gratuitas)
* **Linguagem e Análise:** `Python 3.12+` (`pandas`, `NumPy`) para coleta, limpeza e métricas estatísticas.
* **Banco Analítico Local:** `SQLite` (`sqlite3` / SQL) para modelagem relacional limpa e consultas analíticas auditáveis.
* **Ambiente Interativo:** `Jupyter Notebook` / `Google Colab` para o caderno oficial de Análise Exploratória de Dados (EDA).
* **Visualização e Mapas:** `Matplotlib`, `Seaborn` e `Folium` (mapas HTML interativos de calor e marcadores por coordenada geográfica).
* **Produto Final e Versionamento:** Dashboard estático/interativo em **HTML5 / JS** (e/ou `Streamlit`) conectado aos dados tratados exportados, versionado com **Git / GitHub**.

### Decisão 7 — Execução Individual, Divisão de Frentes e Ciência à Professora Orientadora

> [!IMPORTANT]
> **Registro Formal à Profª Ana Carolina Carius:** Embora a Seção 2 e a Seção 8 do Briefing prevejam a formação de grupos de 3 a 5 alunos (atribuindo 10% da nota ao critério *"Trabalho em equipe"* na Seção 12), este projeto será conduzido **integralmente de forma individual** pelo aluno **Marcio da Silva Eduardo (Matrícula: `2017101545`)**. Solicita-se respeitosamente a ciência e validação da professora orientadora quanto a essa configuração e à adaptação do critério equivalente de organização, autonomia e cumprimento integral das entregas individuais.

Para garantir viabilidade realista dentro de um semestre letivo com apenas 1 integrante, o escopo foi dimensionado de forma enxuta e modular (regra *"Escopo realista"* da Seção 11 do Briefing), organizando todas as frentes em 5 pastas sequenciais dentro de `docs/CienciaDados/`:

| Frente de Trabalho | Responsável Único | Diretório de Entrega |
|---|---|---|
| **1. Governança, Escopo & Documentação** | Marcio da Silva Eduardo (`2017101545`) | `docs/CienciaDados/01_escopo/` |
| **2. Engenharia de Coleta (Scripts & Fontes)** | Marcio da Silva Eduardo (`2017101545`) | `docs/CienciaDados/02_dados_brutos/` |
| **3. Pipeline de Limpeza, SQL & Dicionário** | Marcio da Silva Eduardo (`2017101545`) | `docs/CienciaDados/03_dados_tratados/` |
| **4. Análise Exploratória (EDA) & Mapas** | Marcio da Silva Eduardo (`2017101545`) | `docs/CienciaDados/04_notebooks_eda/` |
| **5. Produto Final, Dashboard & Apresentação** | Marcio da Silva Eduardo (`2017101545`) | `docs/CienciaDados/05_produto_relatorio/` |

### Decisão 8 — Escopo do Produto Final (4 Entregas Obrigatórias da Seção 5)
Ao final da Etapa 5, serão entregues em `docs/CienciaDados/05_produto_relatorio/` (com insumos das etapas anteriores):
1. **Base de Dados Tratada e Documentada:** Arquivos limpos em CSV/Parquet + banco `SQLite`, acompanhados de **Dicionário de Dados** e log de transformações (`03_dados_tratados/`).
2. **Caderno Analítico (EDA):** Notebook `.ipynb` executado de ponta a ponta com estatísticas, indicadores, detecção de anomalias e gráficos exportados (`04_notebooks_eda/`).
3. **Dashboard / Conjunto de Visualizações:** Painel interativo (`HTML`/`Folium` ou `Streamlit`) exibindo KPIs de segurança viária no RJ / Zona Norte, séries horárias e evolução de preços de combustíveis.
4. **Relatório Diagnóstico + Apresentação Final:** Documento diagnóstico em linguagem acessível para a comunidade e roteiro/slides de apresentação para a turma.

### Decisão 9 — Estratégia de Comunicação com a Comunidade
* **Linguagem Acessível (Sem Jargão):** Os resultados numéricos (ex.: picos de sinistros por faixa horária, Z-score de preços, paridade etanol/gasolina) serão traduzidos em frases práticas de utilidade pública (ex.: *"Quais horários exigem atenção redobrada ao trafegar pelo corredor Rio Comprido – Av. Brasil?"* e *"Quando compensa abastecer com etanol na Zona Norte/RJ?"*).
* **Formato Compartilhável:** Publicação de versão HTML auto-contida (imprimível em PDF e abrível em qualquer navegador sem exigir instalação de Python pela comunidade) e apresentação visual objetiva para exposição em sala e devolução comunitária.

### Decisão 10 — Aspectos Éticos, Privacidade e Integridade Acadêmica (LGPD)
* **Conformidade com a LGPD (Lei nº 13.709/2018):**
  * Utilização prioritária de bases públicas já anonimizadas e disponibilizadas sob política de Dados Abertos governamentais.
  * **Zero dados pessoais identificáveis (PII):** Nenhuma base conterá nomes de motoristas, CPFs, CNHs, placas individuais de veículos ou endereços residenciais privados.
  * Caso seja aplicado formulário complementar na comunidade, exigirá TCLE explícito, opção de desistência imediata e publicação apenas de estatísticas agregadas.
* **Integridade Acadêmica:** Proibição absoluta de fabricação/simulação artificial de dados como se fossem reais. Todo código, gráfico e número do relatório será derivado diretamente da execução auditável dos scripts e notebooks sobre os arquivos brutos salvos em `02_dados_brutos/`.

---

## 4. Cronograma Individual Detalhado (5 Etapas — 15 Semanas)

| Etapa | Período Sugerido | Atividades Principais | Entregável Concreto & Caminho | Critério de Verificação |
|---|---|---|---|---|
| **Etapa 1: Compreensão do Problema** | Semanas 1–3 | Definição de Tema Próprio, recorte Rio Comprido/Zona Norte RJ, levantamento de fontes oficiais, definição de TCLE e aprovação pela Profª Orientadora | `Documento_Escopo_Ciencia_Dados.md` e `.html` (`01_escopo/`) | Checklist de aderência às 10 decisões da Seção 7 do Briefing |
| **Etapa 2: Coleta de Dados Públicos Reais** | Semanas 3–6 | Scripts Python para download de bases oficiais (PRF RJ, Data.Rio, ANP RJ, IBGE); validação de encoding e schema; (opcional) formulário TCLE | Datasets brutos + `README_fontes.md` com URLs e datas (`02_dados_brutos/`) | Arquivos brutos íntegros + registro reprodutível de origem |
| **Etapa 3: Tratamento, Limpeza e SQL** | Semanas 6–8 | Pipeline `pandas` (nulos, duplicatas, datas, filtro geográfico RJ/Zona Norte, anonimização preventiva), carga em `SQLite` e Dicionário de Dados | Base limpa (`CSV`/`Parquet`/`SQLite`) + Relatório Antes vs. Depois (`03_dados_tratados/`) | Script executado sem erro; contagem de linhas e nulos auditada |
| **Etapa 4: Análise Exploratória (EDA) e KPIs** | Semanas 8–11 | Notebook `.ipynb`: distribuições temporais, séries de preços ANP, cálculo de indicadores, detecção de outliers (`IQR`/`Z-Score`) e mapas `Folium` | Notebook executado + gráficos PNG/HTML em `figuras/` (`04_notebooks_eda/`) | Todas as células executadas e 4 subperguntas respondidas |
| **Etapa 5: Produto Final e Comunicação** | Semanas 11–15 | Construção do Dashboard interativo, redação do Relatório Diagnóstico em linguagem comunitária e criação da Apresentação Final | Relatório + Dashboard + Apresentação (`05_produto_relatorio/`) | Cumprimento dos 4 produtos obrigatórios da Seção 5 |

---

## 5. Mapeamento para os Critérios de Avaliação (Seção 12 do Briefing)

| Critério Oficial | Peso | Evidência Planejada no Repositório |
|---|---|---|
| **Compreensão do problema** | **15%** | Este documento (`01_escopo/`), perguntas investigáveis claras e delimitação realista. |
| **Coleta e tratamento de dados** | **20%** | Scripts reproduzíveis (`02_dados_brutos/`), pipeline `pandas`/`SQLite`, dicionário de dados e relatório Antes vs. Depois (`03_dados_tratados/`). |
| **Análise e indicadores** | **25%** | Notebook `.ipynb` completo (`04_notebooks_eda/`) com KPIs territoriais/operacionais, séries temporais, cruzamentos e anomalias estatísticas. |
| **Visualização e comunicação** | **20%** | Mapas `Folium`, gráficos claros (`Matplotlib`/`Seaborn`) e texto diagnóstico em linguagem acessível à comunidade (`05_produto_relatorio/`). |
| **Produto final** | **10%** | Dashboard interativo funcional conectado aos dados tratados + apresentação final pronta para exposição. |
| **Organização e participação (Individual)** | **10%** | Histórico documental completo, versionamento estruturado em `docs/CienciaDados/` e acompanhamento periódico com a Profª Orientadora *(sujeito à validação docente para execução individual)*. |

---

## 6. Checklist de Aderência ao Briefing (Etapa 1)

- [x] **Tema definido dentro do prazo inicial** com justificativa clara de convergência SGFrotas + Ciência de Dados.
- [x] **Localização geográfica definida** centrada no entorno da Unicarioca (**Rio Comprido / Zona Norte RJ**) e corredores metropolitanos de acesso.
- [x] **Fontes de dados reais e gratuitas identificadas** (PRF Dados Abertos, Data.Rio/CET-Rio, ANP, IBGE), sem dados inventados/simulados.
- [x] **Restrições atendidas:** orçamento zero, ferramentas abertas gratuitas, volume gerenciável em notebook local/Colab e independência de parceria formal.
- [x] **Privacidade e LGPD garantidas:** zero dados pessoais identificáveis; TCLE estruturado previsto para eventual coleta primária opcional.
- [x] **Transparência sobre autoria:** registro explícito de execução individual por **Marcio da Silva Eduardo (`2017101545`)** submetido à aprovação da Profª **Ana Carolina Carius**.

---

## Anexo A — Modelo de TCLE Simplificado (Uso Apenas se Houver Formulário Opcional na Etapa 2)

> **TERMO DE CONSENTIMENTO LIVRE E ESCLARECIDO (TCLE) — PESQUISA ACADÊMICA DE EXTENSÃO**  
> Você está sendo convidado(a) a responder a um breve questionário acadêmico vinculado à disciplina **Projeto de Extensão em Ciência de Dados** do **Centro Universitário Unicarioca**, conduzido pelo estudante **Marcio da Silva Eduardo** (Matrícula `2017101545`), sob orientação da **Profª Ana Carolina Carius**.  
> 1. **Objetivo:** Compreender a percepção da comunidade do entorno do Rio Comprido e Zona Norte do RJ sobre pontos de risco viário, mobilidade e custos de deslocamento.  
> 2. **Privacidade e Anonimato (LGPD — Lei nº 13.709/2018):** Não coletamos nome, e-mail, CPF, telefone ou placa de veículo. As respostas serão analisadas exclusivamente de forma estatística e agregada.  
> 3. **Voluntariedade:** Sua participação é totalmente voluntária, gratuita e você pode interromper o preenchimento a qualquer momento sem qualquer prejuízo.  
> *( ) Li, compreendi os termos e concordo voluntariamente em participar.*
