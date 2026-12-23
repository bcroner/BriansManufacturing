# Packaged foods, version 0.1

Open designs for the snack, bakery, cereal, chilled and frozen foods people already buy, made close to where they are eaten.

The reference products describe the target taste and texture. Working names are plain descriptions **[proposed]**; final names, packs and recipes must be the project's own.

## 1. Where food is made

| Level | Food it can make |
|---|---|
| SophiesBakeries $10.0K kitchen | Home batches: yogurt, granola bars, crackers, pretzels, cookies, cakes, fresh salsa and guacamole |
| $1.00M pilot kitchen | Packed gummies, yogurt, ice cream, bars, salsa, hot sauce, batch-baked goods |
| $100M neighborhood facility | Everything below, retail-packed |

## 2. Lines and products

Ten lines cover the whole list. Most products are a new recipe, cutter or die on a shared line, not a new factory.

| Line | How it works | Working name | Reference |
|---|---|---|---|
| **Extruder** | Cook dough under pressure; it expands at the die | Cheese curl, puffed | Cheetos Puffs |
| | Form, then fry or bake | Cheese curl, crunchy | Cheetos |
| | Ring, shape and ball dies, then toast | Toasted oat ring | Cheerios |
| | Shapes plus dried marshmallow bits | Oat shapes with marshmallow | Lucky Charms |
| | Cocoa coating | Cocoa corn puff | Cocoa Puffs |
| **Sheet and bake** | Roll thin, cut, tunnel oven, season | Cheese square | Cheez-It |
| | | Thin sweet wheat cracker | Wheat Thins |
| **Shredded wheat** | Cook whole wheat, rest, shred, layer, bake | Woven wheat cracker | Triscuit |
| **Pretzel and batch bake** | Shape, alkaline dip, salt, bake, dry | Hard pretzel | Snyder's |
| | Bake loaves, crumble, bake again | Crunchy wheat and barley nuggets | Grape-Nuts |
| **Corn (masa)** | Cook corn with lime, mill, sheet, toast, fry, season | Nacho tortilla chip | Doritos |
| | Extrude corn dough strips, fry | Corn strip chip | Fritos |
| **Potato** | Slice flat or ridged, rinse, fry | Potato chip, plain and ridged | Lay's, Ruffles |
| | Fry slowly in batches | Kettle chip | Miss Vickie's |
| **Filled cake** | Bake sponge fingers, inject cream, wrap | Cream-filled golden cake | Twinkies |
| **Bars** | Bind, press, bake or chill, cut | Crunchy granola bar | Nature Valley |
| | | Protein and energy bar | PowerBar |
| | Wrap dough around filling, bake, cut | Fruit-filled cereal bar | Nutri-Grain |
| **Dairy and frozen** | Pasteurize, culture in the cup or tank, chill | Yogurt | |
| | Pasteurize, age, churn, harden | Ice cream | |
| **Sauces and dips** | Cook, acidify, hot-fill | Salsa; green jalapeño sauce | Tabasco green |
| | Mash, pack, then high pressure with no heat | Guacamole | |

Gummies have their own line and document: [GUMMIES.md](GUMMIES.md).

## 3. Size for 50,000 members

| Category | Assumed per person per day | Line rate, 16 h a day |
|---|---|---|
| Yogurt | 40 g | 125 kg/h |
| Ice cream | 30 g | 94 kg/h |
| Chips | 25 g | 78 kg/h |
| Candy; crackers and pretzels; filled cakes; cereal; dips and sauces | 20 g each | 62 kg/h each |
| Extruded snacks; bars | 15 g each | 47 kg/h each |
| **Total** | **225 g** | **11.25 t a day** |

These are planning guesses, not survey data. Change them in [`data/tier-100m.json`](../data/tier-100m.json).

## 4. Steps that keep it safe

These are hard stops: the line cannot release a batch until each one is recorded.

| Food | Hard stop |
|---|---|
| Salsa, hot sauce | pH at or below 4.6 in every batch, and a heat process set by a qualified process authority. **Botulism risk if wrong** |
| Guacamole | High-pressure cycle recorded; kept at 40°F or below |
| Yogurt, ice cream | Milk pasteurized; yogurt reaches pH 4.6 or below; regular Listeria swabs |
| Chips, puffs, crackers, cereal | Dry-clean zones to control Salmonella; fryer fire suppression; oil quality checks |
| Potato and corn chips | Browning controlled to limit acrylamide |
| Pretzels | Alkaline dip handled as a corrosive chemical |
| Everything | Metal detection, correct label for the recipe, lot code, allergen changeover check |

**Allergens drive the schedule.** Run plain products first, then wheat, then milk, then soy and nuts, then a full clean. A wrong label is one of the most common causes of recalls.

**Before selling:** FDA food facility registration, a written food safety plan led by a trained person, state and local permits, a dairy permit for milk products, and scheduled-process filings for acidified foods.

## 5. Open recipe format

Each recipe file holds ingredients by weight, allergens, process settings with allowed ranges, the hard stops above, target texture and shelf life, nutrition facts, and test results. The same file scales from a home batch to a line. [Gastronomix](https://github.com/bcroner/Gastronomix) is the place for the taste and texture targets.

**First recipes [proposed]:** granola bar, yogurt, cheese square, green jalapeño sauce. Together they exercise dry, dairy, baked and acidified processing.
