import pytest

from longevitea.simulate import load_priors, simulate


def test_simulation_is_reproducible_and_excludes_ginkgo():
    priors = load_priors("data/simulation_priors.csv")
    first = simulate(priors, draws=50, seed=11)
    second = simulate(priors, draws=50, seed=11)
    assert first == second
    assert all("ginkgo_biloba" not in row["blend"] for row in first)


def test_scores_are_ranked():
    rows = simulate(load_priors("data/simulation_priors.csv"), draws=100, seed=3)
    assert rows[0]["score"] >= rows[-1]["score"]


def test_diversity_constrained_run_has_unique_multicomponent_blends():
    rows = simulate(load_priors("data/simulation_priors.csv"), draws=200, seed=4, min_ingredients=2, min_groups=2)
    assert rows
    assert all(row["ingredients"] >= 2 for row in rows)
    assert all(row["groups"] >= 2 for row in rows)
    assert len({row["blend"] for row in rows}) == len(rows)


def test_impossible_constraints_fail_loudly():
    priors = load_priors("data/simulation_priors.csv")
    with pytest.raises(ValueError):
        simulate(priors, min_ingredients=99)
