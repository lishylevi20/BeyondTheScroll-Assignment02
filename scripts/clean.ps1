<#
.SYNOPSIS  Remove regenerable build output of the report documents (never other sessions' folders).
#>
[CmdletBinding(SupportsShouldProcess)]
param([string[]]$Job = @('main', 'template-demo', 'bidi-validation'))
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
if (Test-Path (Join-Path $root 'build/.lock')) { Write-Host 'a build is running (build/.lock); nothing removed'; exit 3 }
foreach ($name in $Job) {
    if ($name -notmatch '^[\w-]+$' -or $name -like 'L05-*') { Write-Host "refused: $name"; exit 4 }
    $dir = Join-Path $root "build/$name"
    if ((Test-Path $dir) -and $PSCmdlet.ShouldProcess($dir, 'Remove build folder')) {
        Remove-Item $dir -Recurse -Force
        Write-Host "removed build/$name"
    }
}
