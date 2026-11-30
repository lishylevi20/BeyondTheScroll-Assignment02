"""TeX dependency control for ENV-001 (D-032 fallback + process-scoped installer disable).

Never calls kpsewhich (it auto-installs and has no switch to stop it). All facts come from
MiKTeX's own ini files, logs and the recorder (.fls) file.

  preflight        every package in config/tex-packages.txt is installed, with the recorded digest
  bibsources       before biber: every \\addbibresource target in the .bcf is a file in the project
  verify           after a build: no install happened, every TeX/font file used belongs to a listed package
  update-manifest  (explicit) add the packages a successful build used
  provision        (explicit) install listed-but-missing packages with a logged `miktex packages install`
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL_ROOT = Path(os.environ["LOCALAPPDATA"], "Programs", "MiKTeX")
DATA_ROOTS = [Path(os.environ["LOCALAPPDATA"], "MiKTeX"), Path(os.environ["APPDATA"], "MiKTeX")]
LOG_DIR = DATA_ROOTS[0] / "miktex" / "log"
MANIFEST = ROOT / "config" / "tex-packages.txt"
INSTALL_RE = re.compile(r"^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d).*?installing package (\S+)", re.M)
HEADER = [
    "# TeX packages this project depends on (REP-P3, ENV-001, D-032).",
    "# Format: <MiKTeX package id> <version|-> <MiKTeX content digest|->",
    "# Edit only by: scripts/build.ps1 -Mode Manifest   (or add an id, then -Mode Provision).",
    "# Limitation: digests come from MiKTeX's package database, not from hashing installed files.",
]


def ini_sections(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    cur = None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("[") and line.endswith("]"):
            cur = out.setdefault(line[1:-1], {"files": []})
        elif cur is not None and "=" in line and not line.startswith(";"):
            key, val = line.split("=", 1)
            if key == "run[]":
                cur["files"].append(val)
            elif key in ("version", "digest"):
                cur[key] = val
    return out


def package_db() -> tuple[dict, set[str], dict, dict]:
    cfg = INSTALL_ROOT / "miktex" / "config"
    db = ini_sections(cfg / "package-manifests.ini")
    installed = set(ini_sections(cfg / "packages.ini"))
    by_path: dict[str, set[str]] = {}
    fonts_by_stem: dict[str, set[str]] = {}
    for name, info in db.items():
        for f in info["files"]:
            rel = f.removeprefix("texmf/").lower()
            by_path.setdefault(rel, set()).add(name)
            if rel.endswith((".otf", ".ttf")):
                fonts_by_stem.setdefault(Path(rel).stem, set()).add(name)
    return db, installed, by_path, fonts_by_stem


def read_manifest(path: Path) -> tuple[dict[str, tuple[str, str]], dict[str, str]]:
    pkgs, meta = {}, {}
    if not path.is_file():
        return pkgs, meta
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# engine:"):
            key, val = line[len("# engine:"):].split("=", 1)
            meta[key.strip()] = val.strip()
            continue
        parts = line.split("#", 1)[0].split()
        if parts:
            pkgs[parts[0]] = (parts[1] if len(parts) > 1 else "-", parts[2] if len(parts) > 2 else "-")
    return pkgs, meta


def engine_versions() -> dict[str, str]:
    out = {}
    for key, cmd in (("lualatex", ["lualatex", "--disable-installer", "--version"]), ("biber", ["biber", "--version"])):
        r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=180)
        out[key] = (r.stdout.strip().splitlines() or ["?"])[0]
    return out


def installs_since(since: str, log_dir: Path) -> list[str]:
    found = set()
    for log in sorted(log_dir.glob("*.log")):
        for when, pkg in INSTALL_RE.findall(log.read_text(encoding="utf-8", errors="replace")):
            if when >= since:
                found.add(f"{when} {pkg} ({log.name})")
    return sorted(found)


def preflight(manifest: Path) -> list[str]:
    pkgs, meta = read_manifest(manifest)
    if not pkgs:
        return [f"manifest {manifest} is missing or empty"]
    db, installed, _, _ = package_db()
    errors = []
    for name, (version, digest) in sorted(pkgs.items()):
        if name not in installed:
            errors.append(f"package not installed: {name} (run scripts/build.ps1 -Mode Provision)")
            continue
        now = (db.get(name, {}).get("version", "-") or "-", db.get(name, {}).get("digest", "-") or "-")
        if digest != "-" and now[1] != digest:
            errors.append(f"package changed: {name} manifest {version}/{digest[:8]} installed {now[0]}/{now[1][:8]}")
    for key, val in engine_versions().items():
        if key in meta and meta[key] != val:
            errors.append(f"engine changed: {key}: manifest '{meta[key]}' now '{val}'")
    return errors


def used_packages(fls: Path) -> tuple[dict[str, set[str]], list[str]]:
    """Return ({file -> owning packages}, errors) for everything a build read."""
    _, _, by_path, fonts_by_stem = package_db()
    used: dict[str, set[str]] = {}
    errors = []
    root, install = str(ROOT).lower(), str(INSTALL_ROOT).lower()
    data = [str(p).lower() for p in DATA_ROOTS]
    for line in fls.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("INPUT "):
            continue
        raw = line[6:].strip().strip('"')
        p = Path(raw)
        full = os.path.normpath(str(p if p.is_absolute() else ROOT / p)).lower()
        if full.startswith(install + os.sep):
            rel = full[len(install) + 1:].replace(os.sep, "/")
            if rel in by_path:
                used[rel] = by_path[rel]
            elif rel.startswith(("tex/", "fonts/opentype/", "fonts/truetype/", "scripts/")):
                errors.append(f"file in TeX tree with no owning package: {rel}")
        elif any(full.startswith(d + os.sep) for d in data):
            # Generated data. A cached font (.luc) still has to come from a listed package.
            if full.endswith(".luc") and f"{os.sep}fonts{os.sep}otl{os.sep}" in full:
                stem = Path(full).stem
                if stem in fonts_by_stem:
                    used[f"font:{stem}"] = fonts_by_stem[stem]
                else:
                    errors.append(f"font not provided by any MiKTeX package (system font?): {stem}")
        elif not full.startswith(root + os.sep):
            errors.append(f"input outside the project and the TeX trees: {p.name} (in {p.parent.name})")
    return used, errors


def listfiles_check(log: Path, fls: Path) -> list[str]:
    text = log.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"\*File List\*\n(.*?)\n\s*\*{5,}", text, re.S)
    if not m:
        return ["log has no \\listfiles block"]
    seen = {Path(l[6:].strip().strip('"')).name.lower()
            for l in fls.read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith("INPUT ")}
    names = [l.split()[0] for l in m.group(1).splitlines() if re.match(r"\s*\S+\.(sty|cls|clo|def)\b", l)]
    return [f"\\listfiles entry not in recorder file: {n}" for n in names if n.lower() not in seen]


def bib_sources(bcf: Path) -> list[str]:
    """Every \\addbibresource target (as biblatex wrote it to the .bcf) must be a project file.

    Biber asks plain kpsewhich, which can auto-install, for any data source it does not find
    (ENV-001 R1, D-041). Reading the .bcf covers declarations from any .tex, .sty or .cls.
    """
    errors = []
    for node in ET.parse(bcf).iter("{https://sourceforge.net/projects/biblatex}datasource"):
        name = (node.text or "").strip()
        why = None
        if node.get("type") != "file":
            why = f"type '{node.get('type')}' is not a local file"
        elif node.get("glob") == "true" or any(c in name for c in "*?["):
            why = "wildcards are not allowed"
        elif not name or Path(name).anchor:
            why = "must be a path relative to the project root"
        else:
            target = (ROOT / name).resolve()
            if not target.is_relative_to(ROOT) or target.is_relative_to(ROOT / "build"):
                why = "resolves outside the project sources"
            elif not target.is_file():
                why = "no such file in the project"
        if why:
            errors.append(f"\\addbibresource{{{name}}}: {why}")
    return errors


def write_manifest(manifest: Path, names: set[str]) -> None:
    db, _, _, _ = package_db()
    lines = list(HEADER) + [f"# engine: {k} = {v}" for k, v in engine_versions().items()]
    for n in sorted(names):
        info = db.get(n, {})
        lines.append(f"{n} {(info.get('version') or '-').replace(' ', '_')} {info.get('digest') or '-'}")
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["preflight", "bibsources", "verify", "update-manifest", "provision"])
    ap.add_argument("--manifest", type=Path, default=MANIFEST)
    ap.add_argument("--fls", type=Path, action="append", default=[])
    ap.add_argument("--log", type=Path)
    ap.add_argument("--bcf", type=Path)
    ap.add_argument("--since", help="'YYYY-MM-DD HH:MM:SS' local build start")
    ap.add_argument("--log-dir", type=Path, default=LOG_DIR)
    a = ap.parse_args()
    errors: list[str] = []
    pkgs, _ = read_manifest(a.manifest)

    if a.command == "preflight":
        errors = preflight(a.manifest)
    elif a.command == "bibsources":
        errors = bib_sources(a.bcf) if a.bcf and a.bcf.is_file() else ["--bcf <file.bcf> is required"]
    elif a.command == "verify":
        if a.since:
            errors += [f"package installed during the build: {x}" for x in installs_since(a.since, a.log_dir)]
        for fls in a.fls:
            used, bad = used_packages(fls)
            errors += bad
            errors += sorted({f"used package not in manifest: {'|'.join(sorted(o))} ({f})"
                              for f, o in used.items() if not (o & set(pkgs))})
            if a.log:
                errors += listfiles_check(a.log, fls)
    elif a.command == "update-manifest":
        _, installed, _, _ = package_db()
        names = set(pkgs)
        for fls in a.fls:
            used, bad = used_packages(fls)
            errors += bad
            for owners in used.values():
                names.add(sorted(owners & installed or owners)[0])
        # Everything MiKTeX ever auto-installed on this machine stays listed (qa-infra I9).
        names |= {x.split()[2] for x in installs_since("0000", a.log_dir)}
        names |= {n for n in installed if n.startswith("biber")}
        if not errors:
            write_manifest(a.manifest, names)
            print(f"manifest written: {len(names)} packages (added {len(names - set(pkgs))})")
    elif a.command == "provision":
        _, installed, _, _ = package_db()
        missing = sorted(set(pkgs) - installed)
        record = ROOT / "evidence" / "build" / "provision.log"
        record.parent.mkdir(parents=True, exist_ok=True)
        for name in missing:
            r = subprocess.run(["miktex", "packages", "install", name], capture_output=True, text=True,
                               stdin=subprocess.DEVNULL, timeout=600)
            with record.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} explicit install {name}: exit {r.returncode}\n")
            if r.returncode:
                errors.append(f"install failed: {name}")
        print(f"provision: {len(missing)} package(s) were missing")

    for e in errors[:60]:
        print(f"FAIL tex-env: {e}")
    print(f"tex-env {a.command}: {'FAIL' if errors else 'PASS'} ({len(errors)} problem(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
