# Longevitea

An open, reproducible research project for studying accessible leaf teas: what compounds are present, what survives a standard hot-water preparation, how nutrients and compounds may interact, and how to design testable blends.

This project is a research and decision-support dataset—not medical advice, a treatment recommendation, or proof that a tea extends lifespan. Candidate blends must be screened for toxicity, medication interactions, pregnancy/lactation concerns, contamination, and species misidentification before human use.

## Research questions

1. Which edible leaves and botanicals have strong evidence for relevant compounds?
2. What happens to those compounds during a defined hot-water protocol (80–100°C, 1–20 minutes, covered/uncovered)?
3. Which interactions are chemically plausible, experimentally observed, or only hypothesized?
4. Which blends maximize evidence-weighted coverage, accessibility, palatability, and safety margin?

## Repository layout

- `data/` — versioned CSV/JSONL data with provenance and uncertainty fields.
- `src/longevitea/` — validation and scoring utilities.
- `docs/` — protocol, schema, and research notes.
- `docs/pipeline.md` — end-to-end research, lab, modeling, and publication pipeline.
- `blog/` — long-form write-up drafts and chart specifications.
- `data/sources.csv` — literature and database provenance for starter claims.
- `data/simulation_priors.csv` — provisional, clearly marked priors for blend simulations.
- `data/preparation_temperatures.csv` — candidate-specific temperature/time starting ranges.
- `notebooks/` — exploratory analysis; generated outputs stay out of source data.

## Reproducibility

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
pytest
python -m longevitea.validate data/candidates.csv
```

## Sources used in the starter dataset

- USDA FoodData Central API Guide: https://fdc.nal.usda.gov/api-guide/
- PubChem PUG REST: https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest
- Chen et al., *Stability of Green Tea Catechins*, J. Agric. Food Chem. (1998): https://pubs.acs.org/doi/abs/10.1021/jf9706080
- See `docs/literature-review.md` for the expanded first-pass review.
- Run `PYTHONPATH=src python -m longevitea.simulate` to generate ranked candidate blends in `data/processed/simulation_ranked.csv`.

## License

CC BY 4.0 for research data and prose; MIT for code. See `LICENSE`.
