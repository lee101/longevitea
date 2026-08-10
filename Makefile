test:
	PYTHONPATH=src python -m pytest

validate:
	python -m longevitea.validate data/candidates.csv
