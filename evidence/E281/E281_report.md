# E-281 report: a closed-loop oxygen feed holds the habitat at 19 kPa

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E281.md (c4655d5f), frozen before the runs together with the runner, model, parameters and jar (FROZEN_HASHES_E281.txt).

**Verdict: PASS. All six preregistered rules hold in all three runs, the first all-rules PASS for the full BioSim model of the design. Mechanism CONFIRMED (T13). H1 TRUE.**

## In plain words
- **The oxygen slide is fixed.** The model used to feed the habitat a fixed 16.4 mol of oxygen an hour. The crew use 16.65, so the air lost about a quarter of a mole an hour. Now the feed tops up to 19.0 kPa each hour, and habitat oxygen stays between 18.8 and 19.2 kPa for the whole 514 days.
- **All 15 crew lived to the end in all three runs.** Water stayed above 8,880 L, and grown food was about 40% of what the crew ate to day 200, as in E-280.
- **The cause matched the prediction.** The crew's measured extra use (0.245 mol/h above the fixed feed) equals the E-280 slide (about 0.244 mol/h).
- **Oxygen never went near the fire-trip limit:** the maximum was 34.0% against the 35.0% trip.

## Decision rules against outcomes
| Rule | r1 | r2 | r3 |
|---|---|---|---|
| R1 all 15 alive at end | pass | pass | pass |
| R2 grown store rises and falls | pass | pass | pass |
| R3prime habitat O2 16 to 23 kPa while alive | pass (18.77 to 19.21) | pass | pass |
| R4 potable never zero | pass (min 8,900 L) | pass (8,882) | pass (11,730) |
| R5 habitat CO2 at most 1.0 kPa | pass (0.20) | pass (0.20) | pass (0.26) |
| R6 habitat O2 at most 35.0% by volume | pass (33.97%) | pass | pass |
| T13 crew use minus 16.4 in 0.183 to 0.305 mol/h | 0.245 | 0.245 | 0.245 |

## Against the control (E-280 H, fixed 16.4 mol/h feed)
| Measure | E-280 r1 / r2 / r3 | E-281 r1 / r2 / r3 |
|---|---|---|
| Lowest habitat O2 (kPa) | 11.70 / 11.70 / 11.70 | 18.77 / 18.77 / 18.77 (H1 TRUE; no overlap) |
| Alive at end | 15 / 15 / 15 | 15 / 15 / 15 |
| Lowest potable (L) | 8,810 / 8,913 / 11,730 | 8,900 / 8,882 / 11,730 |
| Grown share to day 200 | 0.396 / 0.398 / 0.404 | 0.398 / 0.398 / 0.406 |
| Mean O2 feed (mol/h) | 16.4 (fixed) | 16.64 |

## Two honest limits on this PASS
1. **The three runs are not three independent looks.**
   - r1 and r2 agree to many decimal places, and 16 of 30 summary fields are identical. Run r3, which ran alone, differs mainly in growth-room CO2 control (22% of hours in band against 77%).
   - The model's run-to-run spread has almost vanished now that water is not on a knife edge.
   - So "3 of 3" here is closer to one look than to three. This PASS stays at maturity 1, observed in this build.
   - A second independent look needs a different condition, for example the planned step-3 rerun or a stress case, not a repeat.
2. **The growth rooms hold almost no oxygen.**
   - The model's oxygen collector (O2_From_Growth_Rooms, up to 46.9 mol/h) empties the growth-room air to about 0.1% O2 within the first month of the precursor, and it stays there.
   - BioSim's crops do not react to oxygen, so nothing in these runs fails. Real plants respire oxygen at night and roots need it, though.
   - This is a model limit the result does not test. It was present in earlier runs too.
   - Once the oxygen store fills (about mission day 80), the surplus is spilled from the store, which in practice means vented.

## What this means for the deliverable (readiness D6)
- **The model now runs the design end to end in BioSim and passes all six rules in one build.** The rules cover crew alive, food grown and eaten, water, CO2 and O2.
- **The build still rests on allowances and runner-side controls,** each recorded:
  - make-up water (C-290);
  - a Mars-air CO2 stand-in;
  - precursor mode;
  - hourly CO2 and O2 controllers;
  - five BioSim source patches.
- **I am keeping D6 at PARTIAL [CL],** pending a second independent look and your human review.

## Still open
- **Growth-room O2 floor** (above).
- **Growth-room CO2 band** varies (22 to 77% of mission hours in band).
- **Uncounted crop uptake** (E-279).
- **Grown share is about 40%,** against the E-258 design figure of 52.5%.
- **Why r3 differs** when it runs alone (possibly thread timing inside BioSim; not checked).

## Files
- prereg_E281.md, FROZEN_HASHES_E281.txt, run_e281.py, server.py, pkg/ (config v0.6.3), dev_log_E281.md, results_E281.json, run_O_r1..3.json, trace_E281_O_r1..3.json, server logs.


## Addendum, 2026-12-04 (E-282)
~~Verdict: PASS ... the first all-rules PASS for the full BioSim model of the design.~~ The PASS holds as a check of the model's air and water loops (the oxygen shortfall and closed-loop feed, T13, stand). It is withdrawn as a design result: these runs gave the crew 3.3 times the design's Earth food (BioSim counts the Earth store as wheat at 3,300 kcal/kg; C-271 assumed 1,000). With the Earth food corrected (E-282), every crew starves after about day 336. The "grown share" here is by food mass, not calories.
