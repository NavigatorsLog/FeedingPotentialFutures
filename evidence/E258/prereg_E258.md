# E-258 preregistration: does the current design meet the 50% rule over the whole stay?

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before any run. Christopher: "Proceed" (readiness gate and start-up rerun).

## Question
The challenge rules (docs/Mars_to_Table_rules_extract_2026.md) say Earth food must be less than half of the food system's calories. The Mission Scenario wording covers the whole stay; the Table 3 wording covers the meal plan, which already passes (52.56%, E-215). The baseline start-up (DR-09, REQ-034) is path A1: the crew plants on arrival and bridges with Earth food. On P9 that gave 40.8% grown over the stay (E-047). That has not been rerun on the current crop baseline P10 (CQ-20).

## Instrument (fixed now)
- E-047's closed form, unchanged except that the crop grams are P10's (E-213 option O1, DR-87).
- Growth periods are E-047's frozen BVAD values. Demand is 3,020 kcal plus EVA energy (3,134.3 kcal per person per sol), as in E-047 and E-213.
- An independent check (check_e258.py, adapted from E-047's) simulates the weekly cohorts day by day from the SQLite food database, sharing no code with the run.

## Controls
- **K1 (known answer):** on the P9 grams the script reproduces E-047's S0 of 40.8% within 0.1 point.
- **C1:** steady daily grown energy equals 1,645.5 kcal within 0.5%.
- **C2:** the independent simulation agrees with S0, S1 and the S2 lead's share within 1 point.

## Predictions
- P1: S0 is 41.0 to 44.0%.
- P2: the S2 lead is 60 to 100 days.
- P3: S1 is 52.0 to 53.0%.

## Decision rule
- **R1:** under the Mission Scenario reading, the baseline A1 passes only if S0 is above 50%. If it does not, the result is recorded as a gap in the readiness gate, with the options it implies:
  - path A2 (pre-planting);
  - more growing capacity, at the scale factor reported;
  - or a clarification from the challenge of which reading applies.

Either way the result is reported.
