# SPDX-License-Identifier: AGPL-3.0-or-later
import copy, json, os, sys, unittest
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(R, "tools"), os.path.join(R, "cell")]
import capacity, gate, route, tier

class Workshop(unittest.TestCase):
    d = tier.load()
    def test_budget(self):
        self.assertGreaterEqual(tier.upfront(self.d)["margin"], 0)
        self.assertGreater(tier.monthly(self.d)["left to build open machines"], 0)
    def test_two_circuits_hold(self):
        for s in self.d["schedules"].values():
            self.assertEqual(tier.check_circuits(self.d, s["runs"])[1], [])
    def test_one_circuit_fails_on_routing_day(self):
        self.assertTrue(tier.check_circuits(self.d, self.d["schedules"]["routing day, printing overnight"]["runs"], True)[1])
    def test_million_sketch_leaves_room(self):
        b = tier.load("tier-1m.json")
        self.assertLess(1.08 * sum(x[2] for x in b["budget"]), b["ceiling_usd"])

class Catalog(unittest.TestCase):
    c = tier.load("catalog.json")
    def test_every_product_routes(self):
        for p, v in self.c["products"].items():
            r = route.route(self.c, p)
            self.assertLessEqual(r["finish"], r["full"]); self.assertEqual(v["final"], v["steps"][-1])
            if r["gate"]: self.assertIn(r["gate"], self.c["gates"])
    def test_every_process_is_used(self):
        used = {s for p in self.c["products"].values() for s in p["steps"]}
        spare = set(self.c["processes"]) - used
        self.assertLessEqual(spare, {"laser_thin", "weld", "print_metal", "powder_nylon", "furniture", "materials"})
    def test_every_tier_adds_something(self):
        self.assertEqual({p["tier"] for p in self.c["processes"].values()}, {1, 2, 3, 4, 5})
    def test_drugs_and_cannabis_are_held(self):
        for p in ("gummy_drug", "gummy_cannabis"): self.assertTrue(route.route(self.c, p)["held"])

class Gate(unittest.TestCase):
    cfg = gate.load(); ok = {s: True for s in cfg["sensors_required"]}
    with open(os.path.join(R, "cell", "example_bracket.json")) as f: base = json.load(f)
    def run_job(self, sensors=None, approve=True, **ch):
        j = {**copy.deepcopy(self.base), **ch}
        return gate.check(j, self.ok if sensors is None else sensors, {gate.job_id(j)} if approve else set())
    def refused(self, text, **k):
        got = self.run_job(**k); self.assertTrue(any(text in g for g in got), got)
    def g(self, old, new): return self.base["gcode"].replace(old, new)
    def test_good_job(self): self.assertEqual(self.run_job(), [])
    def test_no_approval(self): self.refused("not approved", approve=False)
    def test_edit_voids_approval(self):
        j = copy.deepcopy(self.base); a = {gate.job_id(j)}; j["gcode"] = self.g("X80", "X81")
        self.assertIn("a person has not approved this exact job", gate.check(j, self.ok, a))
    def test_each_sensor(self):
        for s in self.ok:
            self.refused(s, sensors={k: v for k, v in self.ok.items() if k != s})
            self.refused(s, sensors={**self.ok, s: "true"})
    def test_materials(self):
        self.refused("burn", material="magnesium"); self.refused("not on this", material="titanium")
    def test_envelope(self): self.refused("X leaves", gcode=self.g("X80", "X800")); self.refused("Z leaves", gcode=self.g("Z-0.5", "Z-50"))
    def test_spindle_off(self): self.refused("spindle off", gcode=self.g("S18000 M3\n", ""))
    def test_rapid_in_stock(self): self.refused("rapid move", gcode=self.g("G1 X80 F540", "G0 X80"))
    def test_rapid_plunge(self): self.refused("rapid move", gcode=self.g("G1 Z-0.5 F360", "G0 Z-0.5"))
    def test_too_deep(self): self.refused("steps down", gcode=self.g("Z-0.5", "Z-3"))
    def test_feed(self): self.refused("above 0.05", gcode=self.g("F540", "F3000")); self.refused("feed must", gcode=self.g("F540", "F99999"))
    def test_power(self): self.refused("W available", material="hardwood", tool={"diameter_mm": 12, "flutes": 2}, cut={"depth_mm": 24, "width_mm": 12}, gcode=self.g("F540", "F5000"))
    def test_unknown_code(self): self.refused("G2 is not", gcode=self.g("G1 Y40", "G2 Y40")); self.refused("M6", gcode=self.g("M5", "M6\nM5"))
    def test_unreadable(self): self.refused("cannot read", gcode=self.g("X80", "X80 #1=2")); self.refused("cannot read", gcode=self.g("X80", "XNAN"))
    def test_relative_mode(self): self.refused("G91", gcode=self.g("G90", "G91"))
    def test_left_running(self): self.refused("still on", gcode=self.g("M5\n", ""))
    def test_malformed(self):
        self.refused("malformed", tool={}); self.refused("malformed", offset_mm=[0, 0, float("nan")]); self.refused("malformed", gcode=None)
    def test_foam_burn(self):
        j = dict(machine="OM-F1", material="EPS foam", offset_mm=[0, 0, 0])
        self.assertEqual(self.run_job(gcode="G21 G90\nM3\nG1 X100 F300\nM5\nM2", **j), [])
        self.refused("burn", gcode="G21 G90\nM3\nG1 X100 F10\nM5\nM2", **j)

class Capacity(unittest.TestCase):
    def test_total(self):
        d = tier.load("tier-100m.json")
        self.assertAlmostEqual(sum(capacity.lines(d).values()) * 16, 11250)

if __name__ == "__main__":
    unittest.main()
