# E-270 preregistration: BioSim food-store copy fix (grown food becomes edible)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
- **E-268 and E-269:** the crew never ate grown food. In E-269, 324 kg sat in store on day 165 while Earth food was eaten.
- **Development (dev_log_E270.md; not evidence):**
  - At day 90 the crew's food intake from Grown_Food_Store was exactly 0, with 93.6 kg in it.
  - **The cause, a BioSim aliasing bug.** `FoodStore.addFoodMatterMass` stores the incoming FoodMatter object itself. `addFoodMatterArray` then subtracts the added mass from that same object, so the stored item drops to 0 kg while the store level still counts it.
  - Earth food is loaded by `setInitialLevel`, which makes its own item, so it is unaffected.

## The change (one)
- **The fix:** biosim_foodstore_fix.patch, one line: `currentFoodItems.add(cloneMatter(pMatter));`.
- **Everything else as E-269:** v0.5.0 config (655d5abe), the exp fix, dehumidifier at 70% RH, the DR-71 condensate loop, and the same lagging CO2 controller, deliberately unchanged.
- **BioSim tests** on the fixed build: 5 of 5 pass.

## Pass rule: B0, full 513.75 days (as E-266 to E-269)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** habitat CO2 at most 1.0 kPa while crew alive.

## Mechanism test T4 (reported separately)
CONFIRMED if both hold:
- the crew eat at least 100 kg of grown food over days 0 to 165, where grown eaten = total food mass eaten (crew counters) minus the fall in Earth food;
- the Grown_Food_Store level falls on at least one day.

## Control
**C1:** the same, without the fix (E-269's build). Grown food eaten over days 0 to 165 must be under 5 kg.

## Prediction, not a rule [CL]
- T4 confirmed.
- Survival still limited by water (E-269: thirst on day 168), because the food fix does not touch the water losses.

## Reported either way
- First death day and cause.
- Grown share of food eaten.
- Earth food left.
- Water stores.
