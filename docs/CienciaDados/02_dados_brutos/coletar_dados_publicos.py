"""
Etapa 2 — Coleta Reprodutível de Dados Públicos Reais (Fase B)
Projeto de Extensão em Ciência de Dados (Unicarioca 2026.2)
Aluno Responsável: Marcio da Silva Eduardo (2013101545)

Este script baixa exclusivamente dados públicos reais e gratuitos de:
1. PRF (Polícia Rodoviária Federal) — Sinistros agrupados por ocorrência (2025 e 2026)
2. ANP (Agência Nacional do Petróleo) — Preços de Combustíveis Automotivos (2025-02 e 2026-01)
3. IBGE (API SIDRA - Censo Demográfico 2022) — População residente por bairro do Rio de Janeiro
4. Data.Rio / Prefeitura do Rio (ArcGIS REST) — Rede Cicloviária, Estações de Transporte e Limites de Bairros

Todas as descargas gravam data/hora UTC, URL oficial e hash SHA-256 em README_fontes.md.
"""

from __future__ import annotations

import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "arquivos"
RAW_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent": "Unicarioca-CienciaDados-Extensao/1.0 (Educacional)"}
TIMEOUT_SEC = 60

SOURCES: list[dict[str, str]] = [
    {
        "id": "prf_acidentes_2025",
        "nome": "PRF — Sinistros por Ocorrência (2025)",
        "orgao": "Polícia Rodoviária Federal (Portal Dados Abertos)",
        "url": "https://drive.usercontent.google.com/download?id=1-G3MdmHBt6CprDwcW99xxC4BZ2DU5ryR&export=download&confirm=t",
        "filename": "prf_datatran_2025.zip",
        "licenca": "Dados Abertos Gov.br / LAI (Lei nº 12.527/2011)",
        "tipo": "zip_csv",
    },
    {
        "id": "prf_acidentes_2026",
        "nome": "PRF — Sinistros por Ocorrência (2026)",
        "orgao": "Polícia Rodoviária Federal (Portal Dados Abertos)",
        "url": "https://drive.usercontent.google.com/download?id=1A3IirNm0AzRaSosA1IS94DOVmvKsn0Ol&export=download&confirm=t",
        "filename": "prf_datatran_2026.zip",
        "licenca": "Dados Abertos Gov.br / LAI (Lei nº 12.527/2011)",
        "tipo": "zip_csv",
    },
    {
        "id": "anp_combustiveis_2025_02",
        "nome": "ANP — Série Histórica de Preços de Combustíveis (2º Semestre 2025)",
        "orgao": "Agência Nacional do Petróleo, Gás Natural e Biocombustíveis",
        "url": "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsas/ca/ca-2025-02.zip",
        "filename": "anp_ca_2025_02.zip",
        "licenca": "Dados Abertos Gov.br / LAI (Lei nº 12.527/2011)",
        "tipo": "zip_csv",
    },
    {
        "id": "anp_combustiveis_2026_01",
        "nome": "ANP — Série Histórica de Preços de Combustíveis (1º Semestre 2026)",
        "orgao": "Agência Nacional do Petróleo, Gás Natural e Biocombustíveis",
        "url": "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsas/ca/ca-2026-01.zip",
        "filename": "anp_ca_2026_01.zip",
        "licenca": "Dados Abertos Gov.br / LAI (Lei nº 12.527/2011)",
        "tipo": "zip_csv",
    },
    {
        "id": "ibge_censo2022_bairros_rj",
        "nome": "IBGE SIDRA (Tabela 9923) — População Residente por Bairro do Rio de Janeiro (2022)",
        "orgao": "Instituto Brasileiro de Geografia e Estatística (IBGE)",
        "url": "https://apisidra.ibge.gov.br/values/t/9923/n102/in%20n6%203304557/v/93/p/2022",
        "filename": "ibge_censo2022_bairros_rj.json",
        "licenca": "Dados Abertos IBGE (Uso público com atribuição)",
        "tipo": "json",
    },
    {
        "id": "datario_bairros_censo2022",
        "nome": "Data.Rio / IPP — Limites Administrativos de Bairros (Censo 2022 - Centroides/Atributos)",
        "orgao": "Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro",
        "url": "https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Censo/Limites_administrativos_Censo_2022/MapServer/2/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson",
        "filename": "datario_bairros_rj.geojson",
        "licenca": "Portal Data.Rio — Dados Abertos PCRJ",
        "tipo": "geojson",
    },
    {
        "id": "datario_ciclovias_rj",
        "nome": "Data.Rio / IPP — Rede Cicloviária do Município do Rio de Janeiro",
        "orgao": "Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro",
        "url": "https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Rede_Cicloviaria/MapServer/0/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson",
        "filename": "datario_ciclovias_rj.geojson",
        "licenca": "Portal Data.Rio — Dados Abertos PCRJ",
        "tipo": "geojson",
    },
    {
        "id": "datario_metro_rj",
        "nome": "Data.Rio / IPP — Estações de Metrô do Rio de Janeiro",
        "orgao": "Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro",
        "url": "https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Transporte_publico/FeatureServer/19/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson",
        "filename": "datario_estacoes_metro_rj.geojson",
        "licenca": "Portal Data.Rio — Dados Abertos PCRJ",
        "tipo": "geojson",
    },
    {
        "id": "datario_supervia_rj",
        "nome": "Data.Rio / IPP — Estações da SuperVia (Trens Urbanos) no Rio de Janeiro",
        "orgao": "Instituto Pereira Passos / Prefeitura da Cidade do Rio de Janeiro",
        "url": "https://pgeo3.rio.rj.gov.br/arcgis/rest/services/Transporte_Trafego/Transporte_publico/FeatureServer/16/query?where=1%3D1&outFields=*&returnGeometry=true&outSR=4326&f=geojson",
        "filename": "datario_estacoes_supervia_rj.geojson",
        "licenca": "Portal Data.Rio — Dados Abertos PCRJ",
        "tipo": "geojson",
    },
]


def sha256_file(path: Path) -> str:
    """Calcula SHA-256 em blocos para auditoria de integridade."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_file(url: str, dest: Path) -> int:
    """Baixa arquivo via streaming HTTP com validação de status."""
    with requests.get(url, headers=HEADERS, stream=True, timeout=TIMEOUT_SEC) as resp:
        resp.raise_for_status()
        total = 0
        with dest.open("wb") as fh:
            for chunk in resp.iter_content(chunk_size=65536):
                if chunk:
                    fh.write(chunk)
                    total += len(chunk)
    return total


def extract_zip(zip_path: Path, target_dir: Path, prefix: str) -> list[str]:
    """Descompacta CSVs de arquivos ZIP preservando rastreabilidade por prefixo."""
    extracted: list[str] = []
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            if member.is_dir():
                continue
            safe_name = f"{prefix}__{Path(member.filename).name}"
            out_path = target_dir / safe_name
            with zf.open(member) as src, out_path.open("wb") as dst:
                dst.write(src.read())
            extracted.append(safe_name)
    return extracted


def validate_payload(source: dict[str, str], file_path: Path) -> str:
    """Valida minimamente o formato baixado (JSON/GeoJSON ou ZIP)."""
    if source["tipo"] in ("json", "geojson"):
        data = json.loads(file_path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "features" in data:
            return f"{len(data['features'])} features GeoJSON"
        if isinstance(data, list):
            return f"{len(data)} registros JSON"
        return "JSON válido"
    if source["tipo"] == "zip_csv":
        if not zipfile.is_zipfile(file_path):
            raise ValueError(f"Arquivo {file_path.name} não é um ZIP válido.")
        return "ZIP válido"
    return "OK"


def write_catalog(records: list[dict[str, Any]], timestamp_iso: str) -> None:
    """Gera README_fontes.md com metadados auditáveis de coleta."""
    lines = [
        "# 📚 Catálogo Oficial das Fontes Coletadas (`02_dados_brutos/`)",
        "",
        f"> **Data/Hora da Extração (UTC):** `{timestamp_iso}`  ",
        "> **Script Responsável:** `docs/CienciaDados/02_dados_brutos/coletar_dados_publicos.py`  ",
        "> **Aluno Responsável:** Marcio da Silva Eduardo (`2013101545`)  ",
        "",
        "Todas as bases abaixo são **100% reais, públicas e oficiais**, coletadas diretamente das APIs e portais governamentais sem qualquer geração sintética.",
        "",
        "## 1. Registro Auditável de Downloads",
        "",
        "| Fonte | Órgão | Arquivo Bruto | Tamanho (MB) | Validação / Extraídos | SHA-256 (16 hex) | Licença |",
        "|---|---|---|---:|---|---|---|",
    ]
    for rec in records:
        size_mb = rec["bytes"] / (1024 * 1024)
        extra = ", ".join(rec["extracted"]) if rec["extracted"] else rec["validation"]
        lines.append(
            f"| **{rec['nome']}** | {rec['orgao']} | `{rec['filename']}` | {size_mb:.2f} | {extra} | `{rec['sha256'][:16]}` | {rec['licenca']} |"
        )

    lines.extend(["", "## 2. URLs Exatas de Origem", ""])
    for rec in records:
        lines.append(f"- **{rec['id']}**: `{rec['url']}`")

    (BASE_DIR / "README_fontes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    timestamp_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    records: list[dict[str, Any]] = []

    for src in SOURCES:
        dest = RAW_DIR / src["filename"]
        print(f"[Coleta] Baixando {src['id']} -> {dest.name} ...")
        size_bytes = download_file(src["url"], dest)
        validation = validate_payload(src, dest)
        extracted: list[str] = []
        if src["tipo"] == "zip_csv":
            extracted = extract_zip(dest, RAW_DIR, src["id"])
        file_hash = sha256_file(dest)
        records.append(
            {
                **src,
                "bytes": size_bytes,
                "sha256": file_hash,
                "validation": validation,
                "extracted": extracted,
            }
        )
        print(f"  OK: {size_bytes / 1024:.1f} KB | {validation} | extraidos={extracted}")

    write_catalog(records, timestamp_iso)
    print(f"\nColeta concluída com sucesso! Catálogo salvo em {BASE_DIR / 'README_fontes.md'}")


if __name__ == "__main__":
    main()
