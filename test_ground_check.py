from ground_check import load, pair_deltas


def test_numbers_quoted_in_the_paper_text():
    deltas = {p["name"]: p for p in pair_deltas(load())}
    q = deltas["Qwen3.5 9B"]
    assert q["acc_s"] == 5.9      # 28.6% -> 34.5%
    assert q["acc"] == -1.5       # 21.7% -> 20.2%
    assert q["latency_x"] == 72.8  # 0.74s -> 53.90s
    assert q["h_gate"] == -25.0


def test_h_gate_drop_range_matches_paper():
    drops = sorted(p["h_gate"] for p in pair_deltas(load()))
    assert drops[0] == -25.0 and drops[-1] == -7.7  # "7.7 to 25.0 points"
