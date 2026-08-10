from csv import DictReader
from pathlib import Path
import sys

REQUIRED = {"candidate_id", "common_name", "scientific_name", "plant_part", "safety_status", "source_ids"}

def validate_csv(path: str | Path, required: set[str]) -> list[str]:
    errors = []
    with Path(path).open(newline="", encoding="utf-8") as f:
        reader = DictReader(f)
        fields = set(reader.fieldnames or [])
        if not required <= fields:
            errors.append(f"missing columns: {sorted(required - fields)}")
        rows = list(reader)
    if not rows:
        errors.append("dataset has no rows")
    return errors

def validate(path: str | Path) -> list[str]:
    errors = []
    with Path(path).open(newline="", encoding="utf-8") as f:
        rows = list(DictReader(f))
    if not rows:
        errors.append("dataset has no rows")
    if rows and not REQUIRED <= set(rows[0]):
        errors.append(f"missing columns: {sorted(REQUIRED - set(rows[0]))}")
    for i, row in enumerate(rows, 2):
        for key in REQUIRED:
            if not row.get(key, "").strip():
                errors.append(f"row {i}: empty {key}")
    return errors

if __name__ == "__main__":
    problems = validate(sys.argv[1])
    for problem in problems:
        print(problem)
    raise SystemExit(bool(problems))
