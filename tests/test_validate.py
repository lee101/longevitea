from longevitea.validate import validate

def test_candidates_are_provenanced():
    assert validate("data/candidates.csv") == []
