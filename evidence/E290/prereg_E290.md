# E-290 preregistration: can the residue route carry the unattended greenhouse without any Mars-air CO2?

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E290.txt.

## Plain-language summary
E-289 removed every CO2 stand-in after the crew arrive. Pre-planting still used one before arrival: a Mars-air CO2 supply that kept the CO2 store near 5,000 mol through the 132-day unattended precursor. The design's precursor greenhouse is still unproven (OI-328). This experiment switches that supply off for the whole run. The crops then have only the starting CO2 store (6,818 mol) and the residue route, which only starts once the first harvests come in. The question is whether the unattended greenhouse starves of CO2 before residue arrives, and what that does to the stay.

## Change (one change) [CL]
- **Mars_CO2_ISRU set to 0 from tick 0 for the whole run.** Its default config rate would otherwise run it at 46.9 mol/h. Everything else is as E-289 D2: fix10, v0.6.5, design intake, pre-planting 132 days, three runs.
- **Planting on arrival (D1) is not rerun;** it has no precursor and was already free of the stand-in in E-289.

## Instrument (fixed now)
- **As E-289, plus:**
  - growth-room CO2 below 400 ppm as a share of precursor hours;
  - Mars_CO2_ISRU_Store level at the end (starts at 10,000,000 mol, so an unchanged level proves no draw);
  - each crew death's cause and logged risk, read from the BioSim server log.
- **Death-cause rule, stated now:** R1 counts every death whatever its cause. Causes are reported beside it. A death logged at a risk of 0.001% or less with intake at need is labelled "background risk" in the report, but still counts for R1.

## Decision rules (written before the runs)
- **T19:** Mars_CO2_ISRU_Store unchanged at the end in every run (the stand-in was really off).
- **H1:** precursor hours with growth-room CO2 below 400 ppm at most 1%, in every run.
- **H2:** whole-stay calorie share no more than 2 points below the same run in E-289 D2 (55.7 to 60.0%).
- **R1 to R6;** verdict PASS if all three runs pass.

## Control
E-289 D2 (the same, with the precursor stand-in).

## Expectation stated in advance (not a rule)
I expect the precursor to run short of CO2 for some weeks, because the starting store is about 300 kg of CO2 and the crops draw several kg a day before any residue exists. If so, seedlings die and the crop share falls. That would size what the unattended greenhouse needs (OI-328).
