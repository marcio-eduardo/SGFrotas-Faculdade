# 📖 Dicionário de Dados — Base Tratada (`03_dados_tratados/`)

> **Banco SQLite:** `ciencia_dados_rj.sqlite` (5 tabelas principais + 2 views analíticas)  

## 1. `tb_prf_sinistros_rj` (`prf_sinistros_rj_tratado.csv/.parquet`)

| Coluna | Tipo | Nulos | Exemplo Real |
|---|---|---:|---|
| `id` | `float64` | 0 | `652778.0` |
| `ano` | `int64` | 0 | `2025` |
| `mes` | `int64` | 0 | `1` |
| `ano_mes` | `object` | 0 | `2025-01` |
| `data_inversa` | `object` | 0 | `2025-01-02` |
| `dia_semana` | `object` | 0 | `quinta-feira` |
| `hora` | `int64` | 0 | `14` |
| `faixa_horaria` | `object` | 0 | `Tarde (12h-17h)` |
| `uf` | `object` | 0 | `RJ` |
| `br` | `int64` | 0 | `101` |
| `km` | `float64` | 0 | `331.0` |
| `municipio` | `object` | 0 | `RIO DE JANEIRO` |
| `na_rm_rj` | `bool` | 0 | `True` |
| `causa_acidente` | `object` | 0 | `Ausência de reação do condutor` |
| `tipo_acidente` | `object` | 0 | `Colisão traseira` |
| `classificacao_acidente` | `object` | 0 | `Com Vítimas Feridas` |
| `fase_dia` | `object` | 0 | `Pleno dia` |
| `condicao_metereologica` | `object` | 0 | `Céu Claro` |
| `tipo_pista` | `object` | 0 | `Dupla` |
| `pessoas` | `int64` | 0 | `4` |
| `mortos` | `int64` | 0 | `0` |
| `feridos_leves` | `int64` | 0 | `1` |
| `feridos_graves` | `int64` | 0 | `1` |
| `feridos` | `int64` | 0 | `2` |
| `ilesos` | `int64` | 0 | `2` |
| `veiculos` | `int64` | 0 | `2` |
| `indice_gravidade` | `int64` | 0 | `3` |
| `latitude` | `float64` | 0 | `-22.867662` |
| `longitude` | `float64` | 0 | `-43.195337` |
| `dist_unicarioca_km` | `float64` | 0 | `6.96` |

## 2. `tb_anp_combustiveis_rio` (`anp_combustiveis_rj_tratado.csv/.parquet`)

| Coluna | Tipo | Nulos | Exemplo Real |
|---|---|---:|---|
| `id_revenda_anon` | `object` | 0 | `121922919182` |
| `ano` | `int64` | 0 | `2025` |
| `mes` | `int64` | 0 | `7` |
| `ano_mes` | `object` | 0 | `2025-07` |
| `semana_iso` | `object` | 0 | `2025-W27` |
| `data_iso` | `object` | 0 | `2025-07-02` |
| `bairro` | `object` | 0 | `BRAZ DE PINA` |
| `no_entorno_unicarioca` | `bool` | 0 | `False` |
| `produto` | `object` | 0 | `DIESEL` |
| `valor_venda` | `float64` | 0 | `5.79` |
| `bandeira` | `object` | 0 | `BRANCA` |

## 3. `tb_bairros_censo_rio` (`bairros_ibge_datario_rj.csv/.parquet`)

| Coluna | Tipo | Nulos | Exemplo Real |
|---|---|---:|---|
| `cod_bairro_rio` | `object` | 0 | `070` |
| `cod_ibge_bairro` | `object` | 0 | `3304557060` |
| `bairro` | `object` | 0 | `ABOLICAO` |
| `regiao_adm` | `object` | 0 | `MEIER` |
| `area_plane` | `object` | 0 | `3` |
| `no_entorno_unicarioca` | `bool` | 0 | `False` |
| `pop_2010` | `int64` | 0 | `11356` |
| `pop_oficial_2022` | `int64` | 0 | `9196` |
| `variacao_pop_2010_2022_pct` | `float64` | 0 | `-19.02` |
| `domicilios_2022` | `int64` | 0 | `4780` |
| `area_km2` | `float64` | 0 | `0.616` |
| `densidade_hab_km2` | `float64` | 0 | `14928.6` |
| `lat_centroide` | `float64` | 0 | `-22.884698` |
| `lon_centroide` | `float64` | 0 | `-43.300134` |
| `dist_rio_comprido_km` | `float64` | 0 | `10.7` |

## 4. `tb_estacoes_transporte_rio` (`mobilidade_estacoes_rj.csv`)

| Coluna | Tipo | Nulos | Exemplo Real |
|---|---|---:|---|
| `modal` | `object` | 0 | `METRO` |
| `nome_estacao` | `object` | 0 | `PAVUNA` |
| `latitude` | `float64` | 0 | `-22.806633` |
| `longitude` | `float64` | 0 | `-43.36489` |
| `dist_rio_comprido_km` | `float64` | 0 | `21.12` |
| `raio_8km_entorno` | `bool` | 0 | `False` |

## 5. `tb_ciclovias_rio` (`mobilidade_ciclovias_rj.csv`)

| Coluna | Tipo | Nulos | Exemplo Real |
|---|---|---:|---|
| `id_trecho` | `int64` | 0 | `1` |
| `status` | `object` | 0 | `Implantada` |
| `fluxo` | `object` | 0 | `Bidirecional` |
| `extensao_m` | `float64` | 0 | `998.54` |
| `latitude_ref` | `float64` | 0 | `-22.885254` |
| `longitude_ref` | `float64` | 0 | `-43.669004` |
| `dist_rio_comprido_km` | `float64` | 0 | `47.52` |
| `raio_8km_entorno` | `bool` | 0 | `False` |

