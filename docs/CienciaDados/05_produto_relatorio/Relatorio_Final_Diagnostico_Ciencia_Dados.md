# 📑 Relatório Final Diagnóstico — Projeto de Extensão em Ciência de Dados (2026.2)

> **Instituição:** Centro Universitário Unicarioca • **Curso:** Engenharia da Computação  
> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`)  
> **Professor(a) Orientador(a):** Ana Carolina Carius  
> **Aluno Responsável (Execução Individual):** Marcio da Silva Eduardo (`2017101545` — `marcioeduardo.ti@gmail.com`)  

---

## 1. Resumo Executivo e Problema da Comunidade
Este relatório consolida os resultados integrais do projeto extensionista voltado ao entorno do campus **Rio Comprido** da Unicarioca e à **Zona Norte do Rio de Janeiro**, unindo conceitos de segurança viária e eficiência de frota (domínio *SGFrotas*) a **dados públicos 100% reais** da **PRF**, **ANP**, **IBGE (Censo 2022)** e **Data.Rio (Prefeitura do Rio)**.

Ao longo da investigação, analisamos **11.939 ocorrências rodoviárias no RJ** (`2025-01-01` a `2026-10-31`), **17.214 registros semanais de preços de combustíveis no município do Rio de Janeiro** (`2025-07-02` a `2026-06-29`), **165 bairros integrados ao Censo 2022** e **145 estações + 427.05 km de ciclovias**.

---

## 2. Limpeza e Tratamento dos Dados (Auditoria Antes vs. Depois — Cláusula 25)
Seguindo a Cláusula 25 do Plano de Ação oficial, executou-se auditoria formal (*Data Profiling*) via script reproduzível `03_dados_tratados/limpar_e_estruturar.py` (`seed = 42`), garantindo conformidade com a **LGPD** (remoção de CNPJs/razões sociais granulares da ANP) e validação espacial de coordenadas no território do Rio de Janeiro.

# 🧪 Relatório de Auditoria e Qualidade dos Dados (Antes vs. Depois — Cláusula 25)

> **Script Gerador:** `docs/CienciaDados/03_dados_tratados/limpar_e_estruturar.py` (`seed = 42`)  
> **Aluno Responsável:** Marcio da Silva Eduardo (`2017101545`)  

## 1. Comparativo Quantitativo (Antes vs. Depois)

| Base de Dados | Linhas Brutas (Total) | Recorte Bruto Alvo | Linhas Tratadas Finais | Nulos Totais no Recorte ANTES | Nulos Totais DEPOIS | % Nulos Críticos DEPOIS |
|---|---:|---:|---:|---:|---:|---:|
| **PRF Sinistros (`2025+2026`)** | 133,741 | 11,939 (UF=RJ) | 11,939 | 28 (0 em colunas críticas) | 0 | **0.00%** |
| **ANP Combustíveis (`2025.02+2026.01`)** | 806,620 | 17,214 (Rio de Janeiro) | 17,214 | 31,148 (incl. `Valor de Compra`/`Complemento`) | 0 | **0.00%** |
| **Bairros Data.Rio + IBGE Censo 2022** | 165 | 165 polígonos | 165 registros únicos | 0 | 0 | **0.00%** |
| **Mobilidade (Metrô + SuperVia / Ciclovias)** | 640 | Município RJ | 145 estações / 495 trechos | N/A (flags opcionais no GeoJSON) | 0 | **0.00%** |

## 2. Decisões Técnicas de Tratamento Documentadas
1. **Codificação e Separação Decimal Brasileira:** Arquivos PRF lidos em `latin1` e ANP em `utf-8-sig` (separador `;`). Valores como `latitude`, `longitude`, `km` e `valor_venda` tiveram `,` convertido em `.` antes do cast numérico.
2. **Consistência Espacial (Cláusula 25):** Todos os sinistros fora do quadrilátero geográfico do Estado do Rio de Janeiro (`lat ∈ [-23.45, -20.70]`, `lon ∈ [-44.95, -40.90]`) foram auditados (`outliers geo removidos = 0`).
3. **Tratamento de Nulos Críticos (< 1% Meta Atingida):** Na base ANP, a coluna `Valor de Compra` possuía ausência quase total nas coletas abertas e foi descartada junto com identificadores privados (`CNPJ`/`Razão Social`), substituídos por `id_revenda_anon` (hash de 12 hex, conformidade LGPD). Na PRF, categorias nulas (`classificacao_acidente`, etc.) foram padronizadas como `Não Informado`.
4. **Integração Bairros + Censo:** Os `165` registros territoriais originais do Data.Rio foram consolidados em `165` bairros únicos no Município do Rio de Janeiro e cruzados com a API SIDRA/IBGE Censo 2022 (`cod_ibge_bairro`), calculando densidade demográfica (`hab/km²`) e distância geodésica ao centroide oficial de **Rio Comprido** (`Unicarioca`).


---

## 3. Análise Exploratória, Indicadores e Interpretação Crítica (Cláusula 26)

### 3.1 Paradoxo da Letalidade Noturna e Corredores de Acesso (Perguntas 1 e 2)
* **O que os dados mostram:** Embora a tarde (`12h–17h`, `3.659` ocorrências) e a manhã (`06h–11h`, `3.566`) registrem maior volume de colisões, **Noite e Madrugada somam `404` dos `638` óbitos (`63,3%`)**. Na madrugada (`00h–05h`), a taxa atinge **`11.89` óbitos a cada 100 sinistros**, quase quatro vezes superior à manhã (`3.0%`). A **BR-101** (`4.510` sinistros) e a **BR-116** (`3.363` sinistros) concentram **`65,9%`** das ocorrências estaduais, com `2.313` ocorrências em um raio de `25 km` do campus Rio Comprido.
* **Relevância social:** Orienta estudantes noturnos, motociclistas e motoristas da Zona Norte quanto aos riscos específicos dos retornos noturnos e de fins de semana (`sexta-feira`, `domingo` e `sábado`).

### 3.2 Fatores Associados e Causas Predominantes (Pergunta 3)
* **O que os dados mostram:** **Ausência de reação do condutor** (`2.062`) e **Reação tardia ou ineficiente** (`1.935`) representam **`33,5%`** de todos os sinistros no RJ, superando largamente falhas mecânicas (`731`).
* **Relevância social:** Evidencia que medidas comportamentais e educativas (redução de distrações e manutenção de distância segura) possuem maior potencial preventivo do que intervenções meramente mecânicas.

### 3.3 Dinâmica de Preços de Combustíveis e Paridade 70% (Pergunta 4)
* **O que os dados mostram:** No município do Rio de Janeiro, a média anual foi de **R$ 6.204/L (Gasolina)**, **R$ 4.718/L (Etanol)**, **R$ 6.434/L (Diesel S10)** e **R$ 4.281/m³ (GNV)**. Em **todos os 12 meses analisados**, a paridade `Etanol / Gasolina` permaneceu acima de `70%` (entre `73,5%` em jul/2025 e `80,6%` em fev/2026).
* **Relevância social:** Desconstrói a decisão intuitiva de escolher etanol apenas pelo menor preço nominal na bomba, gerando economia direta para moradores e trabalhadores de transporte da região.

### 3.4 Anomalias (`IQR` / `Z-Score`) e Entorno Rio Comprido (Pergunta 5)
* **O que os dados mostram:** Foram detectados **`54` valores atípicos via `IQR`** e **`55` desvios com `|Z-Score| > 2,5`** na Gasolina Comum. O entorno da Unicarioca/ZN apresentou preço médio inferior (`R$ 6.156/L` vs. `R$ 6.218/L` nos demais bairros). Territorialmente, o **Rio Comprido** (`40.269` habitantes; `12,045.8 hab/km²`) integra um bloco de `33` bairros com `970.700` habitantes, servido por `42` estações ferroviárias/metroviárias e `129.1 km` de ciclovias no raio de `8 km`.

---

## 4. Recomendações Práticas e Limitações Reconhecidas
1. **Recomendações:** Campanhas de direção defensiva noturna no entorno universitário; uso do simulador do dashboard para checar a regra dos 70% antes de abastecer; priorização de modais ferroviários (`Metrô`/`SuperVia`) nos horários de pico de sinistros.
2. **Limitações:** A base da PRF abrange exclusivamente rodovias federais (não contemplando colisões exclusivamente em vias municipais internas sem cruzamento com BRs), e os dados da PRF 2026 encerram-se em `2026-10-31` conforme a última atualização publicada pelo órgão até a extração. Da mesma forma, os dados do Censo 2022 retratam o último recenseamento oficial disponível.

---

## Apêndice A — Autoavaliação e Reflexão sobre a Prática (Cláusula 30)

Conduzir integralmente este projeto de extensão de forma individual exigiu disciplina técnica e maturidade metodológica para percorrer todo o ciclo da Ciência de Dados — da extração bruta em portais governamentais reais até a tradução acessível dos achados para quem vive e estuda no entorno do Rio Comprido. Tecnicamente, o maior desafio prático foi lidar com a heterogeneidade de dados reais não higienizados: codificações `latin1` e `utf-8-sig`, separadores decimais com vírgula brasileira, colunas com alta ausência de preenchimento (como `Valor de Compra` na ANP) e a necessidade de anonimizar identificadores comerciais conforme a LGPD mantendo a integridade analítica em `SQLite` e `pandas`.

Do ponto de vista socioemocional e extensionista, o contato analítico com o território ao redor da Unicarioca transformou números aparentemente abstratos em realidade concreta. Perceber nos dados que quase dois terços das mortes viárias ocorrem à noite e na madrugada, ou que o estudante e motorista fluminense perde dinheiro ao escolher etanol por hábito sem checar a paridade mensal acima de 70%, evidenciou que o papel do cientista da computação vai além de programar gráficos: envolve responsabilidade ética com a verdade das fontes e empatia para comunicar recomendações claras que empoderem a comunidade local.
