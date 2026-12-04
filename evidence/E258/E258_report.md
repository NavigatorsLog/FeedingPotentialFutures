# E-258: does the current design meet the 50% rule over the whole stay?

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before running: prereg_E258.md (a8befa2a). Frozen: e258_run.py d0a26068, check_e258.py c8fa5916, inputs_frozen.json 8afb2cc0.

**Verdict: FAIL under the whole-stay reading for the baseline start-up. All three predictions held and all controls passed.**

## Plain-language summary

- **The baseline plan, plant on arrival:** crops grow 42.4% of the stay's calories, so Earth supplies 57.6%. Earth food is over half for the first 132 days, until the slowest crop, white potato, is harvesting.
- **The rules contradict each other here.**
  - Under the meal-plan reading in the rules' Table 3, the design passes: the 14-sol menu is 52.6% grown.
  - Under the Mission Scenario reading, which covers the whole stay, it fails.
- **Three ways to pass:**
  1. pre-plant 75 days before the crew arrives (path A2, which needs long unattended operation not yet shown);
  2. grow 18% more (about 420 m² instead of 355);
  3. ask the challenge which reading applies.

## Results

| | Value |
|---|---|
| S0, plant on arrival (baseline A1), whole-stay grown share | 42.35% (P1 predicted 41 to 44%: right) |
| Days with Earth food over half (S0) | 132 |
| S1, pre-planted 132 days ahead | 52.50% (P3 predicted 52 to 53%: right) |
| S2, pre-planting lead for 50% | 74.9 days (P2 predicted 60 to 100: right) |
| Growth needed for S0 to reach 50% | x1.18 |

## Controls

| Control | Result |
|---|---|
| K1: the script on the P9 grams reproduces E-047's 40.8% | 40.83%, PASS |
| C1: steady grown energy equals 1,645.5 kcal | PASS |
| C2: independent day-by-day simulation, no shared code | S0 42.36%, S1 52.50%, S2 50.01%; PASS |

## Limits

- **Simplified harvests.** Full first harvests are assumed, BVAD growth periods are used, and processing time after harvest is not modelled (as in E-047).
- **Ramp profiles were not recomputed.** That covers lighting and transpiration during start-up.

## What it changes

- **Readiness gate.** Item T6b is FAIL.
- **The start-up decision needs revisiting.** DR-09 chose A1 when the rule's basis was unknown. The basis is now known to be calories, and the whole-stay reading is possible.
- **New open item OI-327.** Choose the start-up path, or seek clarification, for the whole-stay reading.
