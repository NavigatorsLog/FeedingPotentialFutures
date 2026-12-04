# E-274 report: BioSim plan step 3. P10 with pre-planting against planting on arrival

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E274.md (c2301e7d), frozen before the runs with the runner, both parameter files, the BioSim build and the reference results (FROZEN_HASHES_E274.txt).

**Verdict: FAIL, as preregistered** (every pre-planting run).
- **Every pre-planting crew dies of thirst within a week of arrival** (mission days 6 to 7).
- **The cause is the 132-day unattended precursor phase.** The model's life support kept running as if crew were aboard:
  - it drained the water;
  - it emptied the CO2 store;
  - it pumped oxygen into the empty habitat until it reached 147 kPa.
- **This is OI-328 (precursor needs unproven) made concrete.** It is not evidence against pre-planting itself.

## In plain words
- **The arrival change works.** BioSim now lets the crops start 132 days before the crew arrive.
- **But nothing told the rest of the base the crew were not there yet.**
  - The oxygen supply kept filling the empty habitat. The air there reached 147 kPa of oxygen, far beyond breathable.
  - The backup oxygen maker and the crops used up the drinking and grey water.
  - With no crew breathing out CO2, the crops used up the CO2 store.
- **When the crew arrived there were about 570 litres of water and no CO2 for the crops.** Everyone died within a week.
- **What a real precursor would need (OI-328):**
  - oxygen stored, not pushed into the habitat;
  - the oxygen maker idle;
  - its own CO2 source (for example from the Mars air);
  - enough water for the crops' first months.
- **Measurement problem.** The "grown share of food to day 200" measure I chose cannot be read for crews that died in a week. Their 97% covers only a few days of eating, mostly the 227 kg of grown food stored at arrival. So no claim is made that pre-planting helps.

## Runs
| Run | First death (mission day) | Cause | Potable zero | Grown share to day 200 | CO2 in band before / after arrival | CO2 store low point before arrival | Habitat O2 at arrival |
|---|---|---|---|---|---|---|---|
| B P10 A2 r1 | 6 | thirst (all 15) | day 7 | 97.3% (invalid, see above) | 77.7% / 0.3% | 0.0 mol | about 147 kPa |
| B P10 A2 r2 | 7 | thirst | (refilled later) | 96.8% (invalid) | 77.7% / 0.3% | 8.5 mol | about 147 kPa |
| B P10 A2 r3 | 7 | thirst | day 4 | 96.7% (invalid) | 77.7% / 0.3% | 8.5 mol | about 147 kPa |
| C P10 A1 r1 | 235 | starvation | day 199 | 14.0% | n/a / 100% | n/a | 15.8 to 22.9 kPa (range while alive) |
| C P10 A1 r2 | 195 | | day 348 | 14.3% | n/a / 100% | n/a | 16.4 to 28.1 kPa |
| C P10 A1 r3 | 135 | | day 134 | 40.1% (died before day 200) | n/a / 100% | n/a | 17.2 to 120.2 kPa |
| A P9 A1 (E-273 r1 to r3) | 232 to 233 | starvation | | 13.96 to 13.98% | n/a / 100% | | |

- **Precursor timeline, B r1:**

  | Mission day | Potable (L) | Grey (L) | CO2 store (mol) | Habitat O2 (kPa) | Harvested (kg) |
  |---|---|---|---|---|---|
  | −131 | 9,971 | 21,703 | 7,047 | 20.2 | 0 |
  | −60 | 15,770 | 0 | 10,469 | 89.0 | 317 |
  | −30 | 5,466 | 0 | 240 | 118.1 | 2,085 |
  | 0 | 572 | 0 | 0 | 147.1 | 5,444 |

- **H1 as computed by the frozen rule:**
  - "Pre-planting helps grown share" reads TRUE, but it is not valid for the reason above and is withdrawn.
  - "Pre-planting helps survival": FALSE.
  - "P10 against P9": "higher" by the rule (C low point 14.02% against A high point 13.98%), a negligible difference. Among runs that lived past day 200, P10 and P9 are the same within 0.3 points.
- **Rules:** R2 and R5 passed in every B run. R1, R3' and R4 failed in every B run (habitat O2 147 kPa at arrival).

## Either way
- **The crew-arrival extension is mine** (BioSim tests pass).
- **Earth food is the same in all arms** (3,324 kg).
- **The model's life-support modules have no "unoccupied" mode,** and that, not the crops, decided this result.
- **The C runs again show the water knife edge,** with first deaths between days 135 and 235.

## Next [CL]
**E-275: a precursor mode for the model,** preregistered, one change set, three runs:
- the habitat O2 injector and backup O2 generator held off until arrival;
- a CO2 supply for the precursor phase, standing in for Mars-air capture (sized from the crops' measured draw and labelled as an allowance);
- the water inventory for the precursor checked against the crops' draw.

**Then rerun the step-3 comparison** with a survival-safe measure: grown share to the earlier of day 200 or first death, reported only for runs that reach day 60.
