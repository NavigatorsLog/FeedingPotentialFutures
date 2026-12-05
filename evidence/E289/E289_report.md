# E-289 report: with BioSim's water-creating bug fixed, the design's residue route feeds the crops' CO2 and the oxygen shortfall appears as the design predicted

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E289.md (2822079d), frozen before the runs together with the runner, jar, patch, model and parameters (FROZEN_HASHES_E289.txt).

**Verdict:**
- **Arms:** D2 (pre-planting) PASS. D1 (planting on arrival) FAIL: one crew member died in one run, from a background random-death risk in BioSim, not from a shortage.
- **Checks:** T18 CONFIRMED (ledgers close exactly), T17 CONFIRMED, H1 TRUE, H2 TRUE.

## In plain words
- **The water bug is fixed.** BioSim's biomass store no longer creates water when it splits harvests.
  - The processor's returned water now equals the water in the inedible harvest, and the residue equals the inedible dry matter (both ratios 1.00 in every run).
  - Residue comes to 7.9 to 11 kg dry a day, against the design's 6.88.
- **The design's residue route now supplies the crops' CO2 by itself.** No stand-in after arrival, growth rooms never below 400 ppm, and crop calories of 24,400 to 26,500 kcal a day (design 24,794).
- **The oxygen shortfall the design predicted shows up.** Counting crop oxygen, crew use and the oxygen burned with the residue, the food system is short 1.8 to 4.2 kg of O2 a day.
  - E-193's desk analysis gave -5.19 kg a day; E-020 found the crops cover 88% of the need.
  - This is a third, independent look agreeing on the sign and roughly the size. The design meets the gap with habitat O2 make-up (IR-10).
- **Survival:**
  - **Pre-planting:** all 15 crew lived in all three runs, ending with 1,585 to 1,833 kg of Earth food.
  - **Planting on arrival:** two runs kept all 15. In the third, one crew member died on day 332 "of starvation". On that day the crew ate exactly their full need, with 1,950 kg of Earth food in store. BioSim's death check carries a floor risk of about 1 in a million per person per hour even with no shortfall. Over a 514-day stay that is about 0.18 expected deaths per run, roughly one run in six. The preregistered rule counts it, so D1 is a FAIL.
- **The created water was not large.** Lowest potable water was 6,032 to 10,698 L, against 8,833 to 9,972 L with the bug, mixed with no systematic drop. So earlier water margins were not much inflated.

## Results
| Run | Alive at day 514 | Rules | Crop kcal/day | Residue made / burned (kg/day) | O2 balance (kg/day) | Lowest potable | Earth food left | Crop share, whole stay |
|---|---|---|---|---|---|---|---|---|
| D1 r1 | 14 (death day 332, background risk) | R1 fail | 26,524 | 8.74 / 9.22 | -3.06 | 9,972 L | 972 kg | 47.1% |
| D1 r2 | 15 | PASS | 26,521 | 8.74 / 9.22 | -3.38 | 9,972 L | 806 kg | 46.0% |
| D1 r3 | 15 | PASS | 24,630 | 7.88 / 8.37 | -1.83 | 6,412 L | 614 kg | 43.4% |
| D2 r1 | 15 | PASS | 24,386 | 9.78 / 10.36 | -2.31 | 6,032 L | 1,585 kg | 56.6% |
| D2 r2 | 15 | PASS | 25,307 | 10.88 / 11.44 | -4.14 | 10,698 L | 1,823 kg | 59.9% |
| D2 r3 | 15 | PASS | 25,606 | 10.96 / 11.50 | -4.21 | 10,696 L | 1,833 kg | 60.0% |

- **Ledgers:** processor water out against inedible water harvested, and residue against inedible dry harvested, are 0.998 to 1.000 in every run.
- **Oxygen breakdown:** crop O2 is 19.7 to 22.1 kg a day, crew 12.5 to 12.8 and oxidizer 9.4 to 12.9.
- **Air:** habitat O2 and CO2 stayed within the rules throughout.

## What this means
- **Every stand-in for CO2 after arrival is gone.** What remains in the model: make-up water (the design plans it, C-290), precursor-phase CO2 before arrival (OI-328, the unattended greenhouse), the hourly O2 and CO2 controllers, the design-intake scale, and seven BioSim fixes plus three parameter alignments, all recorded.
- **The oxygen make-up the model needs is now visible and agrees with the design's** IR-10 habitat O2 supply. In the model it comes from the O2 maker and the store, which is now drawn down rather than spilling.
- **Background deaths.** BioSim gives a small background death risk per person per hour. Future preregistrations should log the cause of each death and say in advance how a floor-risk death with no shortfall is counted [CL, proposal]. I have not reinterpreted this experiment's rule.

## Files
- prereg_E289.md, FROZEN_HASHES_E289.txt, biomass_store_water.patch, run_e289.py, server.py, pkg/ (config v0.6.5), dev_log_E289.md, results_E289.json, run_D{1,2}_r1..3.json, trace_E289_*.json, server logs.
