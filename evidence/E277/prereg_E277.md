# E-277 preregistration: make-up water at the ConOps figure, and Earth food in BioSim calorie units (two arms, 3 runs each)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
- **E-276:** water at arrival decided survival (0 L in one run), and an oxygen deficit followed once drinking water hovered near 15 L, because the backup O2 maker needs water. The model has no make-up water, while the design plans 60 kg/d (C-290). The ConOps figure is 59.8 kg/d (C-275, E-052 A2).
- **Found while preparing (catalog, E-052):**
  - **C-271:** BioSim counts untyped food at 1,000 kcal/kg, but the design's Earth food is 4,723 kcal/kg. The model loads 3,324 design-kg, which gives the crew about 21% of the design's Earth calories (3.3 Mkcal against 15.7 Mkcal).
  - In every run since E-270, Earth food ran out around mission day 204, at about 16 BioSim kg/d, the draw C-271 recorded. The starvation deaths since E-270 are therefore largely this units error.
  - **Earlier records, linked here:**
    - E-270's food-store fix rediscovered C-270 (E-052 A1, already drafted as issue 4 in Christopher's drafts Doc).
    - E-266's dehumidifier trigger is C-269.
    - E-268's injector type rule is C-280.

## Arms (both P10, 132-day lead, precursor mode, O2 line 46.9 mol/h, all fixes; everything else as E-276 B)
- **W: make-up water only (config v0.6.0).**
  - A Mars_Water_Makeup injector adds 2.4917 L/h (59.8 kg/d) to Potable_Water_Store from a 10,000,000 L allowance store. It runs the whole time, precursor included.
  - It is a stand-in for Mars water supply, not a sized plant [CL]. Potable was chosen because the crew and the O2 maker draw it [CL].
- **WE: W plus Earth food in BioSim calorie units.** Earth_Food_Store level = 3,323.93 design-kg x 4.7234 = 15,700 BioSim kg (C-271).
- **Comparison:** the three E-276 B runs (no make-up, design-kg Earth food).

## Development (dev_log_E277.md)
- Injector moves 2.4917 L/h in and out.
- The WE Earth store loads at 15,700.

## Pass rule (verdict), per arm, on every run (as E-276)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** CO2 at most 1.0 kPa while crew alive.

## Mechanism test T10
CONFIRMED if, in every W run:
- potable never reaches zero over the mission days;
- habitat O2 stays at or above 16 kPa while crew are alive.

## Comparisons (H1, frozen, non-overlap of first-death days)
- Make-up water delays the first death (W against E-276 B).
- Earth food in calorie units delays it further (WE against W).

## Reported either way
- Grown share (safe measure).
- Alive at end.
- Death causes.
- Water and Earth food over the stay.
