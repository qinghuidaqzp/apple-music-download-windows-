param(
    [string]$FfmpegExe = $env:GAMDL_FFMPEG_EXE,
    [string]$OutputDir = "assets/windows"
)

$ErrorActionPreference = "Stop"

function Resolve-FfmpegExe {
    param([string]$ExplicitPath)

    if ($ExplicitPath) {
        $candidate = Resolve-Path -LiteralPath $ExplicitPath -ErrorAction SilentlyContinue
        if ($candidate) {
            return $candidate.Path
        }
        throw "GAMDL_FFMPEG_EXE does not point to a valid file: $ExplicitPath"
    }

    $command = Get-Command ffmpeg.exe -ErrorAction SilentlyContinue
    if ($command -and (Test-Path -LiteralPath $command.Path)) {
        return $command.Path
    }

    $commonCandidates = @(
        "C:\ProgramData\chocolatey\bin\ffmpeg.exe",
        "C:\ProgramData\chocolatey\lib\ffmpeg\tools\ffmpeg\bin\ffmpeg.exe",
        "C:\ffmpeg\bin\ffmpeg.exe"
    )

    foreach ($candidate in $commonCandidates) {
        if (Test-Path -LiteralPath $candidate) {
            return $candidate
        }
    }

    return $null
}

$resolvedOutputDir = Join-Path (Get-Location) $OutputDir
$existingPreparedFfmpeg = Join-Path $resolvedOutputDir "ffmpeg.exe"
$resolvedFfmpeg = Resolve-FfmpegExe -ExplicitPath $FfmpegExe

if (-not $resolvedFfmpeg -and (Test-Path -LiteralPath $existingPreparedFfmpeg)) {
    Write-Host "Using existing Windows ffmpeg bundle in: $resolvedOutputDir"
    Get-ChildItem -LiteralPath $resolvedOutputDir -File | Sort-Object Name | Select-Object Name, Length
    exit 0
}

if (-not $resolvedFfmpeg) {
    throw "Unable to locate ffmpeg.exe. Install ffmpeg or set GAMDL_FFMPEG_EXE."
}

$sourceDir = Split-Path -Parent $resolvedFfmpeg

New-Item -ItemType Directory -Force -Path $resolvedOutputDir | Out-Null

Get-ChildItem -LiteralPath $resolvedOutputDir -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @(".exe", ".dll") } |
    Remove-Item -Force

$filesToCopy = @(
    Get-Item -LiteralPath $resolvedFfmpeg
)

$filesToCopy += Get-ChildItem -LiteralPath $sourceDir -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -eq ".dll" }

foreach ($file in $filesToCopy | Sort-Object Name -Unique) {
    Copy-Item -LiteralPath $file.FullName -Destination (Join-Path $resolvedOutputDir $file.Name) -Force
}

Write-Host "Prepared Windows ffmpeg bundle from: $resolvedFfmpeg"
Get-ChildItem -LiteralPath $resolvedOutputDir -File | Sort-Object Name | Select-Object Name, Length
