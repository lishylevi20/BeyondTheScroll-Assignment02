<#
.SYNOPSIS
  Step 1 of the lecturer's mesh test (L04 ch.11.7): list Claude Code sessions registered in
  ~/.claude/sessions/*.json and cross-check each against the live process table.
  Never reads the *.key files (credentials).
.PARAMETER ProjectOnly
  Show only sessions whose cwd is this project.
#>
param([switch]$ProjectOnly)

$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$dir  = Join-Path $env:USERPROFILE '.claude\sessions'
$rows = foreach ($f in Get-ChildItem $dir -Filter '*.json' -ErrorAction SilentlyContinue) {
    try { $s = Get-Content $f.FullName -Raw | ConvertFrom-Json } catch { continue }
    if ($ProjectOnly -and $s.cwd -ne $root) { continue }
    $p = Get-CimInstance Win32_Process -Filter "ProcessId=$($s.pid)" -ErrorAction SilentlyContinue
    [pscustomobject]@{
        Name    = $s.name
        NameSrc = $s.nameSource
        Pid     = $s.pid
        Process = if ($p -and $p.Name -eq 'claude.exe') { 'ALIVE' } else { 'STALE' }
        Status  = $s.status
        Kind    = $s.kind
        Version = $s.version
        Cwd     = $s.cwd
        Updated = [DateTimeOffset]::FromUnixTimeMilliseconds([int64]$s.updatedAt).LocalDateTime.ToString('HH:mm:ss')
    }
}
$rows | Sort-Object Name | Format-Table -AutoSize | Out-String -Width 200
$alive = @($rows | Where-Object Process -eq 'ALIVE')
$dups  = $alive | Group-Object Name | Where-Object Count -gt 1
"ALIVE sessions: $($alive.Count)" + ($dups ? "  DUPLICATE NAMES: $($dups.Name -join ', ')" : '')
