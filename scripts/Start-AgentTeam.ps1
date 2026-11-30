<#
.SYNOPSIS
  Opens the three additional named Claude Code sessions of the Beyond the Scroll team as
  Windows Terminal tabs (tab title = session name: the lecturer's "two names per agent", M p.35).

.DESCRIPTION
  The master session is the one already running: rename it with `/rename L05-master`.
  Each peer boots from its project agent definition (.claude/agents/<agent>.md) via --agent,
  so its role prompt is loaded at session start. The definition is a template, and the tab is
  the live, independent session.

  Safety:
   - Working directory is fixed to this project root (no other project is touched).
   - Duplicate guard: a name that already has an ALIVE registered session is skipped.
   - --permission-mode acceptEdits: file edits inside the project are auto-accepted; shell
     commands and anything else still require the user's approval in that tab.
   - Launches are staggered to avoid simultaneous heavy start-up (M p.36).

  Model tiering (D-011, D-016): research = opus (synthesis), production = sonnet (routine
  build work, efficient), detector = opus (adversarial review; deliberately != production).

.EXAMPLE
  pwsh -File scripts\Start-AgentTeam.ps1            # dry run: print commands only
  pwsh -File scripts\Start-AgentTeam.ps1 -Launch    # open the tabs
#>
param([switch]$Launch)

$root = Split-Path -Parent $PSScriptRoot
$team = @(
    @{ Name = 'L05-research';   Agent = 'research-specialist'; Model = 'opus'   },
    @{ Name = 'L05-production'; Agent = 'latex-production';    Model = 'sonnet' },
    @{ Name = 'L05-detector';   Agent = 'qa-detector';         Model = 'opus'   }
)

# Names that already belong to a live session (duplicate guard)
$live = @()
foreach ($f in Get-ChildItem (Join-Path $env:USERPROFILE '.claude\sessions') -Filter '*.json' -ErrorAction SilentlyContinue) {
    try { $s = Get-Content $f.FullName -Raw | ConvertFrom-Json } catch { continue }
    if (Get-Process -Id $s.pid -ErrorAction SilentlyContinue) { $live += $s.name }
}
# AGENT-001 lesson: an unregistered (child-marked) peer is invisible to the registry, so also
# match live claude.exe command lines.
foreach ($p in Get-CimInstance Win32_Process -Filter "Name='claude.exe'") {
    if ($p.CommandLine -match '--name\s+(L05-[a-z]+)') { $live += $Matches[1] }
}

foreach ($a in $team) {
    if ($live -contains $a.Name) { "SKIP $($a.Name): already running"; continue }
    # AGENT-001: never run `claude` directly in the tab. The wrapper clears the child-session
    # markers inherited from the launching Claude Code session, then starts the peer.
    $wrapper = Join-Path $root 'scripts\agents\Invoke-PeerSession.ps1'
    $wtArgs = @('-w', '0', 'new-tab', '--title', $a.Name, '--suppressApplicationTitle',
                '-d', $root, 'pwsh', '-NoExit', '-NoProfile', '-File', $wrapper,
                '-Name', $a.Name, '-Agent', $a.Agent, '-Model', $a.Model)
    "wt " + ($wtArgs -join ' ')
    if ($Launch) {
        Start-Process wt -ArgumentList $wtArgs
        Start-Sleep -Seconds 3
    }
}
if (-not $Launch) { "`n(dry run: add -Launch to open the tabs)" }
