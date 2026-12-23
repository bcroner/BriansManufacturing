# BriansManufacturing specification, version 0.1

**Status: draft.** The $10.0K level is worked out in [TIER-10K.md](TIER-10K.md). The others are outlines. Text marked **[proposed]** is a suggestion that needs the owner's yes or no.

## 1. Rules common to every level

| Rule | Meaning |
|---|---|
| Upfront ceiling | The level's price, including equipment, tools and sales tax |
| Monthly ceiling | One third of upfront, as in SophiesBakeries: materials, power, subscriptions, new equipment, maintenance and repairs |
| Each level adds | Every level can do everything below it, plus new automated processes |
| Open designs | Machines, software, recipes and product files are AGPL v3.0 or later |
| Planner proposes, gate decides | An AGI planner may suggest any job. A separate, simple checker and hard-wired safety switches decide whether it runs. See [OPEN-MACHINES.md](OPEN-MACHINES.md) |
| Food stays apart | Food is never made in the same room, or with the same tools, as metal, resin or sawdust |
| Payment | NOMGR credits only. See [ORDERS.md](ORDERS.md) |
| Robots | [GrabABot](https://github.com/bcroner/GrabABot) loads, unloads and moves goods. Until its hardware exists, bought arms or people do this |

## 2. The five levels

| Level | Upfront | Monthly | New automated capabilities |
|---|---|---|---|
| 1 | $10.0K | $3,333 | 3D printing in plastic; routing wood, plastic and aluminum plate; drilling; foam cutting; thin laser cutting; silicone molds |
| 2 | $1.00M | $333,333 | Machining and 3D printing metal; sheet metal; welding; injection molding; circuit-board assembly; pilot food production |
| 3 | $100M | $33.3M | Continuous food lines and retail packing; appliances; furniture; battery packs; phone, computer and robot assembly |
| 4 | $10.0B | $3.33B | Car bodies and engines; battery cells; large composites; aircraft assembly; mature-node chips |
| 5 | $1.00T | $333B | Leading-edge chips; memory; displays; jet engines; metals, silicon, glass and polymers |

### Which level makes what

"Finished at" is where the last step happens and where you would collect it. "Every step at" is the first level that needs no outside parts beyond raw materials and stock.

| Order | Finished at | Every step at |
|---|---|---|
| Shelf, aluminum bracket, candy mold, foam insert | $10.0K | $10.0K |
| Metal parts, Gummy Roll, bars, yogurt, ice cream, salsa, hot sauce | $1.00M | $1.00M |
| Chips, crackers, cereals, filled cakes, guacamole | $100M | $100M |
| **SophiesBakeries $10.0K kitchen package** | $100M | $100M |
| BriansManufacturing $10.0K workshop package | $100M | $100M |
| **BriansBonerCores phone or computer** | $100M | **$1.00T** |
| GrabABot robot | $100M | $1.00T |
| **BriansElectricCars** | $10.0B | $10.0B |
| **BriansPrivateJets** | $10.0B | $1.00T |

The two $10.0K packages still include bought brand-name items and small chips at first. `python3 tools/route.py` prints the full list. A neighborhood facility can therefore hand you a phone, but its main chips come from a $1.00T network, or are bought until one exists.

## 3. Level 1: $10.0K, the workshop

One room, one person, two household circuits. It makes parts, fixtures, furniture and molds, and it builds the open machines that replace its bought ones. Full detail: [TIER-10K.md](TIER-10K.md).

**The bedroom kitchen is a separate $10.0K package.** SophiesBakeries' $10.0K kitchen contains the equipment to run a Sophies Bakeries location in a bedroom. It can be ordered as a product, but it cannot share a room with this workshop: one makes dust, fumes and metal chips, and the other makes food. Both together cost $20.0K.

## 4. Level 2: $1.00M, automated job shop and pilot kitchen

Two separate rooms under one roof: a robot-tended machine shop, and a small food plant for batches of a few hundred to a few thousand packs.

| Budget sketch | |
|---|---|
| Metal: two machining centers at [$71.0K each](https://originalpricing.com/cnc-machine-prices/), rotary table, lathe, laser cutter, press brake, metal printer | $411,990 |
| Plastics and electronics: nylon printer, molding machine, board assembly | $125,000 |
| Robot arms, welding, guarding, measuring | $140,000 |
| Food: gummy line at the low end of [$78.5K to $330K](https://www.alibaba.com/product-introduction/TG-Machine-fully-automatic-starchless-candy_1601157257052.html), pasteurizer, culture tank, freezer, kettle, bar former, oven, wrapper | $163,500 |
| Sales tax at 8% | $67,239 |
| Left for installation and tooling | $92,271 |

Only the machining centers and gummy line use published prices; the rest are allowances in [`data/tier-1m.json`](../data/tier-1m.json). **The building is not included.** A 5-axis mill comes out of the monthly budget.

## 5. Level 3: $100M, the neighborhood facility

The automated grocery and goods plant: order by phone, collect at a counter or have it delivered.

- **Food hall:** extrusion, sheet-and-bake, frying, filled cakes, gummies, dairy and frozen, sauces, bars, retail packing. See [FOOD.md](FOOD.md).
- **Goods hall:** the whole $1.00M shop, larger molding, furniture, appliances, circuit boards, battery packs, device and robot assembly.
- **Kit hall:** SophiesBakeries $10.0K kitchens and BriansManufacturing $10.0K workshops, packed and tested. Named items such as knives and pans are bought in at first.
- **Counter:** pickup lockers, cold storage, recalls desk, age-checked window.

**It has to be many small lines, not a few big ones.** Industry spends about this much on one or two products: King's Hawaiian put [$54M into a single added line](https://www.foodprocessing.com/business-of-food-beverage/plant-expansion/news/55304000/kings-hawaiian-announces-54-million-expansion-in-oakwood-georgia), and Frito-Lay [$200M into two lines and a warehouse](https://www.bakingbusiness.com/articles/51375-frito-lay-investing-200-million-to-expand-snack-facility).

Small is enough. If 50,000 members each take 225 g a day across ten categories, each line needs only 47 to 125 kg an hour over 16 hours. That is pilot scale: a small gummy depositor already does [54 kg an hour](https://www.bakerperkins.com/bread/?p=872), and a large one [1,400](https://www.foodengineeringmag.com/articles/98597-servoform-hard-candy-depositors?v=preview).

**The monthly ceiling needs members.** Spread over 50,000 people, $100M is $2,000 each upfront, and the full monthly ceiling is $667 each per month. Snacks alone cannot carry that. Either the facility spends far below its ceiling, or it makes most of a household's goods.

## 6. Level 4: $10.0B, the regional complex

| Part | Budget sketch | Comparison |
|---|---|---|
| Vehicle plant for BriansElectricCars | $3B | Honda's planned Ohio hybrid plant: [$3B, 240,000 vehicles a year](https://global.honda/en/newsroom/news/2026/c261110beng.html) |
| Mature-node chip fab | $4B | GlobalFoundries Singapore: [$4B for 450,000 wafers a year](https://tomshardware.com/tech-industry/semiconductors/the-trailing-edge-foundry-roadmap-examined) |
| Aircraft assembly, composites, battery cells, chip packaging | $3B | Not yet compared |

- **Chips here** run motors, power supplies, sensors and appliances. They are not the BriansBonerCores dies.
- **Jets:** BPJ-1 is a concept design. No customer flies until the FAA certifies both the aircraft and the factory. The Dark Matter Vectoring Engine is unproven, so this level plans around the two-turbofan BPJ-1.
- **Cars:** every design must pass crash, emissions and safety rules before sale.

## 7. Level 5: $1.00T, the full-stack network

Several sites acting as one factory, from ore and sand to finished phones.

- **Chips:** a 2 nm-class fab with 50,000 wafer starts a month costs [about $28B](https://www.tomshardware.com/tech-industry/firm-predicts-it-will-cost-dollar28-billion-to-build-a-2nm-fab-and-dollar30000-per-wafer-a-50-percent-increase-in-chipmaking-costs-as-complexity-rises). That is nearly three times the whole $10.0B level and under 3% of this one. Memory and flash need fabs of their own.
- **Materials:** steel, aluminum, silicon wafers, glass, polymers, battery materials.
- **Also:** displays, jet engines, and the machines that make the other four levels.
- **Real limits:** some chipmaking tools come from very few suppliers, so money alone will not build this quickly.

## 8. Names and copies

The brands used as reference points are taste and texture targets only. Products carry their own names, packaging and artwork, and recipes are developed from scratch. A few food shapes and package looks are also protected, so each product gets a trademark check before sale. No reference company is connected with this project.

## 9. Decisions needed

1. **Is the building included** in the $1.00M and $100M prices, or separate?
2. **Do wages, insurance and rent** count against the monthly ceiling?
3. **Which neighborhood size:** 50,000 members per $100M facility **[proposed]**?
4. **First level 2 product:** Gummy Roll **[proposed]**, since it uses one line and no special license beyond food.
5. **Who supplies ordinary dollars** for outside parts and materials while customers pay in NOMGR credits? See [ORDERS.md](ORDERS.md).

## 10. Road to version 0.2

1. Buy and test the $10.0K workshop.
2. Build the foam cutter, the first open machine, and run it through the job gate.
3. Make a Gummy Roll test batch in a licensed shared kitchen.
4. Get real quotes for the $1.00M list.
5. Draw a floor plan for the $100M facility.
