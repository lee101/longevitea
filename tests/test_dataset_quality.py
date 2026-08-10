import csv
from pathlib import Path

from longevitea.validate import validate, validate_csv

ROOT = Path(__file__).parents[1]


def test_candidate_registry_is_valid():
    assert validate(ROOT / "data/candidates.csv") == []


def test_temperature_rows_reference_known_candidates():
    with (ROOT / "data/candidates.csv").open(newline="", encoding="utf-8") as f:
        candidates = {row["candidate_id"] for row in csv.DictReader(f)}
    with (ROOT / "data/preparation_temperatures.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows
    assert {row["candidate_id"] for row in rows} <= candidates
    assert all(row["source_ids"].strip() for row in rows)


def test_sources_have_provenance_columns():
    required = {"source_id", "citation", "year", "doi_or_url", "evidence_level", "limitations"}
    assert validate_csv(ROOT / "data/sources.csv", required) == []
