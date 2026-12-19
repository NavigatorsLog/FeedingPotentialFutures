# E-451 and E-452: preservation sized against the crop plan, and vinegar made on the base

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-172. Christopher, 2026-12-18 21:35: "Size it against the crop plan but Look into making vinegar on the base from crop sugars. Imagine them being able to drizzle their self made vinaigrette on a salad. I think that's something that could really make someone's day."

**Instrument:** prereg_E451.md, inputs_E451.json and run_E451.py, frozen in FROZEN_E451.txt before running. Controls PASS. DR-136 inputs rule: PASS.

## Plain-language summary
- **Vinaigrette made on the base is easy and cheap.**
  - A litre of ordinary-strength (5%) vinegar takes about 85 to 135 g of starch from the crops. Sweet potato or wheat starch is turned to sugar, sugar to alcohol, alcohol to vinegar.
  - A salad with vinaigrette three times a week for 15 people uses about 0.7 L of vinegar a week. That is only about 60 to 90 g of starch.
  - Only the yeast and the vinegar "mother" need to come from Earth, and the mother keeps itself going.
  - Each batch takes about 3 to 8 weeks.
  - Add oil from the BVAD galley's oil press (peanut or soybean) and a pinch of salt, and the crew have a dressing grown entirely on the base.
- **Two cautions:**
  - Homemade vinegar's strength varies, so published food-safety guidance says not to use it for pickling. It is for dressings and cooking, unless the base later adds a validated acidity test and tested recipes.
  - The middle step makes alcohol (wine). The alcohol policy for crew, and the vapours into cabin air, need a decision and a check.
- **Preserved surplus can't replace the collapse reserve within one stay.** As dried wheat, the full design's cover is about 715 kg (about 930 litres of bins). Building it would take 622 days with 50 m² of extra wheat, longer than a 514-day stay, or about 8.5 years with 10 m². Smaller tiers are quicker: T1's 38 kg takes 33 to 165 days.
  - So on a permanent base, preserved food builds up across crews and can retire the reserve over the years.
  - It doesn't replace the reserve for a first crew. That supports carrying the reserve on top.
- **Salt for fermenting:** 2 to 2.5 kg per 100 kg of vegetables.

## E-451 results
| Tier | Cover as dried wheat | Bins | Days to build with 10 m² extra wheat | With 50 m² extra |
|---|---|---|---|---|
| T1 | 38 kg | 49 L | 165 | 33 |
| T2 | 94 kg | 122 L | 409 | 82 |
| T3 | 376 kg | 486 L | 1,636 | 327 |
| Full design | 715 kg | 926 L | 3,110 | 622 |

**R1:** preserved surplus cannot replace the full design's collapse reserve within one stay. It builds up across stays on a permanent base.

## E-452 results
- **Theory:** 0.667 g acetic acid per g glucose.
- **Starch per litre of 5% vinegar:** 84 to 135 g at a 50 to 80% practical yield [CL].
- **Vinaigrette for 15 crew:** 0.68 L a week, 57 to 91 g of starch a week.
- **Verdict:**
  - Vinaigrette: **ADOPT** on imported mass (starter cultures only).
  - Starch share: **CHECK**. It is under 1% if the design grows more than about 65 m² of wheat. The wheat area is to be confirmed from the crop plan.
  - Pickling with on-base vinegar: **not allowed** without validated acidity (SRC-300, SRC-303).
  - Flags: alcohol at the intermediate step; vapours to the cabin air.

## Limits
- The practical yield, serving size, salad frequency and wheat bulk density are Claude's [CL].
- The crop plan's per-crop surplus was not available in the record as a single table. Sizing is therefore by cover and by area added, not by actual surplus.
- Maturity 1.
