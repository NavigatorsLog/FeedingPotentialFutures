# E-261 preregistration: connect the BioSim air loop so the crew can breathe and the crops get CO2

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before any change was run. Christopher: "Proceed" (step 2 of docs/BioSim_and_end_to_end_plan_v1.md). Basis: E-260 (the crew die of lack of oxygen at tick 341; the crops die of low CO2 at day 0).

## What changes (m2t_biosim v0.2.0; everything else stays v0.1.2, still crop plan P9, start-up A1)

| Link | Module | Rate |
|---|---|---|
| CO2 to the crops | Injector: CO2_Store to Greenhouse_Environment | 19.2 mol/h, the crops' design uptake of 20.3 kg CO2 a day (E-190) |
| O2 from the crops | Accumulator: Greenhouse_Environment to O2_Store | 19.2 mol/h (one O2 per CO2 taken up) [CL] |
| O2 to the crew | Injector: O2_Store to Habitat_Environment | 16.4 mol/h, 15 crew at 0.84 kg O2 per person per day [CL]. The existing OGS backup still makes O2 from water |
| Residue to CO2 | Incinerator: Dry_Waste_Store plus O2_Store to CO2_Store | Sized for 9.0 kg CO2 a day (E-190) |
| Starting CO2 store | CO2_Store | 300 kg (6,818 mol), the store in E-217 |

The rates are design values. They are not tuned to make the run pass.

## Development rule
Up to 5 development iterations are allowed, to make the configuration load and run. Each is logged in dev_log_E261.md with what changed and why. A change may fix wiring, units or capacities, using numbers from the design documents only. No change may alter BioSim's crop or crew models, or tune a rate toward the pass rule. After development the configuration is frozen and hashed, then run once for the verdict.

## Pass rule (nominal case B0, the full 513.75 days), all must hold
1. All 15 crew alive at the end.
2. The crops grow: crop biomass above zero, and grown food reaches the crew (the Grown_Food_Store level rises at some point).
3. Habitat oxygen partial pressure stays between 16 and 23 kPa. It starts at 19.2 kPa (34% of 56.5 kPa).
4. Potable water never reaches zero.

## Decoy (D2)
The same frozen configuration with crop lighting off for the whole stay. The crops must fail (no grown food), while the nominal run grows.

## Reported either way
- O2 and CO2 trajectories, Earth food eaten, grown food, and the whole-stay grown share.
- The grown share is compared with E-047's closed form for P9 with start-up A1 (40.8%). The comparison is not deciding; the two models differ in their crop models.
