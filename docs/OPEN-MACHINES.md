# Open AGI-enabled machines, version 0.1

Free designs for a 3D printer, router, drill cell and foam cutter that take jobs from an AGI planner. License: GNU AGPL v3.0 or later, for software, drawings and documents.

**Status:** these are design targets, not drawings yet. The job gate in [`cell/`](../cell) is written and tested in software, but not connected to a machine.

## 1. How a job runs

```
order -> PLANNER -> job file -> GATE -> motion controller -> machine
         RZNAI_AGI,             simple     grblHAL or          |
         another model,         rules,     Klipper             |
         or a person            no AI         ^                |
                                  ^           |                |
                                  +-- sensors, cameras <-------+

HARD-WIRED: stop button + door switch -> cut power to spindle, wire and motors
```

- **The planner** picks the material, tool, path and order of work. It can be as clever as it likes.
- **The gate** is short, fixed code. It never repairs a job. It says yes, or lists every reason for no.
- **The hard-wired stop** works if the planner, gate and computer have all failed.
- **People** approve each new job once. Changing anything in the job, even one coordinate, cancels the approval.

## 2. What the gate refuses

| Check | Example |
|---|---|
| Material not on the machine's list | Titanium, or anything unknown |
| Dangerous material | PVC, magnesium, carbon fiber |
| Leaving the machine's travel | X past 610 mm |
| Cutting with the spindle off, or rapid moves inside the stock | |
| Pass deeper than stated, chip too thick or thin, not enough spindle power | |
| Any command it does not know | Arcs, tool changes, variables, relative moves |
| Any safety sensor not reporting "yes" | A missing sensor counts as unsafe |
| No approval for this exact job | |

**What it does not check:** clamps, whether the right stock is loaded, tool length, or whether the zero point was set correctly. The approving person checks those. Its cutting limits are starting assumptions to be replaced by measurements. The printer and drill are not covered yet.

## 3. The four machines

| | **OM-F1** foam cutter | **OM-D1** drill cell | **OM-P1** printer | **OM-R1** router cell |
|---|---|---|---|---|
| Works on | EPS, XPS | Wood, plastic, aluminum, mild steel | Plastics up to 300°C | Wood, plastic, aluminum |
| Travel | 600 × 400 mm, 1,200 mm wire | 400 × 300 × 80 mm | 350 × 350 × 350 mm | 610 × 610 × 100 mm |
| Motion | 4 motors, two independent ends | Moving table, screw-driven quill | Belt-driven, enclosed and heated | Ball screws, rigid gantry |
| Tool | Hot wire, low-voltage isolated supply | 500 W spindle, depth and breakthrough sensing | One hardened nozzle, load cell | 1,200 W spindle, tool-length probe |
| Automation | Block feeder | Bit rack, part tray | Removable plate, part ejection | Fixture plates, robot-ready door |
| Parts target | $680 | $750 | $1,100 | $3,200 |
| Built with | Printed and routed parts | OM-F1's controller design | Routed plates | Everything before it |

**Build order: F1, D1, P1, R1.** The foam cutter comes first because cutting forces are tiny and a mistake wastes foam rather than breaking a spindle. All four share one controller, one safety circuit and one job format, so each build tests the next.

Commercial parts stay commercial where safety depends on them: power supplies, spindles, stop buttons, contactors.

## 4. Growing up the levels

| Level | Same architecture, new machines |
|---|---|
| $1.00M | Gate talks to industrial mills and robot arms; measuring machine checks parts automatically |
| $100M | One scheduler for all lines; food lines get their own gate, for temperature, pH, metal detection and allergens |
| $10.0B and up | Each plant keeps its own gate. No planner can approve its own work |

## 5. What each finished design must include

Editable CAD and STEP files, drawings with tolerances, parts list with two suppliers per part, wiring diagram, firmware settings, assembly guide, risk assessment, and a test report from a machine someone actually built.
