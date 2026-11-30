"""Regenerate every figure (and the cover art), or check them against figures/manifest.json.

    python scripts/charts/make_all.py           regenerate and rewrite the manifest
    python scripts/charts/make_all.py --check   fail if any figure, input, script, style or font changed
A chart whose data files do not exist yet is reported as WAITING and left out.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import bsc_style  # noqa: E402

ROOT = bsc_style.ROOT
MANIFEST = bsc_style.FIGURES / "manifest.json"
COVER = ROOT / "scripts" / "cover" / "make_cover.py"


def sha(path: Path) -> str:
    data = path.read_bytes()
    if path.suffix in (".py", ".csv", ".sty", ".tex"):
        data = data.replace(b"\r\n", b"\n")  # same hash in any checkout
    return hashlib.sha256(data).hexdigest()


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else f"miktex-font:{path.name}"


def charts():
    for script in sorted(HERE.glob("chart_*.py")):
        module = importlib.import_module(script.stem)
        for attribute in ("NAME", "PROVENANCE", "SOURCE", "INPUTS", "draw"):
            if not hasattr(module, attribute):
                raise SystemExit(f"{script.name}: missing {attribute}")
        if module.PROVENANCE not in bsc_style.PROVENANCE_VALUES:
            raise SystemExit(f"{script.name}: PROVENANCE must be one of {bsc_style.PROVENANCE_VALUES}")
        yield script, module


def entry(script: Path, module) -> dict:
    inputs = [ROOT / i for i in module.INPUTS]
    depends = [script, HERE / "bsc_style.py", *inputs, *bsc_style.FONT_FILES]
    return {"provenance": module.PROVENANCE, "source": module.SOURCE,
            "output": f"figures/{module.NAME}.pdf",
            # the palette values, not the whole bsc-colors.sty: a version bump alone does not stale a chart
            "depends": {**{rel(p): sha(p) for p in depends},
                        "palette": hashlib.sha256(json.dumps(bsc_style.C, sort_keys=True).encode()).hexdigest()}}


def main() -> int:
    check = "--check" in sys.argv
    errors, entries = [], {}
    recorded = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.is_file() else {}
    for script, module in charts():
        missing = [i for i in module.INPUTS if not (ROOT / i).is_file()]
        if missing:
            print(f"WAITING {module.NAME}: no {', '.join(missing)}")
            if module.NAME in recorded:
                errors.append(f"{module.NAME}: recorded, but its data file is gone")
            continue
        info = entry(script, module)
        target = ROOT / info["output"]
        if check:
            old = recorded.get(module.NAME)
            if not old or not target.is_file():
                errors.append(f"{module.NAME}: not generated")
            elif old["depends"] != info["depends"] or old["provenance"] != info["provenance"]:
                errors.append(f"{module.NAME}: inputs, script, style or font changed since it was generated")
            elif old["sha256"] != sha(target):
                errors.append(f"{module.NAME}: PDF differs from the manifest")
        else:
            bsc_style.apply()
            bsc_style.save(module.draw(), module.NAME)
            info["sha256"] = sha(target)
            print(f"wrote {info['output']} ({info['provenance']})")
        entries[module.NAME] = info
    errors += [f"{n}: in the manifest but no chart script makes it" for n in recorded if n not in entries and check]
    errors += [f"figures/{p.name}: PDF without a manifest entry" for p in bsc_style.FIGURES.glob("*.pdf")
               if p.stem not in entries]
    if subprocess.run([sys.executable, str(COVER), *(["--check"] if check else [])]).returncode:
        errors.append("cover art is stale or could not be written")
    if not check:
        MANIFEST.write_text(json.dumps(entries, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    for error in errors:
        print(f"FAIL figures: {error}")
    print(f"figures {'check' if check else 'build'}: {'FAIL' if errors else 'PASS'} ({len(entries)} chart(s))")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
