"""qa-super: coordinator of the eight lecturer QA Skills + the content-integrity family.

Usage: python -I tests/super/check_super.py [--root DIR] [--report-pdf X] [--bidi-pdf Y] [--log L] [--mode dev|release]
                                            [--content-only] [--online] | --selftest
Coordinator (skipped with --content-only): runs qa-infra, qa-cls-version, qa-typeset (report + BiDi), qa-bidi,
qa-table, qa-code, qa-img on the given artifacts and fails if any of them fails or cannot run.
Content family (always):
  N1 causal wording: a causal verb in a sentence without a hedge/negation and without an experimental citation   MAJOR
  N2 the Digital Balance Framework is never called validated/proven/effective without a negation                 BLOCKING
  N3 every \\cite key exists in references.bib and has a row in docs/SOURCE_VERIFICATION.md                        BLOCKING
  N4 every bib entry has a DOI or URL; with --online each DOI resolves at doi.org (HTTP < 400)                    MAJOR
  N5 every data/*.csv is named in a data/*.provenance.md                                                          MAJOR
  N6 data↔text: each study_estimates.csv estimate appears in the chapters; each decision_matrix.csv row equals
     the numbers in the chapter row that starts with the same criterion                                           MAJOR
  N7 (T-609) decision_matrix_rationale.csv: one rationale per criterion × alternative, its score equals the matrix,
     and each rationale is non-empty                                                                              MAJOR
Requirements: SK-08 (qa-super), iron laws 2–4, HB-06, DOC-P10, DR-1/2, correlation ≠ causation (CLAUDE.md).
"""
from __future__ import annotations

import argparse
import csv
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from qa_lib import ROOT, Report, included_tex, run, selftest, strip_tex_comments  # noqa: E402

CAUSAL = re.compile(r"\b(causes?|caused|causing|leads? to|led to|results? in|drives?|damages?|destroys?)\b", re.I)
HEDGE = re.compile(r"\b(not|no|cannot|never|neither|nor|reserved|rather than|without|may|might|could|whether|if)\b", re.I)
DBF = re.compile(r"Digital Balance Framework|\bDBF\b|\bframework\b", re.I)
CLAIM = re.compile(r"\b(validated|proven|proves?|effective|evidence-based tool)\b", re.I)


def sentences(text: str):
    flat = re.sub(r"\s+", " ", text)
    return re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", flat)


def bib_entries(path: pathlib.Path) -> dict[str, str]:
    t = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    out = {}
    for m in re.finditer(r"@(\w+)\{([^,\s]+),(.*?)(?=\n@|\Z)", t, re.S):
        out[m.group(2).strip()] = m.group(3)
    return out


def experimental_keys(root: pathlib.Path) -> set[str]:
    p = root / "data" / "evidence_map.csv"
    if not p.is_file():
        return set()
    with open(p, encoding="utf-8", newline="") as fh:
        return {r["cite_key"] for r in csv.DictReader(fh) if re.search(r"experiment", r.get("design", ""), re.I)}


def nums(s: str) -> list[float]:
    out = []
    for m in re.finditer(r"(?<![\w.])-?\d[\d,]*\.?\d*|(?<![\w\d])\.\d+", s):
        try:
            out.append(float(m.group(0).replace(",", "")))
        except ValueError:
            pass
    return out


def content(root: pathlib.Path, rep: Report, online: bool) -> None:
    files = [f for f in included_tex(root) if "chapters" in f.parts or "frontmatter" in f.parts]
    texts = {f: strip_tex_comments(f.read_text(encoding="utf-8", errors="replace")) for f in files}
    exp = experimental_keys(root)
    n1 = n2 = 0
    for f, t in texts.items():
        rel = f.relative_to(root)
        for s in sentences(t):
            keys = {k.strip() for m in re.finditer(r"\\cite\w*\{([^}]+)\}", s) for k in m.group(1).split(",")}
            if CAUSAL.search(s):
                n1 += 1
                ok = bool(HEDGE.search(s)) or (keys and keys <= exp) or "\\emph{" in s and "causal wording" in s
                rep.add("N1-causal-wording", "MAJOR", ok, f"'{CAUSAL.search(s).group(0)}' in: {s[:150]}",
                        location=str(rel), rule="CLAUDE.md: distinguish correlation from causation")
            if DBF.search(s) and CLAIM.search(s):
                n2 += 1
                rep.add("N2-dbf-not-validated", "BLOCKING", bool(HEDGE.search(s)), f"{CLAIM.search(s).group(0)}: {s[:150]}",
                        location=str(rel), rule="iron law 4: DBF is conceptual, never validated")
    rep.ok("N1-N2-inventory", f"{n1} causal-verb sentence(s), {n2} framework-claim sentence(s) checked")
    # N3/N4
    bib = bib_entries(root / "references.bib")
    sv = (root / "docs" / "SOURCE_VERIFICATION.md")
    svt = sv.read_text(encoding="utf-8", errors="replace") if sv.is_file() else ""
    cited = {k.strip() for t in texts.values() for m in re.finditer(r"\\cite\w*\{([^}]+)\}", t) for k in m.group(1).split(",")}
    miss_bib = sorted(cited - bib.keys())
    miss_sv = sorted(k for k in bib if not re.search(rf"(?<![\w-]){re.escape(k)}(?![\w-])", svt))
    rep.add("N3-cites-in-bib", "BLOCKING", not miss_bib, f"{len(cited)} cited keys; missing from references.bib: {miss_bib or 'none'}",
            rule="iron law 3")
    rep.add("N3-bib-verified", "BLOCKING", not miss_sv, f"{len(bib)} bib entries; without SOURCE_VERIFICATION row: {miss_sv or 'none'}",
            rule="iron law 3, HB-06")
    uncited = sorted(bib.keys() - cited)
    rep.add("N3-bib-uncited", "MINOR", not uncited, f"bib entries never cited: {uncited or 'none'}", rule="tidy bibliography")
    nolink = sorted(k for k, v in bib.items() if not re.search(r"^\s*(doi|url)\s*=", v, re.M | re.I))
    rep.add("N4-doi-or-url", "MAJOR", not nolink, f"entries without DOI or URL: {nolink or 'none'}", rule="DOC-P10")
    if online:
        import urllib.request
        bad = []
        for k, v in bib.items():
            m = re.search(r"^\s*doi\s*=\s*[{\"]([^}\"]+)", v, re.M | re.I)
            if not m:
                continue
            req = urllib.request.Request(f"https://doi.org/{m.group(1).strip()}", method="HEAD",
                                         headers={"User-Agent": "qa-super-doi-check/1.0"})
            try:
                class NoRedirect(urllib.request.HTTPRedirectHandler):
                    def redirect_request(self, *a, **kw):
                        return None
                code = urllib.request.build_opener(NoRedirect).open(req, timeout=20).status
            except urllib.error.HTTPError as e:
                code = e.code
            except Exception as e:  # network failure is "could not verify", reported as failure
                code = f"error {type(e).__name__}"
            if not (isinstance(code, int) and code < 400):
                bad.append(f"{k}: {code}")
        rep.add("N4-doi-resolves", "MAJOR", not bad, f"DOIs not resolving at doi.org: {bad or 'none'}", rule="iron law 3")
    # N5
    provs = " ".join(p.read_text(encoding="utf-8", errors="replace") for p in (root / "data").glob("*.provenance.md"))
    nop = sorted(p.name for p in (root / "data").glob("*.csv") if p.name not in provs)
    rep.add("N5-provenance", "MAJOR", not nop, f"CSV files without a provenance note: {nop or 'none'}", rule="iron law 4")
    # N6
    chap = " ".join(texts.values())
    chap_n = set(round(x, 4) for x in nums(chap))
    se = root / "data" / "study_estimates.csv"
    if se.is_file():
        with open(se, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        miss = [f"{r['cite_key']}={r['estimate']}" for r in rows if r.get("estimate") and
                round(float(r["estimate"]), 4) not in chap_n]
        rep.add("N6-estimates-in-text", "MAJOR", not miss, f"{len(rows)} charted estimates; not stated in the chapters: {miss or 'none'}",
                rule="CLAUDE.md: numbers in images repeated in text or tables")
    dm = root / "data" / "decision_matrix.csv"
    if dm.is_file():
        with open(dm, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        bad = []
        for r in rows:
            want = [float(v) for k, v in r.items() if k != "criterion"]
            key = re.split(r"[\s,]+", r["criterion"].strip())[0]       # tables may abbreviate: "Privacy, data minimisation"
            line = next((l for t in texts.values() for l in t.splitlines()
                         if re.match(rf"\s*{re.escape(key)}\b", l) and "&" in l), None)
            if line is None or [round(x, 4) for x in nums(line)] != [round(x, 4) for x in want]:
                bad.append(f"{r['criterion']}: csv {want} vs text {nums(line) if line else 'row not found'}")
        rep.add("N6-matrix-equals-csv", "MAJOR", not bad, f"{len(rows)} criteria; mismatches: {bad or 'none'}",
                rule="data↔text consistency")
        ra = root / "data" / "decision_matrix_rationale.csv"
        if ra.is_file():
            with open(ra, encoding="utf-8", newline="") as fh:
                rat = list(csv.DictReader(fh))
            alts = [k for k in rows[0] if k not in ("criterion", "weight")] if rows else []
            want = {(r["criterion"], a): r[a] for r in rows for a in alts}
            have = {(r["criterion"], r["alternative"]): r for r in rat}
            probs = [f"{c}/{a}: missing" for (c, a) in want if (c, a) not in have]
            probs += [f"{c}/{a}: rationale {have[(c, a)]['score']} ≠ matrix {s}" for (c, a), s in want.items()
                      if (c, a) in have and float(have[(c, a)]["score"]) != float(s)]
            probs += [f"{c}/{a}: empty rationale" for (c, a), r in have.items() if not r.get("rationale", "").strip()]
            rep.add("N7-score-rationale", "MAJOR", not probs, f"{len(want)} scores, {len(rat)} rationales; problems: {probs[:6] or 'none'}",
                    rule="T-609 score challenge")
            terse = [f"{c}/{a}: '{r['rationale'].strip()}'" for (c, a), r in have.items() if len(r["rationale"].split()) < 4]
            rep.add("N7-rationale-substance", "MINOR", not terse, f"rationales under 4 words (no stated reason): {terse or 'none'}",
                    rule="T-609 score challenge")


def coordinate(root: pathlib.Path, rep: Report, a) -> None:
    py = sys.executable
    t = root / "tests"
    runs = [("qa-infra", [t / "infra/check_infra.py", "--mode", a.mode]),
            ("qa-cls-version", [t / "cls-version/check_cls_version.py", "--mode", a.mode]),
            ("qa-table", [t / "table/check_table.py", "--mode", a.mode] + (["--pdf", a.report_pdf] if a.report_pdf else [])),
            ("qa-code", [t / "code/check_code.py", "--mode", a.mode] + (["--pdf", a.report_pdf] if a.report_pdf else [])),
            ("qa-img", [t / "img/check_img.py", "--mode", a.mode] + (["--pdf", a.report_pdf] if a.report_pdf else []))]
    if a.report_pdf:
        runs.append(("qa-typeset report", [t / "typeset/check_typeset.py", "--pdf", a.report_pdf, "--doc", "report", "--mode", a.mode,
                                           "--out", str(root / "qa/out/qa-typeset-report")] + (["--log", a.log] if a.log else [])))
    if a.bidi_pdf:
        runs.append(("qa-bidi", [t / "bidi/check_bidi.py", "--pdf", a.bidi_pdf] + (["--primary-pdf", a.report_pdf] if a.report_pdf else [])))
        runs.append(("qa-typeset bidi", [t / "typeset/check_typeset.py", "--pdf", a.bidi_pdf, "--doc", "bidi", "--cover-pages", "1",
                                         "--font-allow", r"^(?:[A-Z]{6}\+)?(Libertinus|DavidCLM)", "--out", str(root / "qa/out/qa-typeset-bidi")]))
    for name, cmd in runs:
        rc, out = run([py, "-I", *map(str, cmd)], cwd=root, timeout=900)
        last = next((l for l in reversed(out.splitlines()) if re.match(r"qa-[\w-]+: (PASS|FAIL)", l)), out.strip()[-160:])
        rep.add(f"S-{name.replace(' ', '-')}", "BLOCKING", rc == 0, f"exit {rc}: {last}", rule="lecturer Table 2")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--report-pdf")
    ap.add_argument("--bidi-pdf")
    ap.add_argument("--log")
    ap.add_argument("--mode", choices=["dev", "release"], default="dev")
    ap.add_argument("--content-only", action="store_true")
    ap.add_argument("--online", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    root = pathlib.Path(a.root)
    rep = Report("qa-super", a.mode, str(root), pathlib.Path(a.out) if a.out else None)
    content(root, rep, a.online)
    if not a.content_only:
        coordinate(root, rep, a)
    return rep.finish()


# ---------------------------------------------------------------- self-test
CH = ("Longitudinal studies predict later symptoms but cannot establish cause \\cite{a2020}. "
      "The Digital Balance Framework is conceptual and has not been validated. "
      "Body image correlates at $r = .169$ \\cite{a2020}.\n"
      "Evidence & 0.20 & 2 & 4 \\\\\n")


def _root(base: pathlib.Path, name: str, ch: str = CH, sv: bool = True, rationale_score: str = "4") -> list[str]:
    r = base / name
    for d in ("chapters", "data", "docs"):
        (r / d).mkdir(parents=True, exist_ok=True)
    (r / "main.tex").write_text("\\input{chapters/ch1}\n", encoding="utf-8")
    (r / "chapters" / "ch1.tex").write_text(ch, encoding="utf-8")
    (r / "references.bib").write_text("@article{a2020,\n title={T},\n doi={10.1000/x}\n}\n", encoding="utf-8")
    (r / "docs" / "SOURCE_VERIFICATION.md").write_text("| a2020 | verified |\n" if sv else "| other |\n", encoding="utf-8")
    (r / "data" / "study_estimates.csv").write_text("cite_key,estimate\na2020,0.169\n", encoding="utf-8")
    (r / "data" / "decision_matrix.csv").write_text("criterion,weight,A1,A2\nEvidence,0.20,2,4\n", encoding="utf-8")
    (r / "data" / "decision_matrix_rationale.csv").write_text(
        f"criterion,alternative,score,rationale\nEvidence,A1,2,Time-based logic explains little variance\n"
        f"Evidence,A2,{rationale_score},Targets the mechanism named in the cited review\n", encoding="utf-8")
    (r / "data" / "x.provenance.md").write_text("study_estimates.csv decision_matrix.csv decision_matrix_rationale.csv\n", encoding="utf-8")
    return ["--root", str(r), "--content-only", "--out", str(base / "out" / name)]


def run_selftest() -> int:
    base = ROOT / "build" / "L05-detector" / "selftest-super"
    cases = [
        ("clean content passes", _root(base, "clean"), 0),
        ("unhedged causal claim on correlational study fails",
         _root(base, "causal", CH.replace("Body image correlates at", "Social media use causes body image problems at")), 1, "N1"),
        ("DBF called validated fails", _root(base, "dbf", CH.replace("has not been validated", "is a validated tool")), 1, "N2"),
        ("cited key without verification row fails", _root(base, "sv", sv=False), 1, "N3-bib-verified"),
        ("charted estimate absent from text fails", _root(base, "est", CH.replace(".169", ".17")), 1, "N6-estimates"),
        ("matrix row differs from CSV fails", _root(base, "mat", CH.replace("& 2 & 4", "& 2 & 5")), 1, "N6-matrix"),
        ("rationale score differs from matrix fails", _root(base, "rat", rationale_score="3"), 1, "N7"),
        ("abbreviated criterion name in table passes",
         _root(base, "abbr", CH.replace("Evidence & 0.20", "Evidence, short & 0.20")), 0),
    ]
    return selftest(cases, pathlib.Path(__file__).resolve())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
