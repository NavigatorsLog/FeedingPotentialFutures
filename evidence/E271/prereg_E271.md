# E-271 preregistration: BioSim loader fix so the food processor's water outlet works

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
- **E-268 to E-270:** the food processor's water output was logged with no connected store. E-269 estimated up to 48 L/d of harvested-plant water lost this way.
- **Development (dev_log_E271.md):**
  - BioSim's schema (etc/schema/simulation/Food.xsd) requires a `waterProducer` on every FoodProcessor.
  - The loader (`SimulationInitializer.configureSimBioModule`) has no `waterProducer` case, so the element is silently ignored and produced water goes nowhere.
  - **Fix:** add the case, mirroring `greyWaterProducer` with the generic WaterStore type (biosim_waterproducer_fix.patch).
  - **Check:** outlet connected to Grey_Water_Store after the fix, none before. BioSim tests 5 of 5 pass.

## The change (one)
- **The loader fix only.** Everything else is as E-270: the food-store fix, the exp fix, the dehumidifier at 70% RH, the DR-71 condensate loop, the v0.5.0 config (655d5abe), and the same lagging CO2 controller.
- **Config unchanged.** The processor water goes to Grey_Water_Store, as v0.1 already declared.

## Pass rule: B0, full 513.75 days (as E-266 to E-270)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** habitat CO2 at most 1.0 kPa while crew alive.

## Mechanism test T5 (reported separately)
CONFIRMED if the food processor returns at least 100 L of water to the grey store over days 0 to 165.

## Control
**C1:** the E-270 build, without the loader fix. Processor water returned must be 0 L over days 0 to 165.

## Reported either way
- First death day and cause.
- Water stores.
- Grown share of food eaten.
- The water loss per day, compared with E-269.
