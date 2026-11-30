# Team Task Board

Status: TODO · IN PROGRESS · REVIEW · DONE · BLOCKED. Maintained by L05-master. Owners report through `[DONE]` messages. Evidence for every DONE is linked.

| ID | Owner | Objective | Depends on | Deliverable | Acceptance criteria | Status | Reviewer |
|---|---|---|---|---|---|---|---|
| T-201 | master | Launch the 3 peer sessions without duplicates | — | 4 ALIVE registered sessions | `Get-AgentSessions.ps1` shows 4 unique L05-* names, ALIVE, cwd = project | DONE after AGENT-001 fix (`evidence/agents/AGENT-001-after.txt`) | detector |
| T-202 | master | Full-mesh PING/PONG test | T-201 | `evidence/agents/PEER_DISCOVERY.md`, `PING_PONG_MATRIX.md` | 12 directed links each PASS/FAIL/UNTESTED, backed by receiver transcripts | DONE: 12/12 PASS (mesh-01 + mesh-01b) | detector |
| T-203 | research, production, detector | Answer the mesh test and keep a verbatim log | T-202 | `evidence/agents/logs/<name>.md` | PONG + roster + MESH line sent; log written | DONE (messages verified in transcripts) | master |
| T-204 | research | Research-integrity risk assessment | T-202 | `evidence/agents/collab/research-risks.md` | ≤ 8 risks with L, I, mitigation and requirement IDs | DONE (reviewed by detector; adjudicated in T-207) | detector |
| T-205 | production | Publishing and BiDi engineering risk assessment | T-202 | `evidence/agents/collab/production-risks.md` | ≤ 8 risks with L, I, mitigation and requirement IDs; covers BIDI-001/002 | DONE (reviewed by detector; adjudicated in T-207) | detector |
| T-206 | detector | Independent challenge of T-204 and T-205; VERIFY AGENT-001 | T-204, T-205 | `evidence/agents/collab/detector-challenge.md`; AGENT-001 verification section | Every risk AGREE/CHALLENGE/MISSING-MITIGATION; ≥ 1 missing risk per list; VERIFY verdict | DONE (16 verdicts, DR-1..4; AGENT-001 VERIFIED-PENDING-HUMAN; found AGENT-002, now CLOSED) | master |
| T-207 | master | Consolidate; ADOPT/REJECT each recommendation | T-206 | `evidence/agents/COLLABORATION_DEMO.md` | Every recommendation has a decision and rationale | DONE (22 items: 20 adopted, 2 in part) | detector |
| T-208 | master (fix) / detector (verify) | Widen the marker pattern to `^CLAUDE` (AGENT-002 residual V5) | — | `scripts/agents/Invoke-PeerSession.ps1` + SelfTest probe `CLAUDE_AGENT_PROBE` | Detector's V5 probes cleared; SelfTest PASS | DONE: detector VERIFY PASS, regression `tests/agents/Test-PeerSessionGuard.ps1 -NegativeControl` (`evidence/agents/T-208-verify-detector.txt`); help-text Low fixed | detector |
| T-301 | production (fix) / detector (verify) | BIDI-001 permanent fix | CLS stage | Now TODO T-409/T-410 | PRD §15 c1 | TODO (Phase 04) | detector |
| T-302 | production / detector | BIDI-002 permanent fix | CLS stage | Now TODO T-409/T-411 | PRD §15 c2 | TODO (Phase 04) | detector |
| C-01…04 | all four | Expert committee papers | — | `evidence/agents/collab/*-committee.md` | Independent; measurable ACs | DONE | master (adjudication `docs/EXPERT_COMMITTEE.md`) |
| RT-PRD1 | detector | Red team PRD v1.0 (resumed after ENOTFOUND) | PRD v1.0 | `collab/detector-prd-review.md` | 22 findings | DONE | master |
| RV-PRD1-R/P | research / production | Domain reviews PRD v1.0 | PRD v1.0 | `collab/research-prd-review.md`, `collab/production-prd-review.md` | 13 + 13 findings | DONE | master |
| T-304 | master | PRD v1.1 (48 findings adjudicated) | reviews | `PRD.md`, `docs/PRD_REVIEW_HISTORY.md` | Every finding decided with a reason | REVIEW | detector (RT-PRD1-F) |
| P5-DET | detector | Phase 05: 8 QA Skills in TODO order (T-401 first), BiDi failing tests before fixes, independent verification and visual QA | — | `.claude/skills/qa-*`, `tests/`, `qa/` | Every Skill has a failing and a passing fixture | IN PROGRESS | master |
| P5-PROD | production | Phase 05: ENV-001 fix, typography tests, CLS 0.x, cover, skeleton, build scripts, charts, BIDI fixes, showcase, BiDi validation, capacity report | Skills ready | CLS + docs + PDFs + previews | Detector VERIFY | IN PROGRESS | detector |
| P5-RES | research | Phase 05: content spec, skeleton text files, references.bib (5 verified sources) | — | `docs/CONTENT_SPEC.md`, `chapters/`, `frontmatter/`, `references.bib` | Spec matches the budget; no padding | IN PROGRESS | detector |
| ENV-001 | detector (register) / production (fix) | Silent MiKTeX auto-installs | — | `qa/incidents/ENV-001.md` | See TODO T-402/T-403 | VERIFYING (D-038 10/10 PASS; R1 mitigation per D-041 submitted) | detector |
| FINAL-R | research | All research + full chapters (FINAL prompt §10–12) | — | chapters, summary, bib, data CSVs, SOURCE_VERIFICATION | TODO T-601…T-609 ACs | IN PROGRESS | detector |
| FINAL-P | production | CLS 4–6, BIDI fixes, visuals, integration, release PDFs, reproducibility | Skills, chapters | `release/*.pdf`, figures, previews | 25 pp; TODO T-410…T-705 ACs | IN PROGRESS | detector |
| FINAL-D | detector | Remaining Skills, verifications, final red team, compliance draft | product milestones | `.claude/skills/qa-*`, `qa/`, `evidence/qa/` | FINAL prompt §15, §19 | IN PROGRESS | master |
