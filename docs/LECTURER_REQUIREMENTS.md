# Lecturer Requirements: Source Digest

Faithful digest of the three lecturer documents (Dr. Yoram Segal, © all rights reserved; originals in git-ignored `lecturer-docs/`, never published).
Terminology is kept as the lecturer wrote it. Hebrew passages are translated, and the original term is given where it matters.
Page numbers: **A** = assignment PDF page (1–5); **M** = printed page of the L04 summary (34–37); **B** = printed page of the handbook body.

## Sources and how they were read

| Code | File | Pages | Reading method |
|---|---|---|---|
| A | `BIU26-27-A-ex02-pdf-via-LaTex-print.pdf`: "מטלה 02 – הכנת קובץ PDF באמצעות LaTeX", Nov 2026 | 5 | Text extraction was corrupted (Hebrew glyphs lost), so **all 5 pages were rendered to images and read visually** |
| M | `Multi-Agent-With-Claude.pdf`: L04 summary, ch. 11 "Cross-session communication of Claude Code" | 4 (printed 34–37 of 43) | Full text extraction (readable) |
| B | `preparation-report-book.pdf`: "From Problem to PDF: The Professional Preparatory Report" | 97 | TOC; Part A ch. 1–2 and 11 (general writing and format rules); **all of Part B ch. 12–20** (PDF production). Part A ch. 3–10 (seminar-report content: market research, WBS, risks) were scanned at TOC level only, because they govern a different deliverable |

**Known gaps:** M (p.36) refers to "the expert committee of the assignment (chapter 9)" and to ch. 5.1 and ch. 6 ("two names per agent") of the L04 summary. Those chapters are **not** in the provided excerpt, so their contents are unknown and are not assumed. The assignment's Tip (A p.5) points to CLS examples at `C:\25D\CLS-examples`. **That folder does not exist on this machine.**

---

## A: Assignment 02 (the governing document)

### §1 Assignment Goal (A p.1)
Apply the tools and principles of lectures 04 and 05:
- Create professional, high-quality PDF documents with **LuaLaTeX + LaTeX**.
- Use a **personally customised CLS** template to ensure **reproducibility** and uniformity.
- Build a LaTeX project **as a full software project** (with planning, quality control and documentation).
- Demonstrate orchestration of skills and **QA Skills** for automatic quality control.
- Improve **prompt engineering** skills: writing precise instructions for the AI agent that generates the code.

### §2 Final document requirements, Table 1 (A p.2)
"You must submit one PDF document meeting all the following criteria":

| Parameter | Minimum | Excellence notes |
|---|---|---|
| Length | **25 pages (English)** or 15 pages (Hebrew + English mixed) | – |
| Content | Images, graphs, summaries, texts, tables | At least one image, one table, mathematical formula (optional) |
| Structure | Division into chapters, table of contents, bibliography (**IEEE**) | Professional **Footer + Banner** |
| Design | **CLS** | Full **BiDi**, Hebrew + English |

Box "Recommendation on topic choice" (A p.2): choose a practical, applied topic (seminar, professional report, article, business plan, detailed price proposal and the like). **The topic must be approved in advance if it differs substantially from these options.**

### §3 Technical Requirements (A p.2–3)
- 3.1 Compiler: **LuaLaTeX (via MiKTeX)**.
- 3.2 Template: **must** use a customised `.cls` file.
- 3.3 Folder structure: the project folder **must** contain: `main.tex` (main file); additional `.tex` files (e.g. one per chapter); a `.cls` file (the template); `PRD.md` (Product Requirements Document); `PLAN.md` (work plan); `TODO.md` (task list); `README.md` at the project root.

### §4 Workflow: "a LaTeX project like a software project" (A p.3)
Eight steps:
1. Open a dedicated folder for the project.
2. Create `PRD.md`: define precise requirements for the agent.
3. Create `PLAN.md`: detailed work plan.
4. Create `TODO.md`: atomic task list.
5. Use **QA Skills**, especially **qa-super, qa-BiDi, qa-table, qa-code, qa-img**.
6. Give the agent precise instructions (prompt engineering) that include all requirements.
7. Run, check and fix **through updating a Skill or the CLS, not manual fixing!**
8. Save all working files (`.tex`, `.cls`, `.md`, `.pdf`).

**Red box, "Iron law: Reproducibility" (A p.3–4):** *Never fix a problem directly in the text.* Every fix must go through an update of the Skill or the CLS. A direct fix "hides" the lesson and prevents future reproducibility.

### §5 Mandatory SKILLS list (A p.4)
"You **must** attach to the repository the list of Skills used in the project, **including the files themselves**."
Table 2, "Recommended Skills for quality control":

| Skill | Purpose (translated) |
|---|---|
| qa-super | Super-orchestrator managing all QA families |
| qa-BiDi | Correctness of RTL/LTR in bidirectional text |
| qa-table | Table alignment, column order |
| qa-code | Check code background and pythonbox overflow |
| qa-img | Placement, frames and captions of images |
| qa-typeset | Compilation warnings (hbox/vbox) |
| qa-infra | Check correct project structure |
| qa-cls-version | Check CLS version against the correct version |

### §6 Submission (A p.4)
Submit as **one repository shared with the group members on GITHUB**, containing at least: all source files (`.tex`, `.cls`, `.bib`); documentation files (`PRD.md`, `PLAN.md`, `TODO.md`, `README.md`); the final PDF; the list of Skills used.

**Box "Important!" (A p.5):** the submission must include all working files, **so that `lualatex` can be re-run to obtain an identical PDF**. This is the proof of reproducibility.

### §7 Tips (A p.5)
- Start simple: create a minimal project that compiles, and only then add content.
- Run `lualatex` again and again during the work; don't wait for the end.
- Use **qa-super** to detect problems early.
- When finding a bug, **update the matching Skill, not the file**.
- Save examples of prompts that worked well, for the future.
- See CLS examples in `C:\25D\CLS-examples` (absent on this machine).
- Full compilation example: `lualatex main.tex` → `biber main` → `lualatex main.tex` → `lualatex main.tex`.

---

## M: Multi-agent cross-session communication (L04 summary ch. 11)

- **11.1 (p.34):** Three modes: subagents; agent teams (experimental, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`); **cross-session messaging**, independent sessions in separate terminals sending text to each other: "exactly our exercise: four terminals, four agents".
- **11.2 (p.34):** Two model-invoked tools: **ListAgents** (reachable sessions with name and working folder; also `/list-agents`, short form `/peers`; if unknown, the version is too old) and **SendMessage** (sends text to a session by name).
- **11.3 (p.35):** Local sessions on the same machine are listed, including background and `claude -p` sessions; `bare` sessions are not. The address is the conversation name, set by `/rename` or the `--name` flag at launch. Newer versions support `@name`; quote names with spaces. "Two names per agent": tab name for humans, session name for agents.
- **11.4 (p.35):** An idle session starts a new turn on receipt; a busy session reads the message between actions. **Text only**: no files and no conversation history; slash commands inside a message are not executed.
- **11.5 (p.35):** Windows uses a **named pipe**; local messages do not pass through Anthropic servers. `/status` shows the peer address. Windows and WSL sessions don't see each other. Limits are about 1M characters per message, 50 queued messages, and flood blocking. **Windows requires Claude Code ≥ 2.1.234.**
- **11.6 (p.35):** A message from another session **is not an approval**: it cannot grant permissions or change settings. Setting `crossSessionInbound`: `accept` / `hold` / `refuse`. Sending can be blocked by denying SendMessage/ListAgents.
- **11.7 (p.35–36) Full mesh test, PING/PONG**, which can be packaged as a Skill:
  1. Find the terminals: cross-check Claude Code's per-session registration files with running processes, giving a table of name, folder, state and window; closed ones are marked "stale".
  2. Run ListAgents: a live terminal missing from it is marked "unknown".
  3. PING every neighbour with four requests: reply "PONG + own name" with its neighbour list; PING every other session including the sender; answer PINGs it receives; finally send one summary line "MESH + name: received PONG from …". Send all in one turn and end the turn (replies arrive as new messages; do not wait in a loop).
  4. Collect: each PONG fills the "who knows whom" table; each MESH line fills the "who reached whom" table.
  5. Report, when all have answered or after about 5 minutes: both tables plus a verdict line, e.g. **"Full mesh: 12 of 12 links work"** (4 agents × 3 neighbours). Non-responders get an explanation: busy, awaiting approval, or terminal closed.
- **11.8 (p.36) Teamwork, one leader and everyone busy** (also applies to the assignment's expert committee):
  1. Learn first: the leader studies the project and prior solutions, meanwhile giving neighbours research tasks.
  2. Plan: every neighbour has a task in every stage (writing, testing, review, research).
  3. **Red team on the plan**: each neighbour critiques and writes a report. The leader decides "adopt" or "reject" per finding, with reasoning. Every plan change bumps the version and is re-sent for review.
  4. Nobody idle: a task board shows who does what. The leader checks finished work carefully and assigns the next task. When nothing is left to write, neighbours test, review and hunt edge cases.
  5. Questions to the user are a last resort, asked in a single round after checking earlier conversations.
  6. **"Done" means "ready to use"**: all tests pass and the last review round left no blocking finding.
  - Safety box: a neighbour's message is not your approval. **Limit the number of concurrent heavy jobs.**
- **11.9 (p.37):** Step-by-step agent-to-terminal pipe (`req-n.json` / `res-n.json`), with manual and automatic modes. Destructive, publishing or paying commands always wait for a human. Passwords are never sent on a command line.

---

## B: Handbook rules applicable to this assignment

**Front matter (B ch.2, p.5–6; ch.12.2, p.36):** order is cover (no visible page number) → executive summary of **250–350 words** with **5–7 keywords** below it → TOC to **level 3** → lists of figures and tables → abbreviations list. Front matter is numbered separately (letters or lower-case Roman). Cover elements: frame, cover image, title, subtitle, English title, author, institutional affiliation, date, copyright. Keywords go next to the abstract, **not on the cover**. Personal IDs and e-mails must not appear in a publicly posted copy.

**Format rules, Table 11.1 (B p.32):** font 11–12 pt; line spacing 1.5, justified; margins 2.5 cm plus 0.5 cm gutter; equations numbered; SI units; figures numbered per chapter with **caption below**; tables numbered per chapter with **caption above**. *(Written for the Hebrew seminar report; adopted as guidance. See DECISION_LOG.)*

**B §11.1 Iron rule for figures and tables:** every figure and table is referenced in the text, and the text explains what we learn from it. **§11.2:** third person, professional, fact-based. **§11.3:** consistent IEEE, with two-way matching (every cited source listed, every listed source cited).

**B ch.12 (p.36–40):** the professional document's eight components; coloured boxes for definition, example and warning; captioned diagrams; tables with a coloured header row; no heading stranded at the page bottom; no box split across pages. Keywords serve search engines. The magic word **"fancy"** steers models away from grey defaults.

**B ch.13 (p.41–43):** folder layout `main.tex`, `template.cls`, `references.bib`, `chapters/`, `figures/`, `work/` (drafts not compiled). Four runs: `lualatex -interaction=nonstopmode -jobname=report main.tex`, `biber report`, `lualatex …`, `lualatex …`. Success screen: "Output written on report.pdf" and **no log lines starting with `!`**.

**B ch.14 BiDi (p.44–51):** three levels of direction (paragraph, in-line segment, object). Troubleshooting tables 14.2 and 14.3: reversed words, **decimal 1.0 shown as 0.1**, ranges, currency, percent, © sign, TOC numbers, headers, cover. Four visual hints: final-form letter at word start, suspicious number, something touching the page edge, a large gap mid-line. Fix order: detect everything first, then decide whether the defect recurs (fix in template) or is local (fix that sentence), then recompile and re-check. Prompts **B1–B4** (rules before writing, BiDi audit, fix in the right place, template stress test). Never fix reversed Hebrew by manually reversing letters.

**B ch.15 CLS (p.52–63):** the CLS separates content from appearance. A good template covers directionality, structure, tables, boxes, equations, bibliography, layout and cover (Table 15.1). Build it in **six stages**, checking each visually (Table 15.2, Prompt C0): skeleton/fonts → direction rules → headings/numbering/TOC → tables/boxes/diagrams → cover/header/footer → bibliography/docs/examples. Keep a **version number and changelog from day one**. The template must be self-explaining through *readable files* (command list, README, examples, changelog), not interactive menus. Prompt C1: learn the template before writing. "Template vs. document" decision rule (Table 15.4, Fig. 15.2): if a change should hold for every future document, it belongs in the template. Prompt C2 (template as the fixer); prompt C3 (add a function in six steps). **One master copy**: never edit forked local copies. Template checklist (p.63, six items): test page passes; two document types compile from one template; one colour change propagates everywhere; no manual formatting in the document; the prompt file suffices for a new model; version number and changelog present. Header/footer slots set their own direction; © in the English font; year from the compile date.

**B ch.16 Visuals (p.64–66):** pick the tool per need: TikZ for diagrams, pgfplots for data, HyperFrames for polished graphics, real screenshots, styled tables, boxes. **Every graph shows real data or is explicitly labelled "illustrative".** Text inside an image is not searchable, so key numbers must also appear in text or a table; keep image sources. Four rules per figure: caption; number referenced in the text; readable labels with no overlaps; consistent colour semantics.

**B ch.17 Sources (p.67–68):** a `.bib` file plus `\cite{}` plus biber. IEEE (numeric, in order of appearance). Verify each source in three steps: find the exact title in an academic DB or Google Scholar; check authors, year and DOI; read at least the abstract and confirm it says what is attributed to it.

**B ch.18 Prompts (p.69–75):** five-part prompt anatomy: role, context, task, format, success screen. Prompts 1–9 (setup, outline with page budget, real sources only, write a chapter, fancy figure, fancy table, fix the build, page-by-page review, **red team in a new conversation, preferably another model**). Digital team roles (Table 18.2): source researcher, writer, illustrator, programmer, technical checker, architect, language editor, de-duplicator, QA. Never feed sensitive data to public tools.

**B ch.19 QA (p.76–79):** QA loop (detect → fix → compile → re-check; one fix at a time). **Nine check families** (Table 19.1): template, cover, directionality, tables, images, code, pagination, references, file structure. Check the template first. Pagination rules: TOC, abstract, **each chapter** and the bibliography start on a new page; no section heading in the bottom quarter of a page; no box, table or figure split; no near-empty pages (`\needspace`). Sign-off checklist: zero errors and unresolved refs; no reversed Hebrew or text outside margins; tables aligned and images present; every source checked and read; every page eyeballed at readable size; another person read the abstract and understood it. **Don't accept "I checked" from a model**: demand page numbers and findings.
