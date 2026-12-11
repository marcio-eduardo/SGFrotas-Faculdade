# 📚 Catálogo Oficial das Fontes Coletadas (`02_dados_brutos/`)

> **Data/Hora da Extração (UTC):** `2026-12-08 18:13:09 UTC`  
> **Script Responsável:** `docs/CienciaDados/02_dados_brutos/coletar_dados_publicos.py`  
> **Aluno Responsável:** Marcio da Silva Eduardo (`2017101545`)  

Todas as bases abaixo são **100% reais, públicas e oficiais**, coletadas diretamente das APIs e portais governamentais sem qualquer geração sintética.

## 1. Registro Auditável de Downloads

| Fonte | Órgão | Arquivo Bruto | Tamanho (MB) | Validação / Extraídos | SHA-256 (16 hex) | Licença |
|---|---|---|---:|---|---|---|
| **PRF — Sinistros por Ocorrência (2025)** | Polícia Rodoviária Federal (Portal Dados Abertos) | `prf_datatran_2025.zip` | 3.55 | prf_acidentes_2025__datatran2025.csv | `52c8a631ac9d428b` | Dados Abertos Gov.br / LAI (Lei nº 12.527/2011) |
| **PRF — Sinistros por Ocorrência (2026)** | Polícia Rodoviária Federal (Portal Dados Abertos) | `prf_datatran_2026.zip` | 3.00 | prf_acidentes_2026__datatran2026.csv | `1809ee0f19b4a9de` | Dados Abertos Gov.br / LAI (Lei nº 12.527/2011) |
| **ANP — Série Histórica de Preços de Combustíveis (2º Semestre 2025)** | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis | `anp_ca_2025_02.zip` | 16.51 | anp_combustiveis_2025_02__Preços semestrais - AUTOMOTIVOS_2025.02.csv | `73faa3197a3813ba` | Dados Abertos Gov.br / LAI (Lei nº 12.527/2011) |
| **ANP — Série Histórica de Preços de Combustíveis (1º Semestre 2026)** | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis | `anp_ca_2026_01.zip` | 7.88 | anp_combustiveis_2026_01__Preços semestrais - AUTOMOTIVOS_2026_01.csv | `e2799f8241cb2ae9` | Dados Abertos Gov.br / LAI (Lei nº 12.527/2011) |
| **IBGE SIDRA (Tabela 9923) — População Residente por Bairro do Rio de Janeiro (2022)** | Instituto Brasileiro de Geografia e Estatística (IBGE) | `ibge_censo2022_bairros_rj.json` | 0.05 | 163 registros JSON | `11d5aed24db7d120` | Dados Abertos IBGE (Uso público com atribuição) |
| **Data.Rio / IPP — Limites Administrativos de Bairros (Censo 2022 - Centroides/Atributos)** | Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro | `datario_bairros_rj.geojson` | 4.02 | 165 features GeoJSON | `8b4e7995490c17e4` | Portal Data.Rio — Dados Abertos PCRJ |
| **Data.Rio / IPP — Rede Cicloviária do Município do Rio de Janeiro** | Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro | `datario_ciclovias_rj.geojson` | 0.70 | 495 features GeoJSON | `18624edf86e4c127` | Portal Data.Rio — Dados Abertos PCRJ |
| **Data.Rio / IPP — Estações de Metrô do Rio de Janeiro** | Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro | `datario_estacoes_metro_rj.geojson` | 0.02 | 41 features GeoJSON | `c598b5772dea1f63` | Portal Data.Rio — Dados Abertos PCRJ |
| **Data.Rio / IPP — Estações da SuperVia (Trens Urbanos) no Rio de Janeiro** | Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro | `datario_estacoes_supervia_rj.geojson` | 0.06 | 104 features GeoJSON | `4b7119fcb73ad055` | Portal Data.Rio — Dados Abertos PCRJ |

## 2. URLs Exatas de Origem

- **prf_acidentes_2025**: `https://drive.usercontent.google.com/download?id=1-G3MdmHBt6CprDwcW99xxC4BZ2DU5ryR&export=download&confirm=t`
- **prf_acidentes_2026**: `https://drive.usercontent.google.com/download?id=1A3IirNm0AzRaSosA1IS94DOVmvKsn0Ol&export=download&confirm=t`
- **anp_combustiveis_2025_02**: `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsas/ca/ca-2025-02.zip`
- **anp_combustiveis_2026_01**: `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsas/ca/ca-2026-01.zip`
- **ibge_censo2022_bairros_rj**: `https://apisidra.ibge.gov.br/values/t/9923/n102/in%20n6%203304557/v/93/p/2022`
- **datario_bairros_censo2022**: `https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Censo/Limites_administrativos_Censo_2022/MapServer/2/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson`
- **datario_ciclovias_rj**: `https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Rede_Cicloviaria/MapServer/0/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson`
- **datario_metro_rj**: `https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Transporte_publico/FeatureServer/19/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson`
- **datario_supervia_rj**: `https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Transporte_publico/FeatureServer/16/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson`
