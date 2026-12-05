# E-290 report: without a CO2 supply, the unattended greenhouse starves and pre-planting loses its advantage; it needs about 1.4 t of CO2 over 132 days

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E290.md (b2563d84), frozen before the runs together with the runner, jar, model and parameters (FROZEN_HASHES_E290.txt).

**Verdict:**
- **Rules:** PASS (all six, three runs).
- **T19 CONFIRMED:** the stand-in was off.
- **H1 FALSE:** the precursor greenhouse ran short of CO2.
- **H2 FALSE:** the crop share fell well below E-289.

## In plain words
- **The setup.** With no Mars-air CO2 at any time, the pre-planted greenhouse has only its starting store of about 300 kg of CO2. The residue route can't help until harvests begin.
- **The store runs dry** and the growth rooms sit below BioSim's 400 ppm floor for 48% of the 132-day precursor.
- **The cost.** Food waiting for the crew at arrival falls from about 640 kg to 154 to 180 kg. Over the stay the crops supply 40 to 49% of calories, against 56 to 60% with a precursor CO2 supply. That is below the 50% rule and no better than planting on arrival (43 to 47%).
- **Everyone still lives,** with 409 to 1,000 kg of Earth food left at the end (1,585 to 1,833 with the supply). Water also ran lower: the lowest potable level was 3,537 to 7,258 L.
- **The number this gives OI-328.** In E-289 the precursor drew about 1.4 t of CO2 over 132 days, about 10.5 to 11.1 kg a day. The unattended greenhouse needs that from somewhere: Mars-air capture running unattended, or about 1.4 t of CO2 delivered with the greenhouse.
- **Without it, pre-planting buys almost nothing.** The design's 50% grown-food claim for pre-planting (DR-93) depends on that supply.

## Results
| Run | Alive at end | Rules | Precursor hours below 400 ppm | Food in store at arrival | Crop share, whole stay | Earth food left | Lowest potable |
|---|---|---|---|---|---|---|---|
| r1 | 15 | PASS | 47.9% | 154 kg (E-289 660) | 40.5% (E-289 56.6%) | 409 kg (1,585) | 3,537 L |
| r2 | 15 | PASS | 47.9% | 157 kg (619) | 40.9% (59.9%) | 440 kg (1,823) | 4,297 L |
| r3 | 15 | PASS | 47.6% | 180 kg (613) | 48.6% (60.0%) | 1,000 kg (1,833) | 7,258 L |

- **Mission hours below 400 ppm:** 7 to 17%. The residue route recovers but does not fully catch up, because the planting cycles were disrupted.
- **CO2 store:** fell to 0 in every precursor.
- **Stand-in store:** stayed at 10,000,000 mol in every run (T19).
- **Deaths:** none logged.

## What this means
- **For OI-328 (unattended precursor greenhouse).** Add a CO2 supply requirement of about 10.5 to 11 kg a day, or about 1.4 t over 132 days, alongside the water, power and harvest-handling needs already listed.
- **For DR-93 (pre-planting).** Its benefit depends on that supply. Without it, pre-planting performs like planting on arrival in this model.
- **For the simulation deliverable (D6).** The model is now free of stand-ins in every phase. It shows where the design depends on an unproven precursor capability, which is what a model should do. D6 remains a candidate PASS pending your review.

## Files
- prereg_E290.md, FROZEN_HASHES_E290.txt, run_e290.py, server.py, pkg/ (config v0.6.5), dev_log_E290.md, results_E290.json, run_D2_r1..3.json, trace_E290_*.json, server logs.
