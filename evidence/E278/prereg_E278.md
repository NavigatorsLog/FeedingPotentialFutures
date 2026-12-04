# E-278 preregistration: crew food intake limit in BioSim calorie units (m2t_biosim v0.6.1)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Proceed".

## Basis
- **E-277:** total crew food intake stayed near 19 to 20 BioSim kg/d in every run since E-270. In BioSim units (1,000 kcal/kg for FoodStore food, C-271) that is about 1,330 kcal per person per day, and crews starved with Earth food still in store (E-277 WE r3).
- **The config's crew food limit** is 2 x crew x demand / 4.72 kcal/g / 24 h = 0.83 kg/h, which is 19.9 kg/d at the design's Earth-food energy.
- **The open question.** My reading of BioSim's FoodConsumerDefinition is that the limit applies per person per call, which would not bind. The totals say it binds. This test settles it by changing the limit.

## The change (one): v0.6.1
- **New limit:** the same formula at BioSim's 1 kcal/g, giving 3.92 kg/h per store.
- **Everything else as E-277 arm WE:** make-up water 59.8 kg/d; Earth food 15,700 BioSim kg; P10; 132-day lead; precursor mode; O2 line 46.9 mol/h; all BioSim fixes.

## Runs
- **F:** 3 full runs.
- **Control:** the three E-277 WE runs (reused).

## Pass rule (verdict), on every run (as E-277)
- R1: all 15 alive.
- R2: grown food rises, then falls.
- R3': O2 16 to 23 kPa while crew alive.
- R4: potable never zero.
- R5: CO2 at most 1.0 kPa while crew alive.

## Mechanism test T11
**CONFIRMED** if both hold for crew food intake over mission days 0 to 60 (total kg eaten per day, crew counters):
- at least 25 BioSim kg/d in every F run;
- under 22 kg/d in every E-277 WE run.

## Comparison (H1, frozen)
The limit change delays the first death if every F first death is later than every WE first death.

## Reported either way
- Intake.
- Alive at end.
- Death causes.
- Water.
- O2.
- Grown share (safe measure).
