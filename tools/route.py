#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Where can a product be made?   route.py            list every product
                                  route.py phone      show each step of one product"""
import sys
from tier import load

HELD = {"drug", "cannabis"}          # listed for planning, refused by the router in v0.1

def route(cat, pid):
    p = cat["products"][pid]
    steps = [(s, cat["processes"][s]["name"], cat["processes"][s]["tier"]) for s in p["steps"]]
    return {"finish": cat["processes"][p["final"]]["tier"],     # tier where the last step happens
            "full": max(t for _, _, t in steps),                # tier that can do every step itself
            "steps": steps, "gate": p.get("gate"), "held": p.get("gate") in HELD}

def main():
    cat = load("catalog.json"); price = lambda t: cat["tiers"][str(t)]["price"]
    if len(sys.argv) > 1:
        r = route(cat, sys.argv[1]); print(cat["products"][sys.argv[1]]["name"])
        for _, n, t in r["steps"]:
            print(f"  {price(t):7s} {n}")
        print(f"  finished at {price(r['finish'])}; every step in-house at {price(r['full'])}")
        if r["gate"]:
            print("  " + cat["gates"][r["gate"]])
        return
    group = None
    for pid, p in cat["products"].items():
        if p["group"] != group:
            group = p["group"]; print(f"\n{group.upper():58s} finished  all steps")
        r = route(cat, pid)
        print(f"  {pid:15s}{p['name']:41s} {price(r['finish']):9s} {price(r['full']):8s}{' HELD' if r['held'] else ''}")

if __name__ == "__main__":
    main()
