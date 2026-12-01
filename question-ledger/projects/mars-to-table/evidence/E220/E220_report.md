# E-220 report: day-by-day food reserve with harvest lag (OI-265)

Date 2026-12-01. AI safety gate not passed; human review required (DR-25).

## Plain-language summary

- **Crops already growing when the power drops still give part of a harvest.** Counting that, the 2.0 t Moon reserve lasts about 206 days with one reactor left, not 157. That clears the 171.2-day gap between crew flights and, just barely, the 30-day margin (201.2 days).
- **It is too thin to rely on.** With the harvest robots running it is 201 days, 0.2 days short of the margin. And the whole gain rests on an untested assumption: that a crop's yield falls in proportion to its light, all the way down to 13.5% light. At very low light that is probably optimistic. With no reactor at all, it is plainly wrong, because crops in darkness die within days rather than finishing slowly. **The extra food flight on need (DR-52) should stay as it is.**
- **Losing a whole crop to disease is covered.** The worst case is wheat (which also stops the mushrooms). It uses about 674 kg of the 2.0 t over a gap. With one reactor out at the same time, about 1.1 t would still be left when the next flight arrives.
- **Mars has no gap to compare against.** There is no crew flight during a 500-sol stay, and our record never set what the Mars reserve must cover. That is now an open item rather than something I made up.

## What was frozen (FROZEN_HASHES_E220.txt, before the run)

- E220_preregistration.md
- inputs_frozen.json
- e220_sim.py

The inputs were the P10 crop plan (E-213), the crop growth periods (E-047, BVAD), and the light tiers and reserve basis (E-216, E-200, E-136).

**Yield rule [CL]:** each weekly planting's harvest scales with the average light it got over its own growing period (E-091, extended).

## Controls and decoy

| Check | Result |
|---|---|
| C1: with lag switched off, the sim reproduces E-216's reserve days (Moon: 849, 265, 157, 136) | Pass (849, 265, 157, 135; the last differs by one day of rounding) |
| C2: with all four units running, there is no shortfall | Pass |
| C3: P10 grown energy is 1,645.5 kcal per person-day | Pass (1,645.5) |
| D1: doubling every growth period must lengthen the reserve | Pass |

## Results (Moon; failure on day 0 of a gap)

| Case | Old way, shortfall from day one (days) | Day by day (days) | Verdict by the frozen rule |
|---|---|---|---|
| One unit out, robots paused | 849 | 898 | Covered with margin |
| Two out | 265 | 314 | Covered with margin |
| **One unit left, robots paused** | **157** | **206** | **Covered with margin (by 4.8 days)** |
| One unit left, robots on | 152 | 201 | Gap only (0.2 days short of the margin) |
| None left | 136 | 185 | Gap only, but the yield rule does not hold in darkness (see Limits) |
| One unit left, 5% processing loss | | 202 | Covered with margin (by 0.8 days) |

**Losing one whole crop at full power,** with 7 days to clean and replant [CL]. Reserve used over a 171.2-day gap:

| Crop lost | Reserve used |
|---|---|
| Wheat, which also stops the mushrooms | 674 kg |
| White potato | 474 kg |
| Sweet potato | 281 kg |
| Peanut | 68 kg |
| Every other crop | 49 kg or less |

None of these runs the reserve out. Wheat lost with one unit out leaves about 1,096 kg at the gap.

**Mars,** in the same cases: 892, 314, 206 and 185 days day by day, against 842, 264, 156 and 135 the old way. There is no stated period to cover.

## Predictions

- **P1 (lag adds 40 to 70 days): right.** It added 49 days.
- **P2 (covers the gap but not the margin): wrong for robots paused.** It covers the margin by 4.8 days. It is right for robots on, which is 0.2 days short.
- **P3 (worst crop is white potato or wheat, under 1 t): right.** Wheat, 674 kg.

## Limits

- **The yield rule is the whole result.** Yield in proportion to light is untested (TP-26 tests it), and it is unlikely to hold near 13.5% light. Plants have a light level below which they stop gaining.
  - With no light at all, standing crops die within days (wheat seedlings recover after 2 days of darkness, not 4: E-084, OI-83). For "none left," the old figure of 136 days is the right floor.
  - The honest range for one unit left is **157 to 206 days**, until TP-26 measures the curve.
- **Harvesting early is not modelled.** A crop near maturity can be picked early, which would help.
- **Not modelled:** robot downtime beyond the light tiers, stored-food spoilage (the reserve is rotated within its shelf life, E-099), and a crop that keeps failing after replanting.
- **One look, by one model.** By the maturity gate, nothing here strengthens a public claim. The site keeps the 157-day figure.

## What changes

- **OI-265:** this part is done. The day-by-day model exists and is frozen.
- **New OI-280:** measure yield against light down to 10% and through 0 to 4 days of darkness (TP-26, extended), so the 157-to-206-day range can narrow.
- **New OI-281:** set what the Mars reserve must cover (no resupply in 500 sols).
- **DR-52 stands unchanged.** No decision is needed from you on this result.

AI safety gate not passed; human review required (DR-25).
