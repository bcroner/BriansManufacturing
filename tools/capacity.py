#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Size the food lines of a $100M neighborhood facility."""
import sys
from tier import load

def lines(d, members=None):
    m = members or d["members"]
    return {k: v * m / d["hours_per_day"] for k, v in d["kg_per_person_day"].items()}

if __name__ == "__main__":
    d = load("tier-100m.json")
    m = int(sys.argv[1]) if len(sys.argv) > 1 else d["members"]
    r = lines(d, m)
    for k, v in r.items():
        print(f"{k:28s}{v:8.0f} kg/h")
    print(f"total {sum(d['kg_per_person_day'].values()) * m / 1000:.2f} t/day for {m:,} members")
    print(f"upfront ${d['ceiling_usd'] / m:,.0f} per member; monthly ceiling ${d['monthly_usd'] / m:,.0f} per member")
    b = load("tier-1m.json")
    s = sum(x[2] for x in b["budget"])
    tax = 0.08 * s
    print(f"$1.00M tier sketch: equipment ${s:,}; tax ${tax:,.0f}; left for installation and tooling ${b['ceiling_usd'] - s - tax:,.0f}")
