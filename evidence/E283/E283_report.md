# E-283 report: CO2 starvation kills BioSim's seedlings, but it is not the main reason the crops fall short

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E283.md (4dc8d2b6), frozen before the runs together with the runner, model, parameters and jar (FROZEN_HASHES_E283.txt).

**Verdict: FAIL (R1: crews still starve). Mechanism CONFIRMED (T14). H1 FALSE (crop calories up 10 to 20%, not 50%). H2 FALSE by a hair (shares overlap).**

## In plain words
- **The CO2 shortage was real.** After the CO2 store emptied, the growth rooms dipped below 400 ppm and newly planted crops died in their first day, about 2,000 to 2,400 times per run. Keeping a CO2 supply on (a labelled stand-in for the design's residue CO2 return) cut that to 0 to 140, and the growth room never went below 400 ppm. Completed harvests rose from about 720 to about 880.
- **It helped less than I expected.** Crop calories rose from about 7,700 to 8,700 kcal a day to about 9,300 to 9,700. The design expects 24,794. Crews still starved, though about a week to two weeks later (days 360 to 370 against 354 to 358).
- **The bigger gap is the yield of each crop cycle.** Per square metre per day, BioSim's crops make 21 to 57% of what the design assumes. The tubers are furthest off (white potato 24%, sweet potato 21%).
- **One number cross-checks well.** The stand-in had to supply about 7.4 to 8.5 kg of CO2 a day. E-019's desk estimate of the crop CO2 shortfall was 8.22 kg a day. That is about what the design's residue route must return.

## Decision rules against outcomes
| Rule | r1 | r2 | r3 |
|---|---|---|---|
| T14 age-0 low-CO2 deaths (control 2,065 to 2,437; limit 10% = 206) | 138 | 0 | 140 |
| T14 mission hours below 400 ppm (limit 1%) | 0% | 0% | 0% |
| H1 crop kcal/day, days 200 to 300 (needs at least 13,061) | 9,272 | 9,744 | 9,262 |
| H2 whole-stay calorie share (needs above 20.6%) | 20.3% | 21.7% | 20.3% |
| First death (control 354 to 358) | day 370 | day 369 | day 360 |
| R1 all alive at end | fail | fail | fail |
| R2 to R6 | pass | pass | pass |
| Allowance CO2 during the stay (kg/day) | 8.30 | 7.37 | 8.49 |

## Per crop, run r1 (mature harvests only)
| Crop | Cycle (days) | BioSim edible g/m2/day | Design edible g/m2/day | BioSim / design |
|---|---|---|---|---|
| Wheat | 62 | 12.3 | 21.4 | 57% |
| Dry bean | 85 | 5.2 | 10.8 | 48% |
| Peanut | 104 | 1.8 | 6.0 | 30% |
| White potato | 132 | 24.7 | 102.6 | 24% |
| Sweet potato | 85 | 17.4 | 82.1 | 21% |

Design figures are the P10 calories per day divided by BioSim's calories per kilogram for the crop and by the P10 area.

## What this means
- **The model is now short in two places,** both visible in the design's own records.
  - **CO2.** The model discards inedible plant matter instead of returning its carbon. The design-faithful fix is to model the residue route (E-193) so that it returns about 8 kg of CO2 a day.
  - **Crop yield per cycle.** Either BioSim's crop model (the Modified Energy Cascade, run at BioSim's own light level and day length for each crop) under-predicts, or the design's yield figures are optimistic, or a growing condition differs between the two.
- **That second question decides whether the design's 50% grown-food figure holds.** It is the next experiment: compare BioSim's per-crop conditions and yields with the sources behind the design's yields.

## Maturity
- One build, three nearly identical runs.
- The mechanism (CO2 starvation kills seedlings) is confirmed in this build.
- The yield gap is a measurement, not yet explained.

## Files
- prereg_E283.md, FROZEN_HASHES_E283.txt, run_e283.py, server.py, pkg/ (config v0.6.4, unchanged from E-282), dev_log_E283.md, results_E283.json, run_C_r1..3.json, trace_E283_C_r1..3.json, server logs.
