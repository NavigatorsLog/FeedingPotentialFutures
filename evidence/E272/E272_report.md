# E-272 report: a better CO2 controller, three runs per arm

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E272.md (1d6f76e8), frozen before the runs with the runner and model (FROZEN_HASHES_E272.txt).

**Verdict: FAIL, as preregistered** (every run). **Mechanism test T6: NOT CONFIRMED.**
- **Controller v2 doubles the time in band:** 69% of hours, against 33% for v1. The rule was at least 90%.
- **The limit is the CO2 injector's 19.2 mol/h ceiling, not the controller.** A post-hoc run shows the crops want about 31 mol/h from about day 83, while the CO2 store holds plenty (about 39,000 mol).

## In plain words
- **The new controller tops up what the crops used in the last hour as well as what is missing.** That holds CO2 at the target until about day 83.
- **After that, the crops are big enough to use CO2 faster than the injector can deliver.** The injector is capped at 19.2 mol per hour, a value set in model version 0.2. So CO2 slides to about 730.
- **The CO2 is there in the store;** it just cannot be delivered fast enough.
- **With three runs each, the crew's death day does not differ between the controllers.** All six runs end in starvation between days 228 and 241.

## Runs
| Run | Controller | In band, days 0 to 120 | Lowest CO2 | First death | Cause | Grown share eaten |
|---|---|---|---|---|---|---|
| A r1 | v1 | 33.3% | 560 | 235 | starvation | 15.3% |
| A r2 | v1 | 33.3% | 573 | 236 | starvation | 14.8% |
| A r3 | v1 | 33.3% | 576 | 238 | starvation | 14.9% |
| B r1 | v2 | 69.3% | 733 | 234 | starvation | 16.3% |
| B r2 | v2 | 69.3% | 733 | 241 | starvation | 18.5% |
| B r3 | v2 | 69.3% | 733 | 228 | starvation | 15.6% |

- **In-band share is identical within each arm.** CO2 control is deterministic here; the crew side is where runs vary.
- **First-death ranges overlap** (A 235 to 238, B 228 to 241), so no survival difference is claimed.
- **Grown share** is a little higher with v2 (15.6 to 18.5% against 14.8 to 15.3%). The ranges do not overlap, but the difference is small.
- **R1, R3' and R4 failed in every B run.** R2 and R5 passed (CO2 at most 0.26 kPa while alive). O2 fell below 16 kPa in all runs (15.7 to 15.9 minimum).

## Control
- **Every v1 run was under 50% in band (33.3%).** PASS; this reproduces E-269.

## Post-hoc diagnosis (not part of the verdict)
One v2 run to day 110:

| Day | CO2 | Rate wanted | Rate set | CO2 store |
|---|---|---|---|---|
| 70 | 1,200 | 15.7 | 15.7 | 35,129 |
| 80 | 1,199 | 18.4 | 18.4 | 36,518 |
| 90 | 761 | 30.3 | 19.2 | 37,418 |
| 100 | 752 | 30.6 | 19.2 | 38,286 |
| 110 | 742 | 31.0 | 19.2 | 39,153 |

- **The cap bound in 647 of 720 hours after day 80.**

## Next [CL]
- **E-273:** raise the CO2 injector's ceiling to the design's CO2 supply rate (E-188 HOLD 41), with controller v2. One change, three runs.
- **Then P10 and pre-planting,** with replicates.
