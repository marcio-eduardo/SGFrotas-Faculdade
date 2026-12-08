# 🧪 Relatório de Auditoria e Qualidade dos Dados (Antes vs. Depois — Cláusula 25)

> **Script Gerador:** `docs/CienciaDados/03_dados_tratados/limpar_e_estruturar.py` (`seed = 42`)  
> **Aluno Responsável:** Marcio da Silva Eduardo (`2013101545`)  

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
