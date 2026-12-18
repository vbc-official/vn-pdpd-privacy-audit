<#
.SYNOPSIS
    Vietnam PDPD Privacy Audit PowerShell Runner (Luat 91/2025/QH15 & Nghi dinh 356/2025/ND-CP).
.DESCRIPTION
    Runs PDPD compliance audits (including Article 41 SME exemption & dual SLA checks),
    consent/cookie/OUTDATED_LAW scans, or DPIA checklist generation
    with zero external dependencies on Windows PowerShell / PowerShell 7+.
.PARAMETER Mode
    Execution mode: Audit (default), Dpia, or Consent.
.PARAMETER Target
    Path to the JSON config, HTML policy, or directory to scan.
.PARAMETER Format
    Output format: json or md.
.PARAMETER OutputPath
    Optional path to save output (written with UTF-8 BOM for Vietnamese compatibility).
.EXAMPLE
    .\scripts\Invoke-PdpdAudit.ps1 -Mode Audit -Target .\templates\sample-app-config.json -Format md
#>
[CmdletBinding()]
param(
    [ValidateSet("Audit", "Dpia", "Consent")]
    [string]$Mode = "Audit",

    [string]$Target = "",

    [ValidateSet("json", "md")]
    [string]$Format = "json",

    [string]$OutputPath = ""
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RootDir = Split-Path -Parent $ScriptDir

if ([string]::IsNullOrWhiteSpace($Target)) {
    if ($Mode -eq "Consent") {
        $Target = Join-Path $RootDir "templates\privacy-policy-nd30.html"
    } else {
        $Target = Join-Path $RootDir "templates\sample-app-config.json"
    }
}

function Write-Utf8BomFile {
    param(
        [string]$Path,
        [string]$Content
    )
    $utf8Bom = New-Object System.Text.UTF8Encoding($true)
    [System.IO.File]::WriteAllText($Path, $Content, $utf8Bom)
}

$rawOutput = ""

switch ($Mode) {
    "Audit" {
        $pyExe = if (Get-Command python -ErrorAction SilentlyContinue) { "python" } else { "python3" }
        $pyScript = Join-Path $ScriptDir "pdpd_audit.py"
        $rawOutput = (& $pyExe $pyScript $Target --format $Format) -join "`n"
    }
    "Dpia" {
        $tsScript = Join-Path $ScriptDir "dpia_generator.ts"
        $rawOutput = (& node $tsScript --input $Target --format $Format) -join "`n"
    }
    "Consent" {
        $jsScript = Join-Path $ScriptDir "consent_scanner.js"
        if ($Format -eq "json") {
            $rawOutput = (& node $jsScript $Target --json) -join "`n"
        } else {
            $rawOutput = (& node $jsScript $Target) -join "`n"
        }
    }
}

if (-not [string]::IsNullOrWhiteSpace($OutputPath)) {
    Write-Utf8BomFile -Path $OutputPath -Content $rawOutput
    Write-Output "Report written (UTF-8 BOM) to: $OutputPath"
} else {
    Write-Output $rawOutput
}
