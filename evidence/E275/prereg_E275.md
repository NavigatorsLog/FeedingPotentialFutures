# E-275 preregistration: a precursor mode for the model, then P10 with 132-day pre-planting again (3 runs)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
E-274: with 132 days of pre-planting, every crew died of thirst within a week of arrival. During the unattended precursor the model's life support ran as if crew were aboard:
- the habitat O2 feed raised habitat O2 to 147 kPa;
- the backup O2 generator and the crops drained the water (572 L potable at arrival);
- the crops emptied the CO2 store.

This is OI-328 (precursor needs unproven).

## The change set (precursor mode, active only before crew arrival) [CL]
1. **Habitat O2 feed off.** O2_To_Habitat is set to 0. Crop O2 still goes to O2_Store.
2. **Backup O2 generator off.** OGS_Backup water intake is set to 0.
3. **Precursor CO2 supply (config v0.5.2).**
   - A Mars_CO2_ISRU injector (up to 46.9 mol/h) draws from a 10,000,000 mol allowance store into CO2_Store.
   - The runner sets it each hour to keep CO2_Store near 5,000 mol (close to its 6,818 mol start).
   - It stands in for Mars-air capture. It is a model allowance, not a sized plant, and the amount used is reported.

At arrival all three return to normal (O2 feed 16.4 mol/h, generator on, ISRU off). Everything else is as E-274 arm B: P10, 132-day lead, the crew-arrival extension, controller v2, 46.9 mol/h CO2 supply and all three BioSim fixes.

The precursor water inventory is not changed. It is reported (potable and grey at arrival).

## Development (dev_log_E275.md)
A 2-day-lead check confirmed each switch: O2 feed 0 then 16.4, generator water 0 then 1, ISRU 10 then 0.

## Pass rule (verdict), on every run, over mission days (as E-274)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** CO2 at most 1.0 kPa while crew alive.

## Mechanism test T8: the precursor mode works
CONFIRMED if every run meets all three conditions:
- habitat O2 at arrival is 16 to 23 kPa;
- the CO2 store stays at or above 1,000 mol before arrival;
- growth-room CO2 is in band at least 90% of precursor hours.

## Comparison (H1, three runs per arm)
- **Control:** the three E-274 P10 A1 runs, reused.
- **Survival-safe measure:** grown share of food eaten to the earlier of mission day 200 or first death, only for runs reaching day 60.
- **Claims:**
  - pre-planting helps food only if every pre-planting run is above every control run;
  - the same test applies to first-death day.
