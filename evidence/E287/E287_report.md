# E-287 report: BioSim's crops now get the design's light; sweet potato and peanut improve but stay below the design's yields

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E287.md (8623f905), frozen before the runs together with the runner, jar, patch lines, model and parameters (FROZEN_HASHES_E287.txt).

**Verdict:**
- **Rules:** PASS in both arms (all six rules, six runs).
- **P1 CONFIRMED:** each crop moved the predicted way.
- **H1 FALSE:** still 2 of 5 crops within 25% of the design.
- **H2 FALSE:** the planting-on-arrival margin rose on average, but the ranges overlap.

## In plain words
- **The parameter changes.**
  - **Sweet potato:** BioSim had been lighting it for an 18-hour day while running a 12-hour day, so it got two-thirds of the design's planned light. It now gets the design's 28 mol per m² per day.
  - **Dry bean:** it had more light than the design plans and now gets the design's 24.
  - **Peanut:** it now uses NASA's published carbon fraction (0.50; BioSim had 0.60, with 0.50 commented out).
- **Each crop moved as predicted.**
  - **Sweet potato:** up from about 43 to 49 to 59 g per m² per day.
  - **Peanut:** up from 3.6 to 3.8 to 4.3.
  - **Dry bean:** down from 12.7 to 8.2 to 8.9.
- **Everyone still lives in both planting plans, and the margins grew a little.**
  - **Planting on arrival:** 614 to 811 kg of Earth food left at the end, against 533 to 697.
  - **Pre-planting:** 1,519 to 1,857 kg left.
- **Over the stay, the crops supply** 43 to 46% of calories when planting on arrival (desk model 42.35%) and 56 to 60% with pre-planting (desk model 52.5%).
- **What is left is not a setting.** Sweet potato and peanut still reach only 60 to 72% of the design's yields at the design's own light, and wheat makes 144% of the design figure. That is a difference between BioSim's crop model and NASA's yield table, which the design uses, and in total they roughly cancel. I am not tuning further: matching the table crop by crop would mean fitting BioSim to the answer.

## Results
| Arm | Alive at day 514 | Rules | Crop share, whole stay | Earth food left (E-285 control) | CO2 allowance |
|---|---|---|---|---|---|
| D1 planting on arrival | 15 / 15 / 15 | PASS | 43.4 / 46.1 / 46.1% | 614 / 811 / 811 kg (533 / 697 / 696) | 0.3 to 1.0 kg/day |
| D2 pre-planting | 15 / 15 / 15 | PASS | 56.0 / 60.3 / 55.7% | 1,540 / 1,857 / 1,519 kg (1,710 / 1,452 / 1,719) | 3.7 to 4.4 kg/day |

Edible yield in grams per m² per day:

| Crop | E-285 control | This run (r1 / r2) | Design | Share of design (r1) |
|---|---|---|---|---|
| Wheat | 30.9 | 30.9 / 31.0 | 21.4 | 144% |
| White potato | 82.2 | 82.2 / 78.6 | 102.6 | 80% |
| Sweet potato | 43.5 | 59.3 / 49.5 | 82.1 | 72% |
| Dry bean | 12.7 | 8.9 / 8.2 | 10.8 | 82% |
| Peanut | 3.6 | 4.3 / 3.8 | 6.0 | 72% |

## What this means
- **BioSim's crop conditions now follow the design's own data** for every crop I checked: day length, daily light and growing cycle. The model also uses NASA's published values for the edible-growth share and peanut's carbon fraction.
- **The crops' total output matches the design,** within the per-crop pattern above.
- **The simulation deliverable (D6) still awaits your review.** The remaining model stand-in that matters is the CO2 supply with pre-planting, about 4 kg a day, which the design's residue route should provide.

## Files
- prereg_E287.md, FROZEN_HASHES_E287.txt, crop_light_bcf_E287_lines.txt, crop_cumulative.patch, run_e287.py, server.py, pkg/, dev_log_E287.md, results_E287.json, run_D{1,2}_r1..3.json, trace_E287_*.json, server logs.
