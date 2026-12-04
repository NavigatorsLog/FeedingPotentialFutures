# E-278 report: crew food intake limit in BioSim calorie units

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E278.md (d8c20091), frozen before the runs with the runner, model, parameters and the E-277 controls (FROZEN_HASHES_E278.txt).

**Verdict: FAIL, as preregistered.**
- **Run F r1 kept all 15 crew alive for the full 514-day mission** (R1, R2, R4 and R5 passed). It failed only R3', because habitat O2 slid to 11.7 kPa by the end.
- **Mechanism test T11: NOT CONFIRMED.** The change did not alter food intake, so the full-survival run is not attributed to it.

## In plain words
- **For the first time in BioSim, a whole crew of 15 survived the full mission:** with home-grown food (about 23% of what they ate), make-up water and the precursor mode.
- **But the setting I changed was not doing anything.** The crew ate the same amount as before (21 to 24 kg a day in BioSim units). So my E-277 idea that the crew were capped near 20 kg a day was wrong, and it is struck out.
- **This run and E-277's arm WE are effectively the same setup.** Across those six runs:
  - one crew all survived;
  - one ended with 6 alive;
  - one died of lack of oxygen on day 483;
  - three died of thirst in the first 75 days after arrival.
- **So the model can carry a crew through, but only sometimes.** Early water is what most often decides it.
- **Oxygen still slides slowly** (19.2 to 11.7 kPa over the mission in the surviving run), because the oxygen maker has no water.

## Runs (P10, 132-day lead, precursor mode, make-up water, Earth food in calorie units, new food limit)
| Run | Water at arrival (L) | Intake, days 0 to 60 (BioSim kg/d) | First death | Cause | Alive at end | Grown share (safe) | Habitat O2 range while alive |
|---|---|---|---|---|---|---|---|
| F r1 | 7,537 | 23.6 | none | | **15** | 23.1% | 11.7 to 19.5 kPa |
| F r2 | 4,145 | 21.3 | 35 | thirst (all 15) | 0 | n/a | 18.6 to 19.7 kPa |
| F r3 | 7,517 | 23.6 | 73 | thirst (all 15) | 0 | 30.7% | 18.1 to 19.5 kPa |
| E-277 WE r1 to r3 | 7,517 / 7,529 / 4,123 | 23.7 / 23.7 / 24.0 | 73, 483, 263 | thirst, lack of oxygen, starvation | 0, 0, 6 | 30.5 / 23.4 / 23.6% | |

**F r1 timeline:**

| Mission day | Potable (L) | Earth food (BioSim kg) | Alive | Habitat O2 (kPa) |
|---|---|---|---|---|
| 0 | 7,537 | 15,700 | 15 | 19.2 |
| 60 | 1,156 | 14,736 | 15 | 18.3 |
| 120 | 20 | 13,757 | 15 | 17.5 |
| 200 | 19 | 12,451 | 15 | 16.3 |
| 300 | 19 | 10,813 | 15 | 14.9 |
| 400 | 19 | 9,170 | 15 | 13.5 |
| 513 | 18 | 7,318 | 15 | 11.8 |

- **Pattern:** drinking water falls from several thousand litres at arrival to almost nothing by about day 70 to 120. After that the crew live on the make-up water. Runs that reach the low point without thirst deaths survive much longer.
- **The F r2 crew** arrived with the least water (4,145 L) and died on day 35.

## T11: NOT CONFIRMED
- **F intake:** 21.3 to 23.6 kg/d (rule: at least 25).
- **E-277 WE intake:** 23.7 to 24.0 kg/d (rule: under 22).
- **So the old limit was not binding.** The E-277 candidate is withdrawn (E-277 addendum A).

## H1 (frozen): the limit change delays the first death: FALSE
F: none, 35 and 73, against WE: 73, 483 and 263.

## Either way
- **Six runs of an effectively equal setup** give an observed full-crew survival of 1 in 6 and an all-crew loss before day 75 in 3 of 6. That is a small sample.
- **The full survival is not evidence for the change.**
- **Maturity:** one full-survival run is a first sighting, not a result.
- **Allowances in place:** make-up water and precursor CO2.

## Next [CL]
**E-279: where the arrival water goes in the first 70 days.**
- An hourly water ledger after arrival: crew, crops, shelves, O2 maker, processor, make-up.
- The aim is to find what turns a 4,000 to 7,500 L inventory into almost nothing by day 70.
- Then fix the largest term, with replicates.
