<#
.SYNOPSIS
    Exporta uma cópia limpa do projeto SGFrotas IoT para publicação no GitHub da disciplina.

.DESCRIPTION
    Copia apenas os diretórios e arquivos necessários para o repositório exclusivo de IoT,
    removendo pastas acadêmicas paralelas (Ciência de Dados, Faculdade, Entrega), segredos (.env),
    artefatos de build/dependências (node_modules, dist, __pycache__, .pio) e arquivos de agentes IA.

.PARAMETER Destino
    Caminho da pasta de destino onde o repositório limpo será montado.
    Padrão: ..\SGFrotas-IoT-Entrega

.PARAMETER Force
    Quando informado, limpa o conteúdo anterior da pasta de destino (exceto se for o próprio workspace).

.EXAMPLE
    .\scripts\exportar_repo_iot.ps1
    .\scripts\exportar_repo_iot.ps1 -Destino "C:\Temp\SGFrotas-IoT-Entrega" -Force
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $false)]
    [string]$Destino = "..\SGFrotas-IoT-Entrega",

    [Parameter(Mandatory = $false)]
    [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$WorkspaceRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
if ([System.IO.Path]::IsPathRooted($Destino)) {
    $TargetRoot = [System.IO.Path]::GetFullPath($Destino)
} else {
    $TargetRoot = [System.IO.Path]::GetFullPath((Join-Path $WorkspaceRoot $Destino))
}

if ($TargetRoot.TrimEnd('\') -eq $WorkspaceRoot.TrimEnd('\')) {
    throw "O caminho de destino não pode ser igual à raiz do workspace atual ($WorkspaceRoot)."
}

if (Test-Path -LiteralPath $TargetRoot) {
    $existingItems = @(Get-ChildItem -LiteralPath $TargetRoot -Force -ErrorAction SilentlyContinue)
    if ($existingItems.Count -gt 0) {
        if (-not $Force) {
            throw "A pasta de destino '$TargetRoot' já existe e não está vazia. Use -Force para recriar a exportação limpa ou informe outro -Destino."
        }
        Write-Host "[Export] Limpando destino existente: $TargetRoot" -ForegroundColor Yellow
        Remove-Item -LiteralPath $TargetRoot -Recurse -Force
    }
}

New-Item -ItemType Directory -Path $TargetRoot -Force | Out-Null

$ExcludedDirNames = @(
    "node_modules",
    "dist",
    "dist-ssr",
    "build",
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "venv",
    ".pio",
    ".ag-kit-backups",
    ".temp_ag_kit",
    ".agents",
    ".gemini",
    ".vscode",
    "walkthrough"
)

$ExcludedFilePatterns = @(
    "*.pyc",
    "*.pyo",
    "*.pyd",
    "*.log",
    "*.tmp",
    ".env",
    ".env.local",
    "config.h"
)

function Test-IsExcludedFile {
    param([string]$FileName)

    foreach ($pattern in $ExcludedFilePatterns) {
        if ($FileName -like $pattern) {
            return $true
        }
    }
    return $false
}

function Copy-CleanDirectory {
    param(
        [string]$RelativePath
    )

    $sourceDir = Join-Path $WorkspaceRoot $RelativePath
    if (-not (Test-Path -LiteralPath $sourceDir -PathType Container)) {
        Write-Warning "Diretório não encontrado (ignorado): $RelativePath"
        return 0
    }

    $destDir = Join-Path $TargetRoot $RelativePath
    New-Item -ItemType Directory -Path $destDir -Force | Out-Null

    $copiedCount = 0
    $stack = New-Object System.Collections.Generic.Stack[string]
    $stack.Push($sourceDir)

    while ($stack.Count -gt 0) {
        $currentSrc = $stack.Pop()
        $relFromSrc = $currentSrc.Substring($sourceDir.Length).TrimStart('\', '/')
        $currentDst = if ([string]::IsNullOrEmpty($relFromSrc)) { $destDir } else { Join-Path $destDir $relFromSrc }

        if (-not (Test-Path -LiteralPath $currentDst)) {
            New-Item -ItemType Directory -Path $currentDst -Force | Out-Null
        }

        foreach ($dir in Get-ChildItem -LiteralPath $currentSrc -Directory -Force) {
            if ($ExcludedDirNames -contains $dir.Name) {
                continue
            }
            $stack.Push($dir.FullName)
        }

        foreach ($file in Get-ChildItem -LiteralPath $currentSrc -File -Force) {
            if (Test-IsExcludedFile -FileName $file.Name) {
                continue
            }
            Copy-Item -LiteralPath $file.FullName -Destination (Join-Path $currentDst $file.Name) -Force
            $copiedCount++
        }
    }

    return $copiedCount
}

$totalFiles = 0

$DirectoriesToCopy = @(
    "backend",
    "db",
    "firmware",
    "src",
    "public",
    "scripts",
    "docs\iot"
)

foreach ($dirRel in $DirectoriesToCopy) {
    $count = Copy-CleanDirectory -RelativePath $dirRel
    $totalFiles += $count
    Write-Host ("[OK] {0,-15} -> {1} arquivo(s)" -f $dirRel, $count) -ForegroundColor Green
}

$RootExactFiles = @(
    "package.json",
    "package-lock.json",
    "vite.config.js",
    "tailwind.config.js",
    "postcss.config.js",
    "index.html",
    "docker-compose.yml",
    ".env.example",
    ".gitignore",
    "README_IOT.md"
)

foreach ($fileName in $RootExactFiles) {
    $srcFile = Join-Path $WorkspaceRoot $fileName
    if (Test-Path -LiteralPath $srcFile -PathType Leaf) {
        Copy-Item -LiteralPath $srcFile -Destination (Join-Path $TargetRoot $fileName) -Force
        $totalFiles++
        Write-Host ("[OK] {0}" -f $fileName) -ForegroundColor Green
    }
}

$dockerfiles = Get-ChildItem -LiteralPath $WorkspaceRoot -Filter "Dockerfile*" -File -Force
foreach ($df in $dockerfiles) {
    Copy-Item -LiteralPath $df.FullName -Destination (Join-Path $TargetRoot $df.Name) -Force
    $totalFiles++
    Write-Host ("[OK] {0}" -f $df.Name) -ForegroundColor Green
}

# Ajusta o .gitignore exportado para garantir que README_IOT.md, README.md e docs/iot/*.md sejam versionados no GitHub
$exportedGitIgnore = Join-Path $TargetRoot ".gitignore"
if (Test-Path -LiteralPath $exportedGitIgnore -PathType Leaf) {
    $rawIgnore = Get-Content -LiteralPath $exportedGitIgnore -Raw -Encoding UTF8
    $iotExceptions = @"

# --- Documentação IoT versionável neste repositório ---
!README.md
!README_IOT.md
!docs/iot/
!docs/iot/*.md
!docs/iot/**/*.md
!firmware/README.md
"@
    if ($rawIgnore -notmatch "!docs/iot/\*\.md") {
        Add-Content -LiteralPath $exportedGitIgnore -Value $iotExceptions -Encoding UTF8
        Write-Host "[OK] .gitignore ajustado no destino para versionar docs/iot/*.md e README_IOT.md" -ForegroundColor Cyan
    }
}

# Garante que pastas proibidas não existam no destino
$ForbiddenCheck = @(
    "docs\CienciaDados",
    "docs\Faculdade",
    "docs\ComputacaoAvancada",
    "docs\Computação Avançada",
    "docs\SGFrotas_Sistema",
    "docs\Analise de requisitos",
    "Entrega",
    ".env",
    "node_modules",
    "dist",
    ".git",
    ".ag-kit-backups",
    ".temp_ag_kit"
)

foreach ($forbidden in $ForbiddenCheck) {
    $checkPath = Join-Path $TargetRoot $forbidden
    if (Test-Path -LiteralPath $checkPath) {
        throw "Falha na validação de higiene: item proibido encontrado no destino -> $checkPath"
    }
}

Write-Host ""
Write-Host "Exportação limpa concluída com sucesso!" -ForegroundColor Cyan
Write-Host "Destino : $TargetRoot"
Write-Host "Arquivos: $totalFiles"
Write-Host "Próximo passo: siga docs/iot/guia-repositorio-git.md para inicializar o Git com commits incrementais." -ForegroundColor Gray
