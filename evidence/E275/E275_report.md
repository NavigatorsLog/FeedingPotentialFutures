# E-275 report: a precursor mode for the model; P10 with 132-day pre-planting again

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E275.md (896f1ff7), frozen before the runs with the runner, model, parameters and control results (FROZEN_HASHES_E275.txt).

**Verdict: FAIL, as preregistered** (every run). **Mechanism test T8: CONFIRMED.**
- **The first positive step-3 result:** pre-planting raises the grown share of food (three runs each, no overlap).
- **Survival does not improve yet.** The crew arrive with little water, and in two runs the oxygen runs out on day 192.

## In plain words
- **The idle mode works.** Before the crew arrive, oxygen is kept in storage instead of being pumped into the empty habitat, the backup oxygen maker stays off, and a stand-in Mars-air CO2 supply keeps the crops fed. Habitat oxygen is normal at arrival (19.2 kPa) and the crops' CO2 stays at target the whole time.
- **The crew eat more home-grown food.** Up to day 200 (or first death), 16.6 to 20.3% of what they eat is grown, against 10.9 to 14.0% when planting starts on arrival.
- **They still do not survive.**
  - The crops' first months use most of the water. Only about 2,140 litres of drinking water and no grey water are left at arrival, and from day 60 drinking water hovers near 15 litres.
  - In two runs the habitat oxygen falls from about day 160 and the crew die on day 192. ~~The likely reason is that the line carrying the crops' oxygen to the oxygen store is capped at 19.2 mol/h (the same kind of limit the CO2 injector had), while the crew plus the residue burner need about 25.~~ (withdrawn after E-276: the cap was binding, but raising it did not stop the crash) The backup oxygen maker cannot fill the gap without water.
  - That cause is inferred from the setup and the trace, not yet tested.

## Runs (P10, 132-day lead, precursor mode)
| Run | First death (mission day) | Cause | Grown share, safe measure | Water at arrival (potable / grey, L) | Habitat O2 at arrival | Lowest O2 while alive | Precursor CO2 used (mol) |
|---|---|---|---|---|---|---|---|
| r1 | 192 | lack of oxygen (all 15) | 20.3% | 2,137 / 0 | 19.2 kPa | 3.5 kPa | 15,414 |
| r2 | 231 | starvation | 16.6% | 2,141 / 17 | 19.2 kPa | 15.8 kPa | 15,400 |
| r3 | 192 | lack of oxygen (all 15) | 20.3% | 2,137 / 0 | 19.2 kPa | 3.6 kPa | 15,414 |
| Control: E-274 P10 A1 r1 to r3 | 235, 195, 135 | | 14.0%, 13.6%, 10.9% | | | | |

- **Safe measure:** grown share to the earlier of day 200 or first death, for runs reaching day 60.
- **Harvest:** about 4,950 kg wet harvested before arrival, about 21,000 to 22,800 kg by mission day 200. 226 kg of grown food was in store at arrival.

## T8: CONFIRMED
In all three runs:
- habitat O2 at arrival was 19.2 kPa;
- the precursor CO2 store low point was about 4,982 mol;
- growth-room CO2 was in band 100% of precursor hours.

The stand-in CO2 supply used about 15,400 mol (about 680 kg of CO2) over the 132 days.

## H1 (frozen rule)
- **Pre-planting raises grown share: TRUE** (every pre-planting run above every control run: 16.6 to 20.3% against 10.9 to 14.0%).
- **Pre-planting delays first death: FALSE** (192 to 231 against 135 to 235).

## Rules
- **R2, R5:** passed in every run (CO2 at most 0.26 kPa while alive).
- **R4:** passed in r1 and r3 (potable stayed just above zero), failed in r2.
- **R1, R3':** failed in every run.

## Either way
- **Three runs, one arm, reused control.**
- **The precursor CO2 supply is an allowance,** not a sized plant.
- **The precursor water inventory was not changed, and it is what limits the crew.** Water at arrival is about 2,140 L against about 10,000 L potable and 22,000 L grey at the start of the precursor. The crops' shelves and the precursor's crop water use take the rest.
- **The O2-cap explanation is an inference.**
- **Real-mission meaning (OI-328):** an unattended precursor needs three things:
  - a CO2 source (about 680 kg over 132 days in this model);
  - oxygen storage or venting while the habitat is empty;
  - enough water both to start the crops and to hand the crew a working inventory.

## Next [CL]
- **E-276:** set the growth-room O2 return line to the design crop O2 production rate, with a check that the 19.2 mol/h cap was binding (one change, three runs).
- **Then:** precursor water. Size the starting water so the crew arrive with the inventory the design intends, from the design water budget.


## Addendum A (2026-12-04, after E-276)
- **The O2 return line explanation is withdrawn.**
  - In E-276 a logged rerun of this setup showed the 19.2 mol/h line at its cap in 30% of hours, so the cap was binding.
  - Raising it to 46.9 mol/h did not prevent the day-192 oxygen crash in one of three runs.
- **The cause of the crash remains open.** Water is the common factor: the backup oxygen maker had almost no drinking water.
