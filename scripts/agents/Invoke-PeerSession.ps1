<#
.SYNOPSIS
  Starts one independent L05 peer Claude Code session inside its own terminal tab.

.DESCRIPTION
  Fix for AGENT-001, hardened by AGENT-002.
  A shell spawned by a Claude Code session carries harness-injected variables (Claude Code
  2.1.332, function `vut`, plus `CLAUDE_CODE_AGENT` when the parent runs with --agent).
  A `claude` started with them treats itself as a child session: "Transcript saving is off -
  inherited CLAUDE_CODE_CHILD_SESSION marker", and it is not registered for discovery.

  AGENT-002 showed that a fixed denylist misses markers (CLAUDE_CODE_AGENT survived while
  the guard printed OK). The wrapper therefore clears by PATTERN (widened by T-208, D-027):
      ^(CLAUDE.* | AI_AGENT | TRACEPARENT)$
  except legitimate user configuration: (a) variables set persistently at User/Machine scope,
  and (b) the documented allowlist in $configAllowlist (CLAUDE_CONFIG_DIR,
  CLAUDE_CODE_GIT_BASH_PATH, CLAUDE_CODE_USE_BEDROCK, CLAUDE_CODE_USE_VERTEX).
  Process-local only; permissions are unchanged. It fails closed if any inherited marker remains.

.PARAMETER DryRun    Clear and assert, but do not start claude.
.PARAMETER SelfTest  Negative controls: a planted unknown marker is detected and makes the guard
                     throw; T-208 probes CLAUDE_AGENT_PROBE/CLAUDE_SESSION_PROBE are detected;
                     allowlisted CLAUDE_CONFIG_DIR is preserved. Exit 1 on any failure.
                     Independent detector test: tests/agents/Test-PeerSessionGuard.ps1.
#>
param(
    [Parameter(Mandatory)][ValidatePattern('^L05-[a-z]+$')][string]$Name,
    [Parameter(Mandatory)][string]$Agent,
    [Parameter(Mandatory)][ValidateSet('opus','sonnet','haiku','fable')][string]$Model,
    [switch]$DryRun,
    [switch]$SelfTest
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $root

# T-208 (AGENT-002 residual V5): any CLAUDE* name is treated as a potential harness marker.
$markerPattern = '^(CLAUDE.*|AI_AGENT|TRACEPARENT)$'

# Legitimate user configuration is preserved, never cleared:
#  (a) any variable set persistently at User or Machine scope (deliberate configuration);
#  (b) documented Claude Code user-configuration names. If the user started the master with
#      them, peers need the same configuration. None of them carries session lineage.
$configAllowlist = @(
    'CLAUDE_CONFIG_DIR',          # location of the user's Claude config directory
    'CLAUDE_CODE_GIT_BASH_PATH',  # Windows: path to git-bash used by the shell tool
    'CLAUDE_CODE_USE_BEDROCK',    # provider routing
    'CLAUDE_CODE_USE_VERTEX'      # provider routing
)

function Test-UserConfigured([string]$n) {
    if ($configAllowlist -contains $n) { return $true }
    [bool]([Environment]::GetEnvironmentVariable($n, 'User') ?? [Environment]::GetEnvironmentVariable($n, 'Machine'))
}
function Get-InheritedMarkers {
    @(Get-ChildItem env: | Where-Object { $_.Name -match $markerPattern -and -not (Test-UserConfigured $_.Name) } |
      ForEach-Object Name)
}
function Clear-InheritedMarkers {
    foreach ($n in Get-InheritedMarkers) { Remove-Item "Env:$n" -ErrorAction SilentlyContinue }
}

function Assert-NoInheritedMarkers {
    $left = Get-InheritedMarkers
    if ($left) { throw "AGENT-001/002 guard: inherited markers still present: $($left -join ', ')" }
}

if ($SelfTest) {
    $fails = 0
    $env:CLAUDE_CODE_SELFTEST_MARKER = '1'                     # planted, not on any list
    if ((Get-InheritedMarkers) -notcontains 'CLAUDE_CODE_SELFTEST_MARKER') { 'FAIL: guard did not detect planted marker'; $fails++ } else { 'PASS: guard detects planted marker' }
    # Negative control: the SAME assertion used before launch must throw while a marker survives.
    try { Assert-NoInheritedMarkers; 'FAIL: assertion did not throw with a surviving marker'; $fails++ }
    catch { "PASS: assertion throws on surviving marker ($($_.Exception.Message))" }
    # T-208 regression: names outside CLAUDE_CODE_* must also be caught (detector probes V5).
    $env:CLAUDE_AGENT_PROBE = '1'; $env:CLAUDE_SESSION_PROBE = '1'
    $seen = Get-InheritedMarkers
    foreach ($p in 'CLAUDE_AGENT_PROBE','CLAUDE_SESSION_PROBE') {
        if ($seen -contains $p) { "PASS: T-208 probe $p detected" } else { "FAIL: T-208 probe $p not detected"; $fails++ }
    }
    # Preservation control: legitimate user configuration must survive clearing.
    $hadCfg = Test-Path Env:CLAUDE_CONFIG_DIR; $oldCfg = $env:CLAUDE_CONFIG_DIR
    $env:CLAUDE_CONFIG_DIR = 'selftest-config-dir'
    Clear-InheritedMarkers
    if ($env:CLAUDE_CONFIG_DIR -eq 'selftest-config-dir') { 'PASS: allowlisted user config CLAUDE_CONFIG_DIR preserved' } else { 'FAIL: user config CLAUDE_CONFIG_DIR was removed'; $fails++ }
    if ($hadCfg) { $env:CLAUDE_CONFIG_DIR = $oldCfg } else { Remove-Item Env:CLAUDE_CONFIG_DIR }
    try { Assert-NoInheritedMarkers; 'PASS: assertion passes after clearing' }
    catch { "FAIL: $($_.Exception.Message)"; $fails++ }
    exit [int]($fails -gt 0)
}

$before = Get-InheritedMarkers
Clear-InheritedMarkers
Assert-NoInheritedMarkers

Write-Host "[$Name] independent launch: cwd=$root agent=$Agent model=$Model; cleared $($before.Count) inherited marker(s) [$($before -join ', ')]; residual: none"
if ($DryRun) { return }
& claude --name $Name --agent $Agent --model $Model --permission-mode acceptEdits
