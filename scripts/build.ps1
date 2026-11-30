<#
.SYNOPSIS  Reproducible LuaLaTeX + Biber build (no latexmk/Perl).
.EXAMPLE   pwsh -File scripts/build.ps1                                   # main.tex, Release mode
           pwsh -File scripts/build.ps1 -Document tests/template-demo.tex
           pwsh -File scripts/build.ps1 -Mode Manifest                    # explicit: record packages used
           pwsh -File scripts/build.ps1 -Mode Provision                   # explicit: install listed packages
           pwsh -File scripts/build.ps1 -Final -ExpectPages 25            # submission gates
Exit codes: 0 ok · 1 compile/biber error · 2 gate failure · 3 locked · 4 preflight/provision failure
#>
[CmdletBinding()]
param(
    [string]$Document = 'main.tex',
    [ValidateSet('Release', 'Manifest', 'Provision')][string]$Mode = 'Release',
    [switch]$Final,
    [int]$ExpectPages = 0,
    [int]$PassTimeoutSec = 600,
    [string]$LockFile = 'build/.lock'
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
# BSC_PYTHON lets a clean clone (scripts/repro.ps1) use the already prepared virtual environment
$python = if ($env:BSC_PYTHON) { $env:BSC_PYTHON } else { Join-Path $root '.venv/Scripts/python.exe' }
if (-not (Test-Path $python)) { Write-Host 'FAIL: .venv missing (see docs/BUILD_INSTRUCTIONS.md)'; exit 4 }

function Stop-Build([int]$Code, [string]$Message) { Write-Host "BUILD FAILED ($Code): $Message"; exit $Code }

# ---- lock: PID + process start time, so a reused PID is recognised as stale (MA-05, PR-8)
New-Item -ItemType Directory -Force (Split-Path -Parent $LockFile) | Out-Null
$me = Get-Process -Id $PID
$lockBody = @{ pid = $PID; start = $me.StartTime.ToUniversalTime().ToString('o'); document = $Document } | ConvertTo-Json -Compress
function New-LockFile {
    try {
        $fs = [IO.File]::Open((Join-Path $root $LockFile), [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
        $bytes = [Text.Encoding]::UTF8.GetBytes($lockBody); $fs.Write($bytes, 0, $bytes.Length); $fs.Dispose(); return $true
    } catch [IO.IOException] { return $false }
}
if (-not (New-LockFile)) {
    $holderAlive = $true
    try {
        $held = Get-Content $LockFile -Raw | ConvertFrom-Json
        $proc = Get-Process -Id $held.pid -ErrorAction SilentlyContinue
        $holderAlive = $proc -and ([math]::Abs(($proc.StartTime.ToUniversalTime() - ([datetime]$held.start).ToUniversalTime()).TotalSeconds) -lt 2)
    } catch { Write-Host "lock unreadable, treated as held: $LockFile" }
    if ($holderAlive) { Stop-Build 3 "another build holds $LockFile" }
    Write-Host 'removing stale lock'
    Remove-Item $LockFile -Force
    if (-not (New-LockFile)) { Stop-Build 3 'lock taken by another build' }
}

function Invoke-Step([string]$Exe, [string[]]$Arguments, [string]$Capture) {
    # stdin is closed and a timeout applies, so no prompt can hang the build
    $psi = [Diagnostics.ProcessStartInfo]::new($Exe)
    foreach ($arg in $Arguments) { $psi.ArgumentList.Add($arg) }
    $psi.WorkingDirectory = $root
    $psi.UseShellExecute = $false
    $psi.RedirectStandardInput = $true
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $p = [Diagnostics.Process]::Start($psi)
    $p.StandardInput.Close()
    $out = $p.StandardOutput.ReadToEndAsync()
    $err = $p.StandardError.ReadToEndAsync()
    if (-not $p.WaitForExit($PassTimeoutSec * 1000)) { $p.Kill($true); Stop-Build 1 "timeout: $Exe" }
    ($out.Result + $err.Result) | Set-Content -Path $Capture -Encoding utf8
    return $p.ExitCode
}

$oldEpoch = $env:SOURCE_DATE_EPOCH; $oldForce = $env:FORCE_SOURCE_DATE
try {
    if ($Mode -eq 'Provision') {
        & $python -I scripts/tex_env.py provision
        if ($LASTEXITCODE) { Stop-Build 4 'provisioning failed' }
        exit 0
    }
    if (-not (Test-Path $Document)) { Stop-Build 4 "document not found: $Document" }
    if ($Mode -eq 'Release') {
        & $python -I scripts/tex_env.py preflight
        if ($LASTEXITCODE) { Stop-Build 4 'TeX environment does not match config/tex-packages.txt' }
    }
    $env:SOURCE_DATE_EPOCH = (Get-Content config/source_date_epoch.txt -Raw).Trim()
    $env:FORCE_SOURCE_DATE = '1'

    if (Test-Path scripts/charts/make_all.py) {
        & $python scripts/charts/make_all.py --check
        if ($LASTEXITCODE) { Stop-Build 2 'figure manifest mismatch (run scripts/charts/make_all.py)' }
    }

    $job = [IO.Path]::GetFileNameWithoutExtension($Document)
    $out = "build/$job"
    New-Item -ItemType Directory -Force $out | Out-Null
    $started = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss')
    $latexArgs = @('--disable-installer', '--disable-write18', '-recorder', '-interaction=nonstopmode',
        '-halt-on-error', "-output-directory=$out", $Document.Replace('\', '/'))

    function Invoke-Latex([int]$Pass) {
        $t = [Diagnostics.Stopwatch]::StartNew()
        $code = Invoke-Step 'lualatex' $latexArgs "$out/pass$Pass.txt"
        Write-Host ("lualatex pass {0}: exit {1} ({2:n0}s)" -f $Pass, $code, $t.Elapsed.TotalSeconds)
        if ($code) {
            Get-Content "$out/pass$Pass.txt" | Where-Object { $_ -match '^!|^l\.\d+' } | Select-Object -First 12 | Write-Host
            Stop-Build 1 "lualatex failed; see $out/$job.log"
        }
    }
    Invoke-Latex 1
    if (Test-Path "$out/$job.bcf") {
        # ENV-001 R1 (D-041): biber calls plain kpsewhich for data sources it cannot find and for biber.conf
        & $python -I scripts/tex_env.py bibsources --bcf "$out/$job.bcf"
        if ($LASTEXITCODE) { Stop-Build 4 'a bibliography resource is not a project file' }
        $code = Invoke-Step 'biber' @('--configfile=config/biber.conf', "--input-directory=$out", "--output-directory=$out", $job) "$out/biber.txt"
        Write-Host "biber: exit $code"
        if ($code) { Stop-Build 1 "biber failed; see $out/$job.blg" }
    }
    Invoke-Latex 2
    Invoke-Latex 3
    $pass = 3
    while ($pass -lt 5 -and (Select-String -Path "$out/$job.log" -Pattern 'Label\(s\) may have changed|Rerun to get|Please \(re\)run LaTeX' -Quiet)) {
        $pass++; Invoke-Latex $pass
    }

    if ($Mode -eq 'Manifest') {
        & $python -I scripts/tex_env.py update-manifest --fls "$out/$job.fls"
        if ($LASTEXITCODE) { Stop-Build 2 'manifest not updated' }
    }
    & $python -I scripts/tex_env.py verify --fls "$out/$job.fls" --log "$out/$job.log" --since $started
    $envFail = $LASTEXITCODE
    $gate = @('scripts/build_gates.py', '--log', "$out/$job.log", '--pdf', "$out/$job.pdf", '--blg', "$out/$job.blg")
    if ($ExpectPages) { $gate += @('--expect-pages', $ExpectPages) }
    if ($Final) { $gate += '--final' }
    & $python -I @gate
    if ($LASTEXITCODE -or $envFail) { Stop-Build 2 'gates failed' }
    Write-Host "BUILD OK: $out/$job.pdf"
    exit 0
}
finally {
    $env:SOURCE_DATE_EPOCH = $oldEpoch; $env:FORCE_SOURCE_DATE = $oldForce
    Remove-Item $LockFile -Force -ErrorAction SilentlyContinue
}
