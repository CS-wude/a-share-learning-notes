"""Synthetic teaching experiment. No market data and no investment signals."""
import csv
from pathlib import Path
from statistics import mean

def summarize(rows, cost):
    if not rows or cost < 0:
        raise ValueError("Nonempty sample and nonnegative cost required")
    filled = [float(r["gross_return"]) for r in rows if r["filled"] == "1"]
    return {"candidates": len(rows), "promotion_rate": mean(int(r["promoted"]) for r in rows), "fill_rate": len(filled)/len(rows), "mean_net_per_fill": mean(filled)-cost if filled else None}

if __name__ == "__main__":
    with Path(__file__).with_name("synthetic_candidates.csv").open() as f:
        rows = list(csv.DictReader(f))
    base = summarize(rows, .004)
    stress = summarize(rows, .008)
    assert base["promotion_rate"] == .4
    assert abs(base["mean_net_per_fill"] - (-.1/3-.004)) < 1e-12
    assert stress["mean_net_per_fill"] < base["mean_net_per_fill"]
    assert summarize([dict(candidate="X", promoted="1", filled="0", gross_return="")], .004)["mean_net_per_fill"] is None
    print("SYNTHETIC DATA ONLY; equal notional per fill, not portfolio return")
    print(base)
    print("Higher-cost scenario:", stress)
