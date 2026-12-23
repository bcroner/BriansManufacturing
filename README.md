# BriansManufacturing

Standards and technologies for automated AGI manufacturing facilities at graduated price levels. Free and open source, GNU AGPL v3.0 or later.

Each price level costs 100 times the one before it and adds automated capabilities the last one lacked. The levels match [SophiesBakeries](https://github.com/bcroner/SophiesBakeries).

| Price | Facility | First new things it can make |
|---|---|---|
| **$10.0K** | Workshop in a garage or spare room | Plastic, wood, aluminum and foam parts; candy molds |
| **$1.00M** | Automated job shop and pilot kitchen | Metal parts, circuit boards, gummies, yogurt, ice cream, bars, salsa |
| **$100M** | Neighborhood facility | Packaged groceries, appliances, robots, SophiesBakeries kitchens |
| **$10.0B** | Regional complex | Cars, jets, batteries, everyday chips |
| **$1.00T** | Full-stack network | Phone and computer chips, memory, displays, jet engines, raw materials |

> **Status: specification draft, version 0.1.** Nothing here has been built. The machine job gate is working, tested software that has not yet been connected to a machine.

## Read

- [docs/SPEC.md](docs/SPEC.md): all five price levels, and the decisions still open
- [docs/TIER-10K.md](docs/TIER-10K.md): the $10.0K workshop, priced
- [docs/OPEN-MACHINES.md](docs/OPEN-MACHINES.md): open AGI-enabled printer, router, drill and foam cutter
- [docs/FOOD.md](docs/FOOD.md): packaged, chilled and frozen foods
- [docs/GUMMIES.md](docs/GUMMIES.md): Gummy Roll, Gummy Meds, Gummy Boners
- [docs/ORDERS.md](docs/ORDERS.md): ordering with NOMGR credits

## Run

Python 3, no packages needed.

```
python3 tools/tier.py                         # $10.0K budget, monthly costs, circuits
python3 tools/route.py                        # every product and the level that makes it
python3 tools/route.py phone                  # one product, step by step
python3 tools/capacity.py 50000               # food lines for a neighborhood of 50,000
python3 cell/gate.py cell/example_bracket.json
python3 -m unittest discover -s tests
```

Prices and assumptions are in `data/`. Products and processes are in `data/catalog.json`.
