"""Weighted decision matrix and weight sensitivity (author assessment, not empirical measurement).

Reads data/decision_matrix.csv: criterion,weight,<one column per alternative>, scores 1-5.
Prints the weighted scores and ranks, and writes figures/decision-results.csv.
Sensitivity (PRD 9): each weight shifted by -0.05 and +0.05 and renormalised, plus equal weights.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "decision_matrix.csv"
RESULTS = ROOT / "figures" / "decision-results.csv"
SHIFT = 0.05


def score(weights, ratings):
    """S_j = sum over criteria i of w_i * s_ij, one value per alternative j."""
    total = sum(weights.values())
    return {
        alternative: sum(weights[c] / total * ratings[c][alternative] for c in weights)
        for alternative in next(iter(ratings.values()))
    }


def ranks(scores):
    ordered = sorted(scores.values(), reverse=True)
    return {name: ordered.index(value) + 1 for name, value in scores.items()}


def load(path: Path = DATA):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    weights = {r["criterion"]: float(r["weight"]) for r in rows}
    if abs(sum(weights.values()) - 1) > 1e-9:
        raise SystemExit(f"weights sum to {sum(weights.values())}, not 1")
    ratings = {r["criterion"]: {k: float(v) for k, v in r.items() if k not in ("criterion", "weight")} for r in rows}
    if any(not 1 <= v <= 5 for row in ratings.values() for v in row.values()):
        raise SystemExit("scores must be between 1 and 5")
    return weights, ratings


def scenarios(weights):
    yield "baseline", weights
    for criterion in weights:
        for sign in (-1, 1):
            changed = dict(weights)
            changed[criterion] = max(0.0, changed[criterion] + sign * SHIFT)
            yield f"{criterion} {sign * SHIFT:+.2f}", changed
    yield "equal weights", {c: 1 / len(weights) for c in weights}


def analyse(path: Path = DATA):
    weights, ratings = load(path)
    return {name: score(w, ratings) for name, w in scenarios(weights)}


def main() -> None:
    results = analyse()
    alternatives = list(results["baseline"])
    RESULTS.parent.mkdir(exist_ok=True)
    with RESULTS.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["scenario", *[f"score {a}" for a in alternatives], *[f"rank {a}" for a in alternatives]])
        for name, scores in results.items():
            r = ranks(scores)
            writer.writerow([name, *[f"{scores[a]:.3f}" for a in alternatives], *[r[a] for a in alternatives]])
    base = ranks(results["baseline"])
    for a in sorted(alternatives, key=lambda a: base[a]):
        seen = [ranks(s)[a] for s in results.values()]
        print(f"{a}: S = {results['baseline'][a]:.2f}, rank {base[a]}, rank range {min(seen)}-{max(seen)} "
              f"over {len(results)} weight sets")


if __name__ == "__main__":
    main()
