"""Validate committed fictional Project TUMAINI training data; read-only."""
import csv
import json
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1] / "tools" / "data"
def read(name):
    with (root / name).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
raw = read("post_distribution_monitoring_raw.csv")
ref = read("post_distribution_monitoring_reference.csv")
baseline = read("household_baseline.csv")
counts = Counter(row["submission_id"] for row in raw)
assert set(counts) == {row["submission_id"] for row in ref}
assert len(ref) == len(counts)
for key, n in counts.items():
    if n > 1:
        assert len({tuple(row.values()) for row in raw if row["submission_id"] == key}) == 1
by_id = {row["household_id"]: row for row in baseline}
households = {row["household_id"] for row in ref if row["received_assistance"] == "Yes"}
unmatched = households - by_id.keys()
eligible = [by_id[h] for h in households & by_id.keys() if by_id[h]["displaced_household"] in {"Yes", "No"}]
displaced = sum(row["displaced_household"] == "Yes" for row in eligible)
print(json.dumps({"raw_rows": len(raw), "unique_submissions": len(counts), "duplicate_rows": len(raw)-len(counts), "reference_rows": len(ref), "assisted_unique_households": len(households), "unmatched_assisted_households": len(unmatched), "known_displacement_denominator": len(eligible), "displaced_numerator": displaced, "displaced_pct": round(100*displaced/len(eligible), 2)}, sort_keys=True))
