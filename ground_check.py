"""Recompute the thinking-vs-default numbers quoted from Table 2 of
"Time to Ground: Can GUI Grounding Match Human Efficiency?" (arXiv:2611.41659).

Inputs are the paper's published ScreenSpot-Efficiency numbers, copied by hand
into data/table2_screenspot_efficiency.csv. Nothing here runs a model.
"""
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "table2_screenspot_efficiency.csv"


def load(path=DATA):
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            key = (r["family"], r["model"], r["mode"])
            rows[key] = {k: float(r[k]) for k in ("acc_s", "acc", "time_s", "h_gate")}
    return rows


def pair_deltas(rows):
    """Default -> thinking change for every pair present in the data."""
    out = []
    for (fam, size, mode), thinking in rows.items():
        if mode != "thinking":
            continue
        base = rows[(fam, size, "default")]
        out.append({
            "name": f"{fam} {size}",
            "acc_s": round(thinking["acc_s"] - base["acc_s"], 1),
            "acc": round(thinking["acc"] - base["acc"], 1),
            "latency_x": round(thinking["time_s"] / base["time_s"], 1),
            "h_gate": round(thinking["h_gate"] - base["h_gate"], 1),
        })
    return out


def main():
    rows = load()
    base = rows[("Qwen3.5", "9B", "default")]
    think = rows[("Qwen3.5", "9B", "thinking")]
    print("Time to Ground (arXiv 2611.41659)")
    print("Table 2, ScreenSpot-Efficiency")
    print("source: paper's numbers, no model run\n")
    print(f"{'Qwen3.5-9B':<14}{'acc-S':>7}{'acc':>7}{'time':>9}")
    print(f"{'  default':<14}{base['acc_s']:>7.1f}{base['acc']:>7.1f}{base['time_s']:>8.2f}s")
    print(f"{'  thinking':<14}{think['acc_s']:>7.1f}{think['acc']:>7.1f}{think['time_s']:>8.2f}s\n")
    d = {p["name"]: p for p in pair_deltas(rows)}["Qwen3.5 9B"]
    print(f"latency      x{d['latency_x']}")
    print(f"find button  {d['acc_s']:+.1f} pts  (acc-S)")
    print(f"on time      {d['acc']:+.1f} pts  (acc, time-valid)")
    drops = [p["h_gate"] for p in pair_deltas(rows)]
    print(f"H-GATE       {max(drops):+.1f} to {min(drops):+.1f} pts across {len(drops)} pairs")


if __name__ == "__main__":
    main()
