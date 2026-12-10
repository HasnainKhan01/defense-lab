from scripts.app_detections import load, brute_force, spraying

def test_attack_fires():
    ev = load("tests/app_attack.jsonl")
    assert len(brute_force(ev)) >= 1
    assert len(spraying(ev)) >= 1

def test_normal_is_quiet():
    ev = load("tests/app_normal.jsonl")
    assert brute_force(ev) == []
    assert spraying(ev) == []