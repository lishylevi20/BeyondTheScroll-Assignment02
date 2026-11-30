# Agent Architecture

```
                         user (approvals, publication, screenshots)
                                         │
                            ┌────────────┴────────────┐
                            │  L05-master  (Opus 5.5) │  plan · decisions · integration · git
                            └──┬──────────┬────────┬──┘
              SendMessage /    │          │        │   (named pipe, local, text only)
              ListAgents       │          │        │
        ┌──────────────────────┘          │        └──────────────────────┐
┌───────┴────────┐            ┌───────────┴─────────┐          ┌───────────┴────────┐
│ L05-research   │  content → │ L05-production      │ ← FINDING │ L05-detector       │
│ (opus)         │            │ (sonnet) = FIXER    │  VERIFY → │ (opus) = DETECTOR  │
│ sources, text, │            │ CLS, build, charts, │           │ QA skills, tests,  │
│ bib, data      │            │ figures, fixes      │           │ red team, evidence │
└────────────────┘            └─────────────────────┘           └────────────────────┘
           all four sessions share C:\Users\user\L05; full mesh = 12 directed links
```

## Layers
| Layer | What it is | Where |
|---|---|---|
| **Live sessions** | Four independent interactive `claude.exe` processes, each in its own Windows Terminal tab, each registered in `~/.claude/sessions/<pid>.json` with a unique name | Runtime only |
| **Agent definitions** | Role system prompts that a session boots from (`claude --agent <name>`), or that can be reused as subagents. They are templates, not workers | `.claude/agents/*.md` |
| **Role Skills** | Procedures each role loads on demand | `.claude/skills/<role>/SKILL.md` |
| **QA Skills** | The lecturer's eight QA checks (Phase 03+) | `.claude/skills/qa-*` |
| **Shared state** | Task board, decisions, project state, incidents | `docs/`, `qa/` |
| **Evidence** | Real transcripts and matrices | `evidence/agents/` |

## Design choices
- **Model tiering:** Opus for orchestration, research synthesis and adversarial review; Sonnet for routine production. The reviewer's model differs from the producer's (D-011, handbook B p.74).
- **Independence:** detection and fixing are in different sessions on different models, and closure needs the Detector.
- **Resource control:** one full LaTeX build at a time (`build/.lock`, production only), staggered launches, short messages that reference files, persistent checkpoints in `docs/PROJECT_STATE.md`.
- **Safety:** `--permission-mode acceptEdits` limits auto-approval to file edits in the project. Shell commands and publishing still need the human (M p.35, p.37).
- **Launch:** `scripts/Start-AgentTeam.ps1` (duplicate guard, fixed cwd). **Discovery:** `scripts/agents/Get-AgentSessions.ps1`. **Delivery proof:** `scripts/agents/extract_messages.py`.
