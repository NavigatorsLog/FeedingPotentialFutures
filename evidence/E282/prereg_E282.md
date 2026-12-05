# E-282 preregistration: correct the Earth food calories, then compare planting on arrival with pre-planting

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E282.txt.

## Plain-language summary
While setting up this second look, I found that the model has been giving the crew far too much Earth food since E-277. BioSim treats an Earth food store as wheat, at 3,300 kcal per kg. My earlier conversion (C-271, from E-052) assumed 1,000 kcal per kg. So the 15,700 kg I entered held 51.8 million kcal, 3.3 times the design's 15.70 million. That is why half the Earth food was left over in E-280 and E-281, and it means the E-281 PASS was earned with too much food on board. This experiment fixes the entry and then asks the planned question: does pre-planting 132 days ahead feed the crew better than planting on arrival, and do BioSim's numbers agree with the desk model (E-258)?

## Changes [CL]
1. Correction, in both arms: the Earth food store is entered as design kcal / 3,300, which is 4,757.6 BioSim kg for 15.70 million kcal. It is typed cropType="WHEAT" explicitly (config v0.6.4). Nothing else in the model changes from E-281 (harvest fix, closed-loop O2 at 19.0 kPa, CO2 controller v2, make-up water, precursor mode for A2, fix4 jar).
2. Comparison: A1 plants P10 on arrival (no lead). A2 pre-plants 132 days ahead (DR-93). Three runs each.

## Instrument (fixed now)
- Primary: grown share by calories = 1 - (Earth store drop x 3,300) / (crew calories eaten), measured over mission days, from the crew caloriesConsumed counter.
  - Development checks: on Earth food alone the two counts agree (16.4 kg/d gives 54,257 kcal/d).
  - Before any harvest the share reads 0.25%.
- Secondary: the old share by food mass (grown_share_md200), kept for continuity.
- I state now that the "grown share" I reported from E-275 to E-281 was this mass share, not a calorie share.
- Also reported: BioSim's crew intake, about 3,617 kcal per person per day in development, against the design's 3,134. It is not changed here.
- The BioSim REST server runs on 127.0.0.1 for computation only.

## Decision rules (written before the runs)
- R1 to R6 as in E-281, on every run in both arms. Verdict PASS only if all six runs pass all six rules.
- H1: the A2 whole-stay calorie share is above A1 in every run (min A2 > max A1).
- H2 (agreement with the desk model, E-258): A1 within 5 points of 42.35%, and A2 within 5 points of 52.50%, in every run. The 5-point tolerance is my choice [CL].
- H3 (the 50% rule): A2 above 50% in every run (reported for A1 too).
- H4: the earliest A2 first death is later than the latest A1 first death (a run where all live counts as day 514).

## Control
- For the correction: E-281 O runs (the same A2 build with 3.3 times the Earth food).
- For the comparison: A1 against A2 within this experiment.

## Expectation stated in advance (not a rule)
With the correct Earth food and BioSim's higher crew intake, starvation late in the stay is likely in one or both arms. If so, R1 fails, and I report it as it lands.

## Replicates and maturity
- Three runs per arm. Runs of one build have been nearly identical, so the second look here comes from the different condition (A1 against A2) and from the comparison with the desk model, not from the repeats.
- Claims are made only where ranges do not overlap.
- The results are published whichever way they land.
