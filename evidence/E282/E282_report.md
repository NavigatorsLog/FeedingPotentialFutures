# E-282 report: with the Earth food corrected, every crew starves; pre-planting helps but the crops give a third of the design's calories

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E282.md (84cf86de), frozen before the runs together with the runner, model, parameters and jar (FROZEN_HASHES_E282.txt).

**Verdict: FAIL (R1 in all six runs: crews starve). H1 TRUE, H4 TRUE (pre-planting is better). H2 FALSE, H3 FALSE (BioSim does not agree with the desk model; neither arm reaches 50%). E-281's PASS is withdrawn as a design result (see Correction).**

## In plain words
- **I found a big error of mine while setting this up.** BioSim counts an Earth food store as wheat, at 3,300 kcal a kilogram. My earlier conversion assumed 1,000. So from E-277 to E-281 the crew had 3.3 times the design's Earth food: 51.8 million kcal instead of 15.70 million. With that fixed, the Earth food runs out around day 313 to 328 of the 514-day stay.
- **After that the crew starve.** First deaths come on days 336 to 344 when planting on arrival (A1), and on days 354 to 358 when pre-planting 132 days ahead (A2). No crew reaches the end.
- **Pre-planting is better in every run.** It feeds a larger share (18.2 to 20.6% of calories against 14.5 to 17.7%) and pushes the first death back by about two to three weeks.
- **BioSim's crops supply far fewer calories than the design expects.** Once harvests are steady they deliver about 7,700 to 10,400 kcal a day, against the design's 24,794. Over the whole stay that is 15 to 21% of what the crew eat, against 42 to 52% in the desk model (E-258).
- **BioSim's crew also eat more than the design plans:** about 57,000 to 58,600 kcal a day (about 3,850 each), against the design's 47,000 (3,134 each).
- **Oxygen, CO2 and water all stay within the rules in every run.** The only failure is food.

## Decision rules against outcomes
| Run | First death | R1 | R2 to R6 | Calorie share, whole stay | Calorie share to day 200 | Mass share to day 200 | Earth food gone |
|---|---|---|---|---|---|---|---|
| A1 r1 | day 336 | fail | pass | 17.7% | 9.8% | 22.9% | day 314 |
| A1 r2 | day 344 | fail | pass | 14.5% | 9.9% | 23.7% | day 313 |
| A1 r3 | day 338 | fail | pass | 15.6% | 10.0% | 23.8% | day 314 |
| A2 r1 | day 358 | fail | pass | 18.2% | 18.2% | 39.9% | day 324 |
| A2 r2 | day 354 | fail | pass | 18.2% | 18.2% | 39.9% | day 323 |
| A2 r3 | day 358 | fail | pass | 20.6% | 20.2% | 41.0% | day 328 |

- **H1 (A2 share above A1, no overlap):** TRUE. 18.2 to 20.6% against 14.5 to 17.7%.
- **H4 (A2 first death later than every A1 run):** TRUE. Days 354 to 358 against 336 to 344.
- **H2 (within 5 points of E-258):** FALSE in both arms, about 25 to 34 points below.
- **H3 (A2 above 50%):** FALSE.
- **The whole-stay share counts calories eaten while anyone is alive,** so after deaths it stops changing.

## Correction to earlier results
- **C-271 is wrong.**
  - BioSim's schema defaults a food store's crop type to WHEAT (etc/schema/simulation/Food.xsd), and BioSim counts WHEAT at 3,300 kcal/kg. The 1,000 kcal/kg figure applies only to food of unknown type, which the loader never makes for a store.
  - This also explains OI-90 (b), the "unexplained" low Earth draw.
- **E-277 to E-281 ran with 3.3 times the design's Earth food.**
  - Their survival results, including E-280's 15 of 15 and E-281's all-rules PASS, describe a crew with far more Earth food than planned.
  - The mechanism findings still stand, because they do not depend on food: the harvest delivery limit (E-280), and the oxygen shortfall and closed-loop feed (E-281).
  - The E-281 PASS stands as a check of the model's air and water loops, not as a design result. Addenda are added to E-280 and E-281.
- **The "grown share" I reported from E-275 to E-281 was a share by food mass, not by calories.**
  - Grown food is wet and low in calories per kilogram (lettuce 180, potato 760 kcal/kg), so the mass share overstated the calorie share by about two times (A2: 40% by mass against 18% by calories to day 200).

## What is still unexplained
- **Low crop calories.** In A2, 5,296 kg was harvested before arrival, but only 364 kg of food was in the store when the crew arrived, about 7% of harvest mass, with no one eating. That may be BioSim's harvest mass including inedible plant parts and water, or it may be another loss. A food ledger (harvest to biomass store to processor to food store to eaten, by crop and in calories) will tell, as E-279 did for water.
- **BioSim's crew intake is about 23% above the design's.** I have not changed it.

## Maturity
- **The rules are a FAIL** in six runs of one build under two conditions.
- **The Earth food correction is a source finding** confirmed by a daily check (16.4 kg = 54,257 kcal on Earth food alone).

## Files
- prereg_E282.md, FROZEN_HASHES_E282.txt, run_e282.py, server.py, pkg/ (config v0.6.4), dev_log_E282.md, results_E282.json, run_A1_r1..3.json, run_A2_r1..3.json, trace_E282_*.json, server logs.
