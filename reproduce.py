"""Offline arithmetic for the printed tables. Python 3.9 or later."""

import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def panels():
    for row in rows("panels.csv"):
        label = row.pop("panel")
        x = {key: Decimal(value) for key, value in row.items()}
        difference = x["hsa"] - x["al"]
        for center, lo, hi in (("reported", "lower95", "upper95"),
                               ("common", "common_lower95", "common_upper95")):
            if not x[lo] <= x[center] <= x[hi]:
                raise ValueError(f"{label}: interval inconsistent with point estimate")
        if abs(difference - x["reported"]) > Decimal("0.01"):
            raise ValueError(f"{label}: check printed precision")
        yield label, difference, x


def totals(records):
    """Combine disjoint rows within a table, never across the two tables."""
    sums = {}
    for table, count in (("S5", 3), ("S7", 4)):
        part = [r for r in records if r["table"] == table]
        if sorted(int(r["row"]) for r in part) != list(range(1, count + 1)):
            raise ValueError(f"{table}: missing or repeated row")
        sums[table] = tuple(sum(int(r[k]) for r in part)
                            for k in ("screens", "al", "hsa"))
    if len(records) != 7 or sums["S5"] != sums["S7"]:
        raise ValueError("Partitions disagree or contain unexpected rows")
    return sums["S5"]


def main():
    print("Table 1 | HSA minus AL | hits per 1,000 allocated slots")
    for label, diff, x in panels():
        print(f"{label}: printed subtraction {diff:+.2f}, "
              f"reported {x['reported']:+.2f} [{x['lower95']}, {x['upper95']}], "
              f"common count {x['common']:+.2f} "
              f"[{x['common_lower95']}, {x['common_upper95']}]")
    n, al, hsa = totals(rows("totals.csv"))
    print(f"S5 and S7 agree | {n} screens | {hsa:,} - {al:,} = {hsa-al:+,} "
          f"({(hsa-al)/n:+.2f} per 1,000 allocated slots)")


if __name__ == "__main__":
    main()
