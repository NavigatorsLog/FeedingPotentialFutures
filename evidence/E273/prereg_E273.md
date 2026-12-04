# E-273 preregistration: CO2 injector at the design supply rate (m2t_biosim v0.5.1), controller v2, 3 runs

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Continue".

## Basis
- **E-272:** controller v2 held growth-room CO2 in band for 69% of hours. A post-hoc run showed the 19.2 mol/h injector maximum binding from about day 83, when the crops wanted about 31 mol/h; the CO2 store was ample.

## The change (one)
- **New injector maximum.** CO2_To_Growth_Rooms goes to 46.9 mol/h. Controller v2's limit follows it.
- **Source of 46.9.** The design CO2 supply in E-084 (R3): 4 growth modules x restriction-orifice nominal flow 0.516 kg/h (Cd 0.62) = 2.064 kg/h.
- **Choice [CL].** E-084 also gives an upper bound of 2.83 kg/h at Cd 0.85; I chose the nominal flow over that bound.
- **Everything else as E-272 arm B.** BioSim with all three fixes and the dehumidifier setpoint; controller v2.

## Runs
- **Arm B:** 3 replicate full-stay runs at 46.9 mol/h.
- **Control arm:** the 3 E-272 v2 runs. They used the same build, controller and settings, with 19.2 mol/h; they are reused, not rerun, as declared here.

## Pass rule (verdict), on every run
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** CO2 at most 1.0 kPa while crew alive.

## Mechanism test T7
CONFIRMED if, in every run, growth-room CO2 seen by the crops is within 1,000 to 1,400 umol/mol in at least 90% of hours over days 0 to 120.

## Reported either way
- **Survival and grown share per arm,** as mean and range. A difference is claimed only if the ranges do not overlap.
- **Hours at the new maximum.**
