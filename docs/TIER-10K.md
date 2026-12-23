# The $10.0K workshop, version 0.1

A one-room factory for plastic, wood, aluminum, foam, card, leather and silicone. It uses bought machines on day one, then builds open ones from its monthly budget.

| | |
|---|---|
| Upfront, prices found 2026-12-23, with 8% tax | **$9,938.75**: $61.25 under the ceiling |
| Upfront at list prices | $10,165.55: **$165.55 over** |
| Monthly ceiling | $3,333.33 |
| Monthly running cost, with reserve | $1,344, leaving **$1,989 to build open machines** |
| Power | Two separate 120 V, 15 A circuits |
| Space | About 10 × 12 ft, with a window. Garage or spare room, **not a room anyone sleeps in** |

Totals come from [`data/tier-10k.json`](../data/tier-10k.json) and `python3 tools/tier.py`. A laptop is assumed. Shipping and electrical work are not included.

## 1. Equipment

| Item | List | Found | Job |
|---|---|---|---|
| [Bambu Lab H2D Laser Full Combo, 10 W](https://mizumakes.com/posts/bambu-lab-extended-black-friday-prices-december-2026/) | $2,149.00 | $2,049.00 | Multi-material plastic printing; thin laser and blade cutting |
| [Shapeoko 5.1 Pro 2×2 router](https://cncrouterinfo.com/routers/shapeoko-5-pro-2x2/) | $2,980.00 | $2,980.00 | Wood, plastic and aluminum, 623 × 623 × 155 mm |
| [65 mm spindle, 1,200 W](https://toolstoday.com/carbide-3d-c3d-vfdspindlekit-65mm-vfd-spindle-kit.html) | $750.00 | $750.00 | Speed set by the program |
| [WEN 4214T drill press](https://wenproducts.com/products/wen-4214t-12-in-variable-speed-drill-press) | $309.60 | $309.60 | Holes the router cannot reach, and steel |
| [Bosch VAC090AH extractor](https://www.popularwoodworking.com/toolreviews/dust-extractor-showdown/) | $649.00 | [$539.00](https://protablesawreviews.com/best-shop-vac-for-dust-collection/) | Fine dust |
| [Sweepy Pro dust boot](https://toolstoday.com/carbide-3d.html) | $150.00 | $150.00 | Catches chips at the cutter |
| [Hot-wire foam kit](https://www.ebay.de/itm/335612693931) | $69.95 | $69.95 | Hand foam cutting until OM-F1 is built |
| **Named equipment** | **$7,057.55** | **$6,847.55** | |
| Allowances, below | $2,355.00 | $2,355.00 | Not quotes |
| Sales tax, 8% assumed | $753.00 | $736.20 | |
| **Total** | **$10,165.55** | **$9,938.75** | |

"Found" is the lowest dependable price from a web search, not a cart. Some sellers say the router includes a trim router and others say it does not, so the spindle is budgeted separately.

**Why no automatic foam cutter?** Ready-made ones start at [about $11,000](https://hotwirefoamfactory.com/search.php?mode=search&including=all&by_title=on&by_descr=on&by_sku=on&categoryid=&search_in_subcategories=on&by_fulldescr=on&by_shortdescr=on&substring=+CNC+foam+cutter), more than the whole budget. The open design targets $680 in parts, so it is the first machine to build.

<details>
<summary><b>Allowances: $2,355</b></summary>

| Item | Allowance |
|---|---|
| Two workbenches | $300 |
| End mills, drill bits, V-bits, collets | $260 |
| Cell computer, 2 cameras, smoke and current sensors | $260 |
| Food-grade platinum silicone, casting resin, small vacuum chamber | $260 |
| Router enclosure, home-built | $250 |
| Clamps, vise, spoilboard, fixture tape | $200 |
| Emergency stop and listed magnetic power switch | $150 |
| Cyclone separator | $120 |
| Starter filament, about 5 kg | $110 |
| ABC extinguisher, smoke alarm, metal chip bin | $105 |
| Hand tools | $100 |
| Exhaust fan and duct | $90 |
| Eye, ear and lung protection | $80 |
| Calipers, square, scale | $70 |
</details>

## 2. What each material can do

| Material | Machine | Limits |
|---|---|---|
| PLA, PETG, ABS, TPU, nylon | Printer | Vent ABS and nylon to a window |
| Hardwood, plywood | Router, drill | Plates up to about 24 × 24 in |
| Aluminum 6061 | Router, drill | Plates and brackets, shallow passes. Not engine parts |
| Acrylic, HDPE | Router | |
| Styrofoam and other EPS or XPS foam | Hot wire | Vent well. **Never laser it: it burns** |
| Thin wood, card, leather | Laser | Someone present the whole time |
| Silicone, casting resin | Molds | For food molds, use silicone sold as food-grade, cured fully. The printed master never touches food |
| Steel | Drill only | Milling steel starts at $1.00M |
| **PVC, magnesium, carbon fiber, MDF** | **None** | Toxic gas, metal fire, or harmful dust |

## 3. Power

| Circuit | Runs | Rule |
|---|---|---|
| **A** | Router spindle **or** drill | Never both |
| **B** | Extractor **or** printer; foam wire; cell computer | Never warm up the printer with the extractor on |

The spindle draws up to [12 A](https://toolstoday.com/carbide-3d-c3d-vfdspindlekit-65mm-vfd-spindle-kit.html), all that a 15 A circuit should carry for three hours or more. The printer is rated [1,320 W](https://forum.bambulab.com/t/h2d-preheat-power-limits/172272/31), but one owner measured [about 1,650 W for 2 to 3 minutes](https://forum.bambulab.com/t/h2d-preheat-power-limits/172272?page=4) at startup, so the plan uses the higher figure.

| Sample day | Highest load, A / B |
|---|---|
| Route 9 to 12 and 1 to 3, drill at 3:30, print overnight | 1,440 / 1,710 W: fits |
| Cut foam in the morning, drill at 2, print from 4 pm | 600 / 1,710 W: fits |
| The routing day on **one** circuit | **Overloads** |

## 4. Monthly budget

| | |
|---|---|
| Wood, aluminum, filament, foam, resin (allowance) | $900 |
| Cutters and consumables (allowance) | $120 |
| Extractor filters and bags (allowance) | $40 |
| Maintenance and repairs (allowance) | $60 |
| Electricity, 284 kWh at 18.2¢ | $52 |
| Replacement reserve | $172 |
| **Left to build open machines** | **$1,989** |

All four designs in [OPEN-MACHINES.md](OPEN-MACHINES.md) need about $5,730 in parts: roughly three months of this fund.

## 5. Safety

1. **Fire:** overnight printing only with a working smoke alarm and the printer clear of anything that burns. Laser and router never run unattended.
2. **Dust:** extractor on before the spindle starts. Keep aluminum chips in the metal bin, never in a bag of sawdust.
3. **Hands:** clamp every part. No gloves or loose sleeves near the spindle or drill.
4. **Stop button:** reachable from the door, cuts power to the router directly, and works even if the computer is frozen.
5. **Children:** door locked when the room is empty.
6. **Food:** nothing edible is made in this room. Molds leave it, get washed, and go to the kitchen.

## 6. Version 0.1 is accepted when

- [ ] A live cart with real tax and delivery is at or under $10,000.
- [ ] The two circuits are proved separate and hold both sample days.
- [ ] It makes one good part each in plastic, wood, aluminum, foam and silicone.
- [ ] The job gate refuses ten deliberately bad jobs and passes one good one on the real router.
- [ ] The foam cutter is built, with its real parts cost recorded.
