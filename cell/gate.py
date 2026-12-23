#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Job gate: the planner proposes, the gate decides.

Any planner (RZNAI_AGI, another model, a person) hands over a job. check() returns a list
of reasons to refuse it; an empty list means the job may be sent to the motion controller.
The gate knows nothing about the planner and never repairs a job. It is software: it does
not replace the hard-wired emergency stop, door switch and guards.
"""
import hashlib, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORD = re.compile(r"([A-Z])([+-]?(?:\d+\.?\d*|\.\d+))")
AXES = "XYZ"
G_OK, M_OK = {0, 1, 21, 90}, {2, 3, 5, 30}

def load():
    with open(os.path.join(HERE, "machines.json")) as f:
        return json.load(f)

def job_id(job):
    """Fingerprint of everything that affects the cut. Changing any of it needs a new approval."""
    keys = ("machine", "material", "tool", "cut", "offset_mm", "gcode")
    return hashlib.sha256(json.dumps({k: job.get(k) for k in keys}, sort_keys=True).encode()).hexdigest()

def check(job, sensors, approved, cfg=None):
    cfg = cfg or load(); no = []
    m = cfg["machines"].get(job.get("machine"))
    if not m:
        return ["unknown machine"]
    mat = job.get("material")
    if mat in cfg["refused_materials"]:
        no.append(f"{mat}: {cfg['refused_materials'][mat]}")
    elif mat not in m["materials"]:
        no.append(f"{mat}: not on this machine's list")
    for s in cfg["sensors_required"]:
        if sensors.get(s) is not True:               # missing or unknown counts as unsafe
            no.append(f"sensor {s} is not confirmed")
    if job_id(job) not in approved:
        no.append("a person has not approved this exact job")
    try:
        no += _spindle_setup(job, m) if m["kind"] == "spindle" else []
        no += _gcode(job, m, m["materials"].get(mat))
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        no.append(f"malformed job: {e!r}")
    return no

def _num(x, name):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x <= 0:
        raise ValueError(f"{name} must be a positive number")
    return x

def _spindle_setup(job, m):
    d = _num(job["tool"]["diameter_mm"], "diameter"); _num(job["tool"]["flutes"], "flutes")
    depth = _num(job["cut"]["depth_mm"], "depth"); width = _num(job["cut"]["width_mm"], "width")
    no = []
    if width > d: no.append("cut is wider than the tool")
    if depth > 2 * d: no.append("cut is deeper than twice the tool diameter")
    return no

def _gcode(job, m, mat):
    no, seen = [], set()
    pos = [0.0, 0.0, m["envelope_mm"][2]] if m["kind"] == "spindle" else [0.0, 0.0, 0.0]
    off = [float(v) for v in job["offset_mm"]]
    if len(off) != 3 or not all(map(math.isfinite, off)):
        raise ValueError("offset_mm must be three finite numbers")
    motion = feed = None; rpm = 0.0; on = False; modes = set(); ended = False
    lowest = 0.0                                      # Z reached by cutting passes so far, stock top = 0
    def bad(n, why):
        if why not in seen:                           # say each thing once, at its first line
            seen.add(why); no.append(f"line {n}: {why}")
    for n, raw in enumerate(job["gcode"].upper().splitlines(), 1):
        line = re.sub(r"\([^()]*\)|;.*", "", raw).replace(" ", "").replace("\t", "")
        if not line: continue
        if ended: bad(n, "code after program end")
        words = WORD.findall(line)
        if WORD.sub("", line): bad(n, "text the gate cannot read"); continue
        letters = [w for w, _ in words if w not in "GM"]
        if len(set(letters)) != len(letters): bad(n, "repeated word"); continue
        target, moves, axis = list(pos), [], False
        ms = []
        for w, v in words:
            x = float(v)
            if w == "G":
                if x not in G_OK: bad(n, f"G{v} is not allowed")
                elif x in (0, 1): moves.append(int(x))
                else: modes.add(int(x))
            elif w == "M":
                if x not in M_OK: bad(n, f"M{v} is not allowed")
                else: ms.append(int(x))
            elif w in AXES:
                i = AXES.index(w); target[i] = x + off[i]; axis = True
            elif w == "F": feed = x
            elif w == "S": rpm = x
            elif w != "N": bad(n, f"word {w} is not allowed")
        if len(moves) > 1 or len(ms) > 1: bad(n, "conflicting commands on one line"); continue
        if moves: motion = moves[0]
        if 3 in ms: on = True
        if on and m["kind"] == "spindle" and not m["rpm"][0] <= rpm <= m["rpm"][1]:
            bad(n, f"spindle speed {rpm:g} outside {m['rpm'][0]} to {m['rpm'][1]}")
        if axis:
            if modes != {21, 90}: bad(n, "motion before G21 and G90")
            if motion is None: bad(n, "motion without G0 or G1")
            for i, a in enumerate(AXES):
                if not 0 <= target[i] <= m["envelope_mm"][i]:
                    bad(n, f"{a} leaves the machine envelope")
            if motion == 1:
                if not feed or not 0 < feed <= m["max_feed"]: bad(n, f"feed must be above 0 and at most {m['max_feed']}")
                elif m["kind"] == "hot_wire" and on and feed < m["min_feed"]: bad(n, "too slow: the hot wire would sit and burn")
                elif m["kind"] == "spindle" and on: 
                    for why in _load(job, m, mat, feed, rpm): bad(n, why)
            if m["kind"] == "spindle":
                z0, z1 = pos[2] - off[2], target[2] - off[2]        # height above the stock top
                if min(z0, z1) < 0:
                    sideways = target[:2] != pos[:2]
                    if motion == 0 and (sideways or z1 < z0): bad(n, "rapid move inside the stock")
                    if motion == 1 and not on: bad(n, "cutting move with the spindle off")
                    if motion == 1 and z1 < lowest - job["cut"]["depth_mm"] - 1e-9: bad(n, "steps down more than the stated depth")
                    if motion == 1: lowest = min(lowest, z1)
            pos = target
        if 5 in ms: on = False
        if 2 in ms or 30 in ms:
            ended = True
            if on: bad(n, "program ends with the tool still on")
    if not ended: no.append("program has no M2 or M30 at the end")
    return no

def _load(job, m, mat, feed, rpm):
    """Chip load and spindle power at this feed, using the job's stated depth and width."""
    if not mat or rpm <= 0: return []
    no, chip, watts = [], *cutting(job, m, mat, feed, rpm)
    lo, hi = mat["chip_mm"]
    if chip > hi: no.append(f"chip {chip:.3f} mm is above {hi} mm: slow down or raise speed")
    if chip < lo: no.append(f"chip {chip:.3f} mm is below {lo} mm: the tool would rub and heat up")
    if watts > m["spindle_w"] * m["efficiency"]: no.append(f"needs {watts:.0f} W at the cutter, {m['spindle_w'] * m['efficiency']:.0f} W available")
    return no

def cutting(job, m, mat, feed, rpm):
    c = job["cut"]
    return feed / (rpm * job["tool"]["flutes"]), c["depth_mm"] * c["width_mm"] * feed / 60 * mat["j_mm3"]

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        job = json.load(f)
    print("job", job_id(job))
    cfg = load()
    # Command-line use checks the job only; sensors and approval belong to the running cell.
    reasons = check(job, {s: True for s in cfg["sensors_required"]}, {job_id(job)}, cfg)
    print("\n".join(reasons) or "job itself is acceptable; live sensors and a person's approval are still required")
    sys.exit(bool(reasons))
