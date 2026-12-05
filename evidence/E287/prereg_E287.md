# E-287 preregistration: give BioSim's crops the design's light and the published carbon fraction

AI safety gate not passed; human review required (DR-25).
Date: 2026-12-04. Frozen before any confirmatory run. Hashes in FROZEN_HASHES_E287.txt.

## Plain-language summary
After E-284, sweet potato and peanut still grew about half of what the design expects, and dry bean grew more. The design takes each crop's daily light from NASA's growth table (DV-009 and DV-010, from SRC-03 Table 4-89).
- **Sweet potato:** the design plans 28 mol of light per m² per day over 12 hours. BioSim lights it at 432 µmol/m²/s for 12 hours, only 18.7 mol, which looks like a value meant for an 18-hour day.
- **Dry bean:** the design plans 24 mol over 18 hours; BioSim gives 36.
- **Peanut:** its light matches the design (27 mol). But BioSim's biomass carbon fraction is 0.60, while BVAD (Table 4-113) gives 0.50, and BioSim keeps 0.50 as a commented-out line.

This experiment sets those three values to the design's data and BVAD, and measures each crop's yield. Crop timings were checked and already match the design's cycles (sweet potato 85 days, peanut 104, dry bean 85), so they stay.

## Change [CL]
- fix8 jar = fix7 plus: SweetPotato PPF 432.1 to 648.15; DryBean PPF 555.55 to 370.37; Peanut BCF 0.60 to 0.50.
- These are three crop parameters on separate shelves, so each crop's response is measured on its own.
- Everything else is as in E-285 D1 and D2: design intake (scale 0.8665), XFRT, serving fix, CO2 allowance, v0.6.4.

## Arms
D1 (planting on arrival) and D2 (pre-planting 132 days), three runs each.

## Decision rules (written before the runs)
- **P1 (crop response):** mean sweet potato edible yield rises at least 25% over E-285 (same arms), peanut rises at least 10%, and dry bean falls. All three must hold.
- **H1:** at least 3 of the 5 main crops within 25% of the design's yield per m² per day, in every run.
- **H2:** in D1, the lowest Earth food left at the end is above the highest in E-285 D1 (697 kg), meaning the margin widened.
- **R1 to R6 per arm;** verdict PASS if all runs pass.

## Control
E-285 D1 and D2. Per-crop yields are recomputed from their server logs by the same code.

## Stated in advance
- **The model's lamp power is not limited,** so changing light does not change power use in BioSim. The design's lighting kW are not tested here.
- **Runs within an arm are near-identical.**
