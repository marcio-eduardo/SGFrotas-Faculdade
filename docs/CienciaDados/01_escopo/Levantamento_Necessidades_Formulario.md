# 📝 Resposta do Formulário — Levantamento Técnico das Necessidades

> **Disciplina:** Projeto de Extensão em Ciência de Dados (`2026.2`)  
> **Campo 1 — Nome (Execução Individual):** `Marcio da Silva Eduardo` (Matrícula: `2017101545`)  

---

## Campo 2 — Necessidades do Projeto (Texto Pronto para Copiar e Colar)

```text
LEVANTAMENTO TÉCNICO DE NECESSIDADES — PROJETO DE EXTENSÃO EM CIÊNCIA DE DADOS (2026.2)

1. CONTEXTO, TEMA E PROBLEMA IDENTIFICADO
Tema Próprio alinhado ao Tema 4 do Briefing (Mobilidade Urbana) e à base conceitual de gestão viária/frotas (domínio SGFrotas): "Ciência de Dados Aplicada à Segurança Viária, Padrões de Ocorrências de Trânsito e Eficiência Energética no Entorno da Unicarioca (Rio Comprido / Zona Norte RJ) e Corredores Metropolitanos".
Demanda social: Moradores, estudantes, motoristas e pequenos operadores de veículos da Zona Norte do RJ e do entorno do campus Rio Comprido enfrentam concentração de sinistros em corredores de acesso, horários críticos de tráfego e oscilação expressiva nos custos de combustíveis, sem acesso a diagnósticos públicos integrados e em linguagem acessível.

2. PERGUNTA CENTRAL E OBJETIVOS TÉCNICOS
Pergunta norteadora: Quais padrões temporais, espaciais e operacionais caracterizam os sinistros viários e a dinâmica dos preços de combustíveis no entorno do Rio Comprido, Zona Norte do RJ e corredores metropolitanos de acesso, e como indicadores estatísticos em um dashboard acessível podem apoiar a prevenção de riscos e decisões mais econômicas?
Necessidades analíticas:
- Identificar picos horários, dias críticos, vias/trechos de maior risco e fatores associados à gravidade dos sinistros;
- Mapear infraestrutura viária e contexto demográfico no recorte geográfico Rio Comprido / Zona Norte RJ;
- Analisar a série histórica oficial de preços de combustíveis (Gasolina, Etanol e Diesel) no município do RJ, calculando paridade energética (regra dos 70%) e detectando anomalias (IQR / Z-Score).

3. NECESSIDADES DE DADOS E EVIDÊNCIAS (FONTES PÚBLICAS REAIS)
Para evitar dados sintéticos ou suposições e viabilizar o projeto sem dependência de parcerias formais, identificou-se a necessidade de coletar e integrar exclusivamente bases públicas gratuitas e auditáveis:
- Dados Abertos da PRF (Polícia Rodoviária Federal): registros de sinistros/ocorrências no RJ (data, hora, rodovia, município, causa, vítimas e coordenadas);
- Data.Rio / CET-Rio (Prefeitura do Rio): malha de bairros/RAs e dados georreferenciados de infraestrutura/mobilidade urbana;
- ANP (Agência Nacional do Petróleo): série histórica de preços médios de combustíveis no município do Rio de Janeiro;
- IBGE (Censo/SIDRA): dados populacionais por bairros/regiões para normalização de indicadores.
- Coleta primária opcional: se aplicada na Etapa 2, formulário anônimo curto (Google Forms) com TCLE para percepção comunitária local.

4. NECESSIDADES DE INFRAESTRUTURA, FERRAMENTAS E TRATAMENTO
- Pipeline de engenharia e limpeza de dados: Python 3.12+ (pandas, NumPy) e SQLite para tratamento de valores ausentes, padronização de datas/codificações, remoção de duplicatas, filtro geográfico e geração de Dicionário de Dados + comparativo Antes vs. Depois;
- Análise Exploratória (EDA) e Visualização: Jupyter Notebook / Google Colab, Matplotlib, Seaborn e mapas geoespaciais interativos com Folium;
- Produto final comunicável: Dashboard interativo em HTML/Streamlit (acessível sem instalação técnica), Relatório Diagnóstico sem jargão técnico e Apresentação Final, com versionamento em Git/GitHub.

5. REQUISITOS ÉTICOS, LGPD E VIABILIDADE
Conformidade integral com a LGPD (Lei nº 13.709/2018): uso exclusivo de bases públicas agregadas/anonimizadas, sem coleta ou exposição de dados pessoais identificáveis (CPF, CNH, nomes ou placas individuais), TCLE obrigatório caso haja formulário complementar e compromisso absoluto com dados reais e auditáveis.
```
