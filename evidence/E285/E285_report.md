# E-285 report: with BioSim's over-serving bug fixed, every crew lives the full stay; at the design intake BioSim agrees with the desk model

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E285.md (b590dac5), frozen before the runs together with the runner, jar, patches, model and parameters (FROZEN_HASHES_E285.txt).

**Verdict: PASS in all three arms (all six rules, all nine runs). T15 CONFIRMED (intake equals need). H1, H2 and H3 TRUE.**

## In plain words
- **A fifth BioSim bug.** When the crew ate, BioSim asked every food store for the full meal, not just what was still missing. So whenever grown food covered part of a meal, Earth food served a whole meal on top, and the crew ate more than they needed. With that fixed, intake equals need exactly.
- **With the fix, all 15 crew live to day 514 in every run,** even at BioSim's own higher intake of 3,617 kcal a day (arm F). Before the fix, crews died on days 400 to 440 (E-284). At that intake the margin is thin: 320 to 597 kg of Earth food left at the end, about 1 to 2 million kcal, or two to four weeks.
- **At the design's planned intake of 3,134 kcal a day, both planting plans keep everyone alive.** Pre-planting (D2) ends with 1,452 to 1,719 kg of Earth food left; planting on arrival (D1) with 533 to 697 kg.
- **BioSim now agrees with the design's own desk model** (E-258) on how much of the stay's food the crops supply. These are two separate models built different ways:
  - **Planting on arrival:** BioSim 42.3 to 44.5%, desk model 42.35%.
  - **Pre-planting 132 days ahead:** BioSim 54.8 to 58.4%, desk model 52.5%. Both are above the 50% rule.

## Results
| Arm | Change | Alive at day 514 | Rules | Intake (kcal per person per day) | Crop share, whole stay | Earth food left | CO2 allowance |
|---|---|---|---|---|---|---|---|
| F | serving fix (BioSim intake, pre-planting) | 15 / 15 / 15 | PASS | 3,617 (need 3,617.2) | 47.4 / 47.5 / 50.7% | 320 / 329 / 597 kg | 3.3 to 4.2 kg/day |
| D2 | design intake (pre-planting) | 15 / 15 / 15 | PASS | 3,134 (need 3,134.3) | 58.3 / 54.8 / 58.4% | 1,710 / 1,452 / 1,719 kg | 3.3 to 4.2 kg/day |
| D1 | planting on arrival (design intake) | 15 / 15 / 15 | PASS | 3,134 | 42.3 / 44.5 / 44.5% | 533 / 697 / 696 kg | 0 to 0.7 kg/day |
| E-284 X (control for F) | before the serving fix | 0 (first deaths days 400 to 440) | FAIL | ~3,850 | 41.8 to 44.8% | 0 | 5.0 to 6.7 kg/day |

- **Crop supply:** 23,575 to 26,116 kcal a day in every arm (design 24,794).
- **Water and gases:** lowest potable water was 9,042 to 12,008 L, habitat O2 stayed at 18.8 to 19.2 kPa, and habitat CO2 stayed at 0.2 to 0.26 kPa.

## What this means for readiness item D6 (simulation model)
- **BioSim now runs the design end to end for the full stay and passes every rule,** in three different conditions.
- **Its crop share matches the design's desk model** for planting on arrival and agrees in direction for pre-planting. That is the second independent look the maturity gate asks for: two different instruments give the same answer.
- **The model still relies on recorded allowances and changes:**
  - five BioSim source fixes (exp, dehumidifier setpoint, food store copy, harvest delivery limit, serving) plus the XFRT parameter set to NASA's published values;
  - make-up water;
  - a CO2 stand-in for the design's residue route, which is no longer needed when planting on arrival (0 to 0.7 kg a day);
  - precursor mode;
  - hourly CO2 and O2 controllers;
  - crew intake scaled to the design's menu in D1 and D2.
- **I am marking D6 as a candidate PASS waiting on your human review [CL].** I have not changed its status myself.

## Limits, stated plainly
- **Intake.** The design-intake arms test the design at its own planned intake. BioSim's formula says this crew needs about 15% more. At that higher intake, pre-planting still lives, with two to four weeks of food margin. Planting on arrival at the higher intake was not tested.
- **Repeat runs.** Within each arm the runs are near-identical. The independence comes from the three conditions and from the desk model.
- **Earlier results.** The serving bug also affected every earlier run in which grown food partly covered a meal (E-270 onward). Those survival results were already superseded.

## BioSim issues found in this series (candidates for short reports you could post)
- MathUtils.exp returned an absolute value.
- The loader was missing the waterProducer case.
- Shelf harvest delivery capped at flow rate divided by the number of shelves.
- XFRT set to harvest-index values instead of the published MEC values.
- The food consumer asked each store for the full need.
- The FoodStore defaults to the WHEAT type, so untyped Earth food counts at 3,300 kcal/kg (worth documenting).

## Files
- prereg_E285.md, FROZEN_HASHES_E285.txt, food_scale.patch, serving_fix.patch, run_e285.py, server.py, pkg/, dev_log_E285.md, results_E285.json, run_{F,D2,D1}_r1..3.json, trace_E285_*.json, server logs.
