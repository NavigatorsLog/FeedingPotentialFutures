# E-276 preregistration: crop O2 return line at the design rate (m2t_biosim v0.5.3), with a check that the old cap was binding

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Proceed".

## Basis
- **E-275:** with precursor mode and P10 132-day pre-planting, two of three crews died of lack of oxygen on day 192. Habitat O2 fell from about day 160 to 3.5 kPa.
- **Inferred, not tested:**
  - the growth-room O2 return line (O2_From_Growth_Rooms) is capped at 19.2 mol/h, while the crew (16.4) plus the residue burner (8.5) need about 25 mol/h;
  - the backup O2 generator lacked water (potable about 15 L from day 60).

## The change (one): v0.5.3
- **New line maximum.** O2_From_Growth_Rooms goes to 46.9 mol/h.
- **Source [CL].** 46.9 mol/h equals the design CO2 supply (E-084) at a photosynthetic quotient of 1 (one O2 released per CO2 fixed).
- **Everything else as E-275.**

## Runs
- **B:** v0.5.3, 3 runs, P10, 132-day lead, precursor mode.
- **K:** one logged run of the E-275 setup (v0.5.2, 19.2 mol/h), recording hourly whether the line runs at its cap. It checks the inference; it is not part of the verdict.
- **Survival comparison:** against the three E-275 runs.

## Pass rule (verdict), on every B run (as E-275)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** CO2 at most 1.0 kPa while crew alive.

## Mechanism test T9
CONFIRMED if both hold:
- in K the 19.2 mol/h line runs at its cap in at least 10% of hours (it was binding);
- in every B run habitat O2 never falls below 16 kPa while crew are alive.

## Comparison (H1, frozen)
The O2 line delays the first death if every B run's first death is later than every E-275 run's.

## Reported either way
- Hours at cap.
- Growth-room O2 high point.
- Water at arrival.
- Grown share (safe measure).
- First-death causes.
