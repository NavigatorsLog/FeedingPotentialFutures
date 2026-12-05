# E-286 preregistration: how much intake margin does planting on arrival have?

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E286.txt.

## Plain-language summary
In E-285, planting on arrival (A1) kept all 15 crew alive at the design's planned intake of 3,134 kcal per person per day. The worst run ended with 533 kg of Earth food, about 1.76 million kcal. Spread over 15 people and 514 days, that is about 228 kcal per person per day of slack. BioSim's own formula says this crew needs 3,617. This experiment tests a prediction made from E-285's numbers: the crew live at 3,300 and do not all live at 3,617. If the prediction holds, the margin arithmetic is trustworthy and the planting-on-arrival plan has roughly 7% of intake headroom.

## Arms (everything as E-285 D1 except intake: fix7 jar, A1 no lead, CO2 allowance on, v0.6.4; three runs each)
- **M:** 3,300 kcal per person per day (food scale 3,300 / 3,617.2 = 0.9123), below the predicted break-even.
- **H:** 3,617 kcal (scale 1.0, BioSim's formula), above the predicted break-even.

## Prediction and decision rules (written before the runs)
- **Predicted break-even:** 3,134 + 1.76 million kcal / (15 x 514) = about 3,362 kcal per person per day, from the worst E-285 D1 run.
- **P1:** in arm M, all 15 crew alive at day 514 and Earth food left above zero in all three runs.
- **P2:** in arm H, at least one run ends with fewer than 15 alive.
- **The margin model counts as SUPPORTED only if P1 and P2 both hold.**
- **T16 (instrument check):** intake within 2% of the arm's need in every run where all crew live.
- **R1 to R6 per arm, reported.** Arm H is expected to fail R1, as predicted.

## Control
E-285 D1 (the same setup at 3,134 kcal): all alive, 533 to 697 kg of Earth food left.

## Stated in advance
- **The arithmetic ignores knock-on effects of eating more.** More waste and more CO2 from the crew, and slightly different stores, are not counted.
- **Runs within an arm are near-identical.**
