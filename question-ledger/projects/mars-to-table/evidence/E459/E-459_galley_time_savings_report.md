# E-459: how much galley time can be saved (OI-543 option C)

Date 2026-12-19. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Basis: DR-176.

## Plain-language summary

- **Plant care is over its allowance by 0.8 to 1.2 hours a week.** The question was whether the galley could give that time back.
- **Recounting the galley doesn't free time on its own.** The budget says 32.8 hours a week for cooking. My recipe-by-recipe model says about 28 hours, but that leaves out washing up and wiping down. Added back, it comes to 30 to 34 hours. The two counts agree, so nothing creditable is freed.
- **Three practical changes each save part of the gap:**
  - **Family-style meals** (shared bowls, crew serve themselves): 0.7 to 1.5 h a week. No extra mass.
  - **A small pasta extruder**, so noodles and pasta aren't rolled and cut by hand: 0.5 to 0.9 h a week.
  - **A countertop dough press for tortillas and wraps:** 0.7 to 1.4 h a week. It weighs about 55 to 62 kg.
- **No single change closes the gap at its low end, but two together do.** Family-style meals plus the dough press saves 1.4 to 2.9 h a week. Family-style plus the pasta extruder just meets it, at 1.24 h.
- **All of this is on paper.** The minutes in my recipe model are my own estimates, so nothing earns real credit until a timed cooking trial (OI-249).

## What was frozen (FROZEN_E459.txt, before the run)

- prereg_E459.md, inputs_E459.json (every value carries its source text; DR-136: PASS), run_E459.py.
- **Instrument:** the E-144 recipe walk (36 recipes, 14-sol menu plan, crew minutes per step), unchanged.
- **Disclosure:** I looked at E-144's step totals and at machine and dishwashing data before writing the rules. The levers and rules were fixed before any saving was computed.

## Checks

| Check | Result |
|---|---|
| Model total matches E-144 (4.05 h/sol) | Pass |
| Every lever's steps exist in the model | Pass |
| Decoy: a step that doesn't exist saves nothing | Pass |

## Results

**C1 (two looks at the same galley):**
- The recipe walk gives 27.6 to 28.4 h a week.
- Washing up and sanitizing add 2.2 to 5.5 h:
  - 18 racks a day at 0.5 to 1.5 minutes of handling each [CL]. Hobart describes each rack's cycle as scraping, loading, pushing in, a 59-second run and pulling out (SRC-327).
  - 10 to 20 minutes a day of wiping down and sanitizing [CL].
- Total 29.8 to 33.9 h, which overlaps the 32.81 h budget. Re-accounting alone could free anything from 3.0 h to nothing, and could even add 1.1 h, so it gets no credit.

**The changes (Mars weeks of 6.81 sols to Moon weeks of 7 days):**

| Change | Minutes it acts on now | Saving | Mass |
|---|---|---|---|
| L1 family-style service (50 to 100% of plating and serving) | 1.43 to 1.47 h | 0.71 to 1.47 h | none |
| L2 pasta extruder (50 to 80% of hand rolling and shaping) | 1.05 to 1.08 h | 0.53 to 0.87 h | not sourced |
| L3 dough press (25 to 50% of press-and-griddle; pressing only) | 2.68 to 2.75 h | 0.67 to 1.38 h | 55.5 to 62 kg (SRC-328, SRC-329) |

| Pair | Saving | Closes 1.24 h? | Closes 0.83 h? |
|---|---|---|---|
| L1 + L2 | 1.24 to 2.34 h | Just (1.2404 h before rounding) | Yes |
| L1 + L3 | 1.38 to 2.85 h | Yes | Yes |
| L2 + L3 | 1.20 to 2.25 h | No | Yes |

**Predictions:**
- P1 (no single change closes 1.24 h at its low end): right.
- P2 (L1 plus L2 does): right, but only at the edge.

**Two ways of counting family-style service (DR-156 style):**
- It moves serving work from the two galley specialists to the diners, a minute or two each.
- Counted against the specialists' 90-hour budget, it is a saving. Counted against all crew hours, it is mostly a shift.

## Limits

- **Untimed minutes:** every step time in E-144 and every saving share here is my own figure, not timed. OI-249, a timed trial of all 36 dishes in the Earth-twin kitchen at 56.5 kPa, is the real test.
- **Dough press scope:** the presses found are corn-tortilla sheeters, so wheat flatbread fit, and whether they work at low cabin pressure, are unchecked.
- **Pasta extruder:** its mass wasn't sourced.
- **Taste and morale:** I didn't judge what family-style meals do to taste or morale. Crew acceptance is a question for the crew.

## What changes

- **OI-543:** option C is worked out. L1 plus L3, or L1 plus L2 at the edge, closes the gap on paper, with no credit until OI-249 runs. Options B, D and E stay as they were.
- **Decision for Christopher:** whether to adopt family-style service and which machine to add, if any.

AI safety gate not yet passed; human review required (DR-25).
