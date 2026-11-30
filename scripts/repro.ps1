<#
.SYNOPSIS  Two clean builds of one committed revision in two different folders, compared (WF-06, REP-P1).
.EXAMPLE   pwsh -File scripts/repro.ps1                                  # main.tex at HEAD
           pwsh -File scripts/repro.ps1 -Document main.tex,supplementary/bidi-validation.tex -Revision HEAD
Only tracked files reach the clones, so ignored material (lecturer PDFs, secrets, old build output)
cannot be needed. The record is written to evidence/build/repro.md. Exit 0 = identical, 1 = build
failed, 2 = different output, 3 = locked.
#>
[CmdletBinding()]
param(
    [string[]]$Document = @('main.tex'),
    [string]$Revision = 'HEAD',
    [string]$Record = 'evidence/build/repro.md'
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$lock = 'build/.lock'
if (Test-Path $lock) { Write-Host "another build holds $lock"; exit 3 }
New-Item -ItemType Directory -Force build | Out-Null
$me = Get-Process -Id $PID
@{ pid = $PID; start = $me.StartTime.ToUniversalTime().ToString('o'); document = 'repro' } | ConvertTo-Json -Compress |
    Set-Content $lock

$oldPython = $env:BSC_PYTHON
try {
    $env:BSC_PYTHON = Join-Path $root '.venv/Scripts/python.exe'
    $commit = (git rev-parse $Revision).Trim()
    $dirty = @(git status --porcelain).Count
    $base = Join-Path ([IO.Path]::GetTempPath()) ("bsc-repro-" + $commit.Substring(0, 8))
    if (Test-Path $base) { Remove-Item $base -Recurse -Force }
    $folders = @((Join-Path $base 'first'), (Join-Path $base 'second-copy/nested'))
    $lines = @('# Reproducibility record', '', "Revision: ``$commit``. Uncommitted paths in the working tree at the time (not part of the clones): $dirty.",
        "Two clones in different folders, each built by its own ``scripts/build.ps1``; figures were regenerated from data in each clone.", '')
    $results = @{}
    foreach ($folder in $folders) {
        git clone --quiet --no-hardlinks $root $folder
        git -C $folder -c advice.detachedHead=false checkout --quiet $commit
        Push-Location $folder
        try {
            $env:SOURCE_DATE_EPOCH = (Get-Content config/source_date_epoch.txt -Raw).Trim()
            $env:FORCE_SOURCE_DATE = '1'
            & $env:BSC_PYTHON scripts/charts/make_all.py | Out-Null
            if ($LASTEXITCODE) { Write-Host 'figure generation failed in the clone'; exit 1 }
            foreach ($doc in $Document) {
                $job = [IO.Path]::GetFileNameWithoutExtension($doc)
                & pwsh -NoProfile -File scripts/build.ps1 -Document $doc | Out-Host
                if ($LASTEXITCODE) { Write-Host "build of $doc failed in $folder"; exit 1 }
                $info = & $env:BSC_PYTHON -I -c @'
import hashlib, json, sys, pymupdf
doc = pymupdf.open(sys.argv[1])
text = "\f".join(p.get_text() for p in doc)
pixels = hashlib.sha256()
for page in doc:
    pixels.update(page.get_pixmap(dpi=72).samples)
print(json.dumps({"sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(), "pages": len(doc),
                  "text": hashlib.sha256(text.encode()).hexdigest(), "pixels": pixels.hexdigest()}))
'@ "build/$job/$job.pdf" | ConvertFrom-Json
                $info | Add-Member bbl ((Test-Path "build/$job/$job.bbl") ? (Get-FileHash "build/$job/$job.bbl").Hash.ToLower() : '-')
                $results["$doc|$folder"] = $info
            }
            $figures = Get-ChildItem figures -File | Where-Object { $_.Extension -in '.pdf', '.tex', '.json' } | Sort-Object Name |
                ForEach-Object { "$($_.Name)=$((Get-FileHash $_.FullName).Hash)" }
            $results["figures|$folder"] = $figures -join ';'
            $results["changed|$folder"] = @(git status --porcelain figures).Count
        }
        finally { Pop-Location }
    }
    $same = $true
    $lines += '| Document | Field | Clone 1 | Clone 2 | Equal |', '|---|---|---|---|---|'
    foreach ($doc in $Document) {
        $a = $results["$doc|$($folders[0])"]; $b = $results["$doc|$($folders[1])"]
        foreach ($field in 'sha256', 'pages', 'text', 'pixels', 'bbl') {
            $equal = $a.$field -eq $b.$field
            if (-not $equal) { $same = $false }
            $lines += "| $doc | $field | $($a.$field) | $($b.$field) | $($equal ? 'yes' : '**NO**') |"
        }
    }
    $figEqual = $results["figures|$($folders[0])"] -eq $results["figures|$($folders[1])"]
    if (-not $figEqual) { $same = $false }
    $lines += '', "Figure files equal between clones: $($figEqual ? 'yes' : '**NO**'). Tracked figure files changed by regeneration: $($results["changed|$($folders[0])"]) and $($results["changed|$($folders[1])"]).",
        '', "Result: $($same ? 'IDENTICAL' : 'DIFFERENT')."
    New-Item -ItemType Directory -Force (Split-Path -Parent $Record) | Out-Null
    [IO.File]::WriteAllText((Join-Path $root $Record), (($lines -join "`n") + "`n"))
    $lines | Select-Object -Last 8 | Write-Host
    Remove-Item $base -Recurse -Force
    exit ($same ? 0 : 2)
}
finally {
    $env:BSC_PYTHON = $oldPython
    Remove-Item $lock -Force -ErrorAction SilentlyContinue
}
