"""Assumption-led blend simulation; outputs are not efficacy predictions."""
from __future__ import annotations

import csv
import random
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Prior:
    candidate_id: str
    diversity_group: str
    polyphenol_coverage: float
    compound_diversity: float
    accessibility_score: float
    uncertainty: float
    iron_interaction_risk: float
    caffeine_mg_per_g: float
    safety_penalty: float


def load_priors(path: str | Path) -> list[Prior]:
    with Path(path).open(newline="", encoding="utf-8") as f:
        numeric = {"polyphenol_coverage", "compound_diversity", "accessibility_score", "uncertainty",
                   "iron_interaction_risk", "caffeine_mg_per_g", "safety_penalty"}
        return [Prior(**{k: (float(v) if k in numeric else v) for k, v in row.items()}) for row in csv.DictReader(f)]


def simulate(priors: list[Prior], draws: int = 2000, seed: int = 7, min_ingredients: int = 1, min_groups: int = 1) -> list[dict[str, float | str]]:
    """Sample 1–3 ingredient blends and rank a conservative research objective.

    Priors are placeholders until infusion measurements replace them. The score
    rewards coverage/diversity/accessibility and penalizes uncertainty, caffeine,
    iron-interaction risk, and safety flags.
    """
    if not priors:
        raise ValueError("at least one prior is required")
    if draws <= 0 or min_ingredients < 1 or min_groups < 1:
        raise ValueError("draws, min_ingredients, and min_groups must be positive")
    eligible = [p for p in priors if p.safety_penalty < 0.5]
    if len(eligible) < min_ingredients or len({p.diversity_group for p in eligible}) < min_groups:
        raise ValueError("constraints cannot be satisfied by eligible priors")
    rng = random.Random(seed)
    results = []
    for _ in range(draws):
        chosen = rng.sample(eligible, rng.randint(min_ingredients, min(3, len(eligible))))
        if len({p.diversity_group for p in chosen}) < min_groups:
            continue
        chosen.sort(key=lambda p: p.candidate_id)
        weights = [rng.uniform(0.2, 1.0) for _ in chosen]
        total = sum(weights)
        weights = [w / total for w in weights]
        def avg(field: str) -> float:
            return sum(w * getattr(p, field) for p, w in zip(chosen, weights))
        coverage = 1 - __import__("math").prod(1 - w * p.polyphenol_coverage for p, w in zip(chosen, weights))
        groups = len({p.diversity_group for p in chosen})
        diversity = min(1.0, avg("compound_diversity") + 0.08 * (groups - 1))
        score = (0.40 * coverage + 0.25 * diversity + 0.20 * avg("accessibility_score")
                 - 0.10 * avg("uncertainty") - 0.03 * avg("iron_interaction_risk")
                 - 0.02 * avg("safety_penalty") - 0.0005 * avg("caffeine_mg_per_g"))
        results.append({"blend": "+".join(p.candidate_id for p in chosen), "ingredients": len(chosen), "groups": groups,
                       "score": round(score, 5), "coverage": round(coverage, 5),
                       "uncertainty": round(avg("uncertainty"), 5), "caffeine_mg_per_g": round(avg("caffeine_mg_per_g"), 3)})
    # Sampling can generate the same blend repeatedly; keep the best draw for
    # each composition so the exported ranking is a composition ranking.
    unique = {}
    for row in results:
        unique[row["blend"]] = max(unique.get(row["blend"], row), row, key=lambda x: float(x["score"]))
    return sorted(unique.values(), key=lambda x: float(x["score"]), reverse=True)


def write_results(results: list[dict], path: str | Path, limit: int = 25) -> None:
    rows = results[:limit]
    if not rows:
        raise ValueError("cannot write an empty simulation result")
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    priors = load_priors(root / "data/simulation_priors.csv")
    ranked = simulate(priors)
    write_results(ranked, root / "data/processed/simulation_ranked.csv")
    diverse = simulate(priors, min_ingredients=2, min_groups=2)
    write_results(diverse, root / "data/processed/simulation_diverse_ranked.csv")
    print("baseline ranking")
    for row in ranked[:5]:
        print(row["blend"], row["score"])
    print("diversity-constrained ranking")
    for row in diverse[:10]:
        print(row["blend"], row["score"])
