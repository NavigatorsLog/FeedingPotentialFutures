# E-284 report: BioSim's crop parameter for edible growth was set about 2.5 times too low; with the published value, crop calories match the design

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E284.md (4eb9b9f4), frozen with BioSim's parameter extract before I read the published table. The Stage 2 files were frozen after Stage 1 and before the runs (FROZEN_HASHES_E284.txt).

**Verdict:**
- **Stage 1:** M2 SUPPORTED. XFRT is too low in BioSim for 5 of 5 main crops.
- **Stage 2:** FAIL on R1 (crews still die, but 30 to 80 days later). H2 TRUE: crop calories rise about 2.5 times, to the design's level. H1 FALSE by its letter: 2 of 5 crops within 25% of the design.

## In plain words
- **What XFRT is.** BioSim uses NASA's published crop model. After a crop starts forming its edible part, the model sends a fixed share of each day's growth to the edible part. NASA's Baseline Values and Assumptions Document (BVAD 2015, Rev 2, Table 4-112) gives that share as 1.00 for wheat, white potato and sweet potato, 0.97 for dry bean and 0.49 for peanut.
- **The parameter error.** BioSim uses 0.4, 0.3, 0.4, 0.4 and 0.25 instead. Those look like whole-life harvest indices put in the wrong place. This is a BioSim parameter error, not a design error.
- **The effect of fixing it.** Crop calories go from about 9,500 to 23,500 to 24,900 kcal a day, against the design's 24,794. Over the whole stay the crops supply 42 to 45% of the crew's calories, against 20 to 22% before. The desk model gives 52.5% for pre-planting.
- **Why crews still die.** BioSim's crew eat about 57,000 to 58,000 kcal a day, about 23% more than the design's 47,000. So the Earth food runs out around day 365 to 371 and the first deaths come on days 400 to 440. Before this fix they came on days 360 to 370.
- **What's left by crop.** Wheat now grows more than the design assumes (144%). Sweet potato (44 to 53%) and peanut (53 to 59%) grow less. Those are the crops whose BioSim day length or timing also differ from BVAD (sweet potato 12 h and 85 days in BioSim, against 18 h and 120 days in BVAD; peanut harvested at 104 days instead of 110, with a different carbon fraction). I did not change those here; the preregistration allowed one change.

## Stage 1: BioSim against BVAD 2015 Rev 2 (Tables 4-111 to 4-113)
| Crop | XFRT BioSim / BVAD | Other differences (rule M1) |
|---|---|---|
| Wheat | 0.40 / 1.00 | none |
| White potato | 0.30 / 1.00 | tM 132 / 138 |
| Sweet potato | 0.40 / 1.00 | tM 85 / 120; photoperiod 12 / 18 |
| Dry bean | 0.40 / 0.97 | tM 85 / 63; photoperiod 18 / 12 |
| Peanut | 0.25 / 0.49 | BCF 0.60 / 0.50 |
| Lettuce | 0.90 / 0.95 (match within 10%) | tM 28 / 30 |
| Tomato | 0.45 / 0.70 | tM 85 / 80 |

Several BioSim timings keep the BVAD value as a commented-out line (white potato 138, peanut 110), so the timing changes look deliberate. The XFRT values carry no such note.

## Stage 2: XFRT set to BVAD (one change; CO2 allowance on, pre-planting, three runs)
| Measure | Control (E-283) | XFRT fixed r1 / r2 / r3 |
|---|---|---|
| Crop kcal/day, days 200 to 300 | 9,262 to 9,744 | 23,548 / 24,852 / 23,550 (design 24,794) |
| Calorie share, whole stay | 20.3 to 21.7% | 41.8 / 44.8 / 42.0% |
| First death | days 360 to 370 | days 425 / 440 / 400 |
| Earth food gone | days 365 to 371 | |
| Lowest potable water | | 9,094 / 12,032 / 9,039 L |
| CO2 allowance | 7.4 to 8.5 kg/day | 6.7 / 5.0 / 6.7 kg/day |

Edible yield in grams per m² per day (r1), against the design:

| Crop | Yield | Share of design |
|---|---|---|
| Wheat | 30.7 | 144% |
| White potato | 82.2 | 80% |
| Sweet potato | 43.5 | 53% |
| Dry bean | 12.7 | 118% |
| Peanut | 3.6 | 59% |

## What this means
- **The two models now agree in total.** BioSim, with the published crop parameter, grows the design's planned crop calories. The design's crop figures are not optimistic in total, though the mix differs: more wheat, less sweet potato and peanut.
- **The remaining model shortfall is on the eating side.** BioSim's crew energy formula gives about 3,850 kcal per person per day; the design plans 3,134. Whether BioSim's number fits a Mars crew or the design's does is the next question, and it decides survival in the model.
- **Still stand-ins:** the CO2 allowance (about 5 to 7 kg/day now) and make-up water. The residue CO2 route still needs modelling.

## Maturity
- **Stage 1** is a source comparison against one BVAD edition, and search snippets of two older editions agree on XFRT.
- **Stage 2** is three nearly identical runs of one build.
- **The XFRT finding is a candidate BioSim issue,** with a short report you could post if you want.

## Files
- prereg_E284.md, FROZEN_HASHES_E284.txt, biosim_mec_params.json, source_bvad2015.json, stage1_result.json, xfrt_bvad.patch, run_e284.py, server.py, pkg/, dev_log_E284.md, results_E284.json, run_X_r1..3.json, trace_E284_X_r1..3.json, server logs.
