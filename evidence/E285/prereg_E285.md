# E-285 preregistration: fix BioSim over-serving food, then feed the crew the design's intake

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E285.txt.

## Plain-language summary
E-284 left the crew eating about 23% more than the design plans. Working on that, I found two separate things.
1. **A BioSim bug.** When a crew member eats, BioSim asks each food store in turn (grown food first, then Earth food) for the crew member's full need, not for what is still missing. So whenever grown food covers part of a meal, Earth food serves a whole meal on top. In development, crews ate 4,473 kcal a day against a need of 3,134. With the fix (each store asked only for the remainder), intake equals need exactly: 3,134.27 against 3,134.29, and 3,617.16 against 3,617.2.
2. **An intake difference.** BioSim's own crew energy formula, with our activity schedule and crew (age 40; 75 kg men, 65 kg women), gives 3,617 kcal per person per day. The design's menu plans 3,134 (a 3,020 kcal base meeting the nutrition standard, plus EVA days; C-246, E-213). To test the design, the model has to feed what the design plans. A food-only scale (0.8665) does that and leaves BioSim's oxygen and water use unchanged.

## Arms (fix7 jar = E-284's XFRT fix + serving fix + food-scale switch; CO2 allowance on; v0.6.4; three runs each)
- **F:** serving fix only, BioSim intake (scale 1.0), pre-planting (A2). One change against E-284 X.
- **D2:** design intake (scale 0.8665), A2. One change against F.
- **D1:** design intake, planting on arrival (A1, no lead). One change against D2.

## Instrument (fixed now)
As E-284: calorie share, crop kcal/day, first death, Earth food left, CO2 allowance, R1 to R6. Intake is the crew caloriesConsumed per person-day over the mission.

## Decision rules (written before the runs)
- **T15 (instrument check):** intake within 2% of the arm's need in every run where all crew live.
- **H1 (serving fix):** F's earliest first death is later than E-284's latest (440), or all F crews live.
- **H2:** all 15 crew alive at day 514 in all three D2 runs (design intake, pre-planting).
- **H3:** all 15 alive in all three D1 runs (design intake, planting on arrival).
- **Verdict per arm:** PASS if all three runs pass R1 to R6.
- **Reported:** calorie share against the desk model (E-258: A1 42.35%, A2 52.50%), Earth food left at the end, CO2 allowance per day.

## Stated in advance
- **The scale changes the model to match the design's number. It does not show the design's number is right for a Mars crew.** BioSim's formula gives about 15% more. If D2 or D1 live only at the design intake, the margin is the gap between the two intakes, and I will report it that way.
- **Stand-ins remain:** the CO2 allowance and make-up water.
- **Runs within an arm are near-identical.** The three arms are three different conditions.
