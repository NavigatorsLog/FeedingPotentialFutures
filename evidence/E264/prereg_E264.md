# E-264 preregistration: give the model water for BioSim's crop-shelf reservoirs (m2t_biosim v0.4.0)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Continue". Basis: E-263 addendum A.
- **BioSim's fixed reservoirs.** BioSim's crop shelves hold a fixed 50 L of water per m2 of crop area: 16,996 L for P9's 339.9 m2.
- **The design.** The design's root-zone solution is 3 L/m2 (E-206) [CL].
- **The shortfall.** The model starts with only 15,000 L in all, so the shelves absorb more water than exists.

## The change
Starting grey water rises from 5,000 L to 21,996 L. The extra 16,996 L is labelled a **BioSim shelf-reservoir allowance**: a model artifact, not design water. It sits in BioSim's crop shelves, which the design does not have at this volume. The grey store's capacity rises from 20,000 to 40,000 L so the level fits. Everything else stays v0.3.0 (E-262).

The figure is BioSim's own constant multiplied by the model's crop area. It is not tuned to pass.

## Pass rule (nominal case B0, the full 513.75 days), all must hold, as in E-262
1. All 15 crew alive at the end.
2. Crops feed the crew: the Grown_Food_Store level rises, then falls on some day.
3. Habitat O2 between 16 and 23 kPa.
4. Potable water never zero.
5. Habitat CO2 at most 1.0 kPa.

## Controls
- **C1:** the same frozen configuration without the allowance (that is, v0.3.0) must still die of thirst, as in E-262. This shows the allowance is what changes the outcome.
- **D2:** crop power off all stay must grow no food.

## Reported either way
- Earth food eaten and grown food.
- O2, CO2, humidity and potable ranges.
- Deaths with causes.
- The grown share, compared (not deciding) with E-047's 40.8%.

If R1 to R5 pass, this is still P9 with start-up A1; the next step updates the model to P10 and pre-planting.
