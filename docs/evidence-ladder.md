# Evidence ladder and claim handling

The project uses five non-equivalent evidence tiers:

1. **Measured cup chemistry** — concentration/recovery from a defined infusion.
2. **Human intervention** — randomized or controlled human outcome, preferably using the same preparation.
3. **Human observational** — cohort association; useful for priors and hypothesis generation, not causal dosing.
4. **Animal/in-vitro/mechanistic** — useful for candidate pathways and assay selection, not a human benefit claim.
5. **Traditional or marketing claim** — context only; never a model outcome.

The 2024 tea mortality meta-analysis is a large observational benchmark, not proof that tea causes longer life. The 2025 flavonoid-diversity cohort supports testing diversity as a hypothesis, but its participants consumed whole diets, not standardized tea blends. The 2023 biological-aging trial is useful for choosing aging-related endpoints, but it studied a multi-component diet. These distinctions are recorded in `data/sources.csv` and should flow into future model weights.

The next data model upgrade should add `evidence_tier`, `preparation_match`, `outcome_domain`, `effect_estimate`, `ci_low`, `ci_high`, and `risk_of_bias` to every claim rather than collapsing evidence into one score.
