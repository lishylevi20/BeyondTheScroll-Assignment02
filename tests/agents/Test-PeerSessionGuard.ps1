<#
.SYNOPSIS
  Detector-owned regression test for AGENT-001/AGENT-002/T-208 (scripts/agents/Invoke-PeerSession.ps1).
  Independent of the Fixer's -SelfTest: it plants its own markers, runs the wrapper in a
  child pwsh (dot-sourced, -DryRun), and checks the residual environment from outside.

.PARAMETER ScriptPath  Wrapper under test (default: the real one).
.PARAMETER NegativeControl  Also build a MUTANT copy of the wrapper (pre-T-208 narrow pattern)
                            in the scratch dir and require this test to FAIL on it.
  Exit 0 = all checks pass (and, with -NegativeControl, the mutant was caught).
  Read-only with respect to product files: the mutant is written only to $env:TEMP.
#>
param(
    [string]$ScriptPath = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'scripts\agents\Invoke-PeerSession.ps1'),
    [switch]$NegativeControl
)
$ErrorActionPreference = 'Stop'

function Invoke-GuardChecks([string]$wrapper) {
    $planted = 'CLAUDE_CODE_AGENT','CLAUDE_CODE_CHILD_SESSION','CLAUDE_AGENT_PROBE','CLAUDE_SESSION_PROBE','CLAUDE_DETECTOR_T208','AI_AGENT','TRACEPARENT','CLAUDECODE'
    $child = @"
`$ErrorActionPreference = 'Stop'
foreach (`$n in '$($planted -join "','")') { Set-Item "Env:`$n" '1' }
`$env:CLAUDE_CONFIG_DIR = 'detector-cfg'
. '$wrapper' -Name L05-detector -Agent qa-detector -Model opus -DryRun *> `$null
`$res = @('$($planted -join "','")' | Where-Object { Test-Path "Env:`$_" })
'RESIDUAL=' + (`$res -join ',')
'CFG=' + `$env:CLAUDE_CONFIG_DIR
`$env:CLAUDE_DETECTOR_LATE = '1'
try { Assert-NoInheritedMarkers; 'THROW=no' } catch { 'THROW=yes' }
"@
    $out = pwsh -NoProfile -Command $child 2>&1 | Out-String
    $fails = @()
    if ($out -notmatch '(?m)^RESIDUAL=\s*$') { $fails += "planted markers survived: $(([regex]::Match($out,'RESIDUAL=(.*)')).Groups[1].Value.Trim())" }
    if ($out -notmatch '(?m)^CFG=detector-cfg\s*$') { $fails += 'allowlisted CLAUDE_CONFIG_DIR was not preserved' }
    if ($out -notmatch '(?m)^THROW=yes\s*$') { $fails += 'Assert-NoInheritedMarkers did not throw on a late-planted CLAUDE_DETECTOR_LATE' }
    [pscustomobject]@{ Fails = $fails; Raw = $out }
}

$r = Invoke-GuardChecks (Resolve-Path $ScriptPath).Path
if ($r.Fails) { $r.Fails | ForEach-Object { "FAIL: $_" } } else { 'PASS: real wrapper clears all 8 planted markers, preserves CLAUDE_CONFIG_DIR, assertion throws on a surviving marker' }
$exit = [int]([bool]$r.Fails)

if ($NegativeControl) {
    $dir = Join-Path $env:TEMP "l05-detector-mutant-$PID\scripts\agents"
    New-Item -ItemType Directory -Force $dir | Out-Null
    $mutant = Join-Path $dir 'Invoke-PeerSession.ps1'
    $src = Get-Content $ScriptPath -Raw
    $narrow = "`$markerPattern = '^(CLAUDECODE|CLAUDE_CODE_.+|CLAUDE_PID|CLAUDE_EFFORT|AI_AGENT|TRACEPARENT)$'"
    $mut = [regex]::Replace($src, "(?m)^\`$markerPattern = .*$", [System.Text.RegularExpressions.MatchEvaluator]{ param($m) $narrow })
    if ($mut -eq $src) { 'FAIL: negative control could not mutate $markerPattern'; exit 1 }
    Set-Content -Path $mutant -Value $mut -Encoding utf8
    $m = Invoke-GuardChecks $mutant
    if ($m.Fails) { "PASS: negative control - mutant (pre-T-208 pattern) detected: $($m.Fails -join '; ')" }
    else { 'FAIL: negative control - mutant with the narrow pattern was NOT detected'; $exit = 1 }
    Remove-Item -Recurse -Force (Join-Path $env:TEMP "l05-detector-mutant-$PID")
}
exit $exit
