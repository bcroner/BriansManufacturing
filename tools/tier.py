#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the $10.0K workshop: upfront budget, monthly budget, circuit loading."""
import json, math, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def load(name="tier-10k.json"):
    with open(os.path.join(ROOT, "data", name)) as f:
        return json.load(f)

def upfront(d, price="now"):
    items = sum(i[price] for i in d["items"])
    allow = sum(p for _, p, _ in d["allowances"])
    tax = (items + allow) * d["sales_tax"]
    total = items + allow + tax
    return {"named": items, "allowances": allow, "tax": tax, "total": total, "margin": d["ceiling_usd"] - total}

def kwh_day(d, runs):
    return sum(math.prod(d["loads"][a]) * (t1 - t0) for _, a, t0, t1 in runs) / 1000

def kwh_month(d):
    """Working days from the schedules, spread over the month (one idle day a week)."""
    return sum(kwh_day(d, s["runs"]) * s["weight"] for s in d["schedules"].values()) / 7 * 365 / 12

def reserve(d):
    """Straight-line replacement at list price plus tax, per month."""
    y = sum(i["list"] / i["life_y"] for i in d["items"]) + sum(p / life for _, p, life in d["allowances"])
    return y * (1 + d["sales_tax"]) / 12

def monthly(d):
    r = {**d["monthly_other"], "electricity": kwh_month(d) * d["kwh_usd"], "replacement reserve": reserve(d)}
    r["left to build open machines"] = d["ceiling_usd"] * d["monthly_fraction"] - sum(r.values())
    return r

def check_circuits(d, runs, merge=False):
    """Return (peak watts per circuit, problems). merge=True puts everything on one circuit."""
    c = d["circuit"]; cap = c["volts"] * c["amps"]; peaks, bad = {}, []
    runs = [("one" if merge else k, a, t0, t1) for k, a, t0, t1 in runs]
    for k in sorted({r[0] for r in runs}):
        mine = [r for r in runs if r[0] == k]
        for t in sorted({r[2] for r in mine}):
            on = [r for r in mine if r[2] <= t < r[3]]
            w = sum(d["loads"][r[1]][0] for r in on)
            peaks[k] = max(peaks.get(k, 0), w)
            if w > cap:
                bad.append(f"{k} at {t:g} h: {' + '.join(r[1] for r in on)} = {w} W > {cap} W")
            cont = sum(d["loads"][r[1]][0] for r in on if r[3] - r[2] >= c["continuous_hours"])
            if cont > cap * c["continuous_fraction"]:
                bad.append(f"{k} at {t:g} h: continuous {cont} W > {cap * c['continuous_fraction']:.0f} W")
    return peaks, bad

def main():
    d = load(); fail = False
    for p in ("list", "now"):
        print(f"upfront, {p:4s}", {k: round(v, 2) for k, v in upfront(d, p).items()})
    print("\nmonthly ceiling", round(d["ceiling_usd"] * d["monthly_fraction"], 2))
    for k, v in monthly(d).items():
        print(f"  {k:66s}{v:9,.2f}")
    print(f"  electricity use {kwh_month(d):.0f} kWh")
    parts = sum(v for k, v in d["open_machine_parts"].items() if k[0] != "_")
    print(f"  open machine parts {parts}: {parts / monthly(d)['left to build open machines']:.1f} months of the fund\n")
    for n, s in d["schedules"].items():
        peaks, bad = check_circuits(d, s["runs"]); fail |= bool(bad)
        one = check_circuits(d, s["runs"], True)[1]
        print(f"{n}: peaks {peaks} {'OK' if not bad else bad}; on one circuit: {len(one)} overloads")
    return int(fail or upfront(d)["margin"] < 0 or min(monthly(d).values()) < 0)

if __name__ == "__main__":
    sys.exit(main())
