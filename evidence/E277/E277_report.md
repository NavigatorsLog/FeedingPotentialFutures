# E-277 report: make-up water, and Earth food in BioSim calorie units

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E277.md (6182bc6a), frozen before the runs with the runner, model, parameters and the E-276 results (FROZEN_HASHES_E277.txt).

**Verdict: FAIL in both arms, as preregistered. Mechanism test T10: NOT CONFIRMED.**
- **Make-up water delays the first death (H1 TRUE):** days 235 to 242, against 3 to 226 without it.
- **Earth food in calorie units gave the longest survival so far.** One run ended the mission with 6 of 15 crew alive, and another lasted to day 483.
- **But the arm's first deaths range from day 73 to day 483,** so no claim is made for it.

## In plain words
- **Adding the planned make-up water (about 60 litres a day) helps clearly.** Every crew lives to around day 240 instead of dying early. But they then starve when the Earth food runs out (day 206).
- **The Earth food was loaded at a fifth of its real energy.** An earlier finding (C-271) showed BioSim counts plain food at 1,000 kcal per kg, while the design's Earth food has 4,723. So the model's Earth food held about a fifth of the planned calories. Fixing that gave the best result yet: in one run 6 crew were still alive at the end of the 514 days.
- **Two problems remain:**
  - ~~**The crew seem to be held to about 20 kg of food a day in total** (Earth plus grown), whatever is in store.~~ (withdrawn after E-278: raising the limit did not change intake, about 21 to 24 kg/d either way) That is about 1,330 kcal each at BioSim's rate, so they slowly starve. The model's food-intake limit was worked out in design kilograms, not BioSim's, and the totals sit right at that limit. My first reading of BioSim's code said the limit applies per person, which would not bind. That disagreement is not settled; the next test changes the limit and looks.
  - **Drinking water still hovers at 1 or 2 litres,** because the crew drink the make-up water as it arrives. The oxygen maker therefore still has no water, oxygen slides over months, and one run lost all 15 crew to lack of oxygen on day 483.
- **I also found that several of my recent "new" findings were already on record from November** (E-052): the food-store bug, the dehumidifier trigger, the injector rule and the Earth food units. Those reports now link the earlier records.

## Runs (P10, 132-day lead, precursor mode, O2 line 46.9, all fixes)
| Run | Arm | Water at arrival (L) | First death | Cause | Alive at end | Grown share (safe) | Lowest O2 while alive |
|---|---|---|---|---|---|---|---|
| W r1 | W | 4,122 | 240 | starvation | 0 | 24.0% | 15.7 kPa |
| W r2 | W | 4,123 | 235 | starvation | 0 | 24.0% | 15.7 kPa |
| W r3 | W | 7,513 | 242 | starvation | 0 | 23.7% | 15.6 kPa |
| WE r1 | WE | 7,517 | 73 | thirst | 0 | 30.5% | 18.1 kPa |
| WE r2 | WE | 7,529 | 483 | lack of oxygen | 0 | 23.4% | 3.7 kPa |
| WE r3 | WE | 4,123 | 263 | starvation (9 crew) | **6** | 23.6% | 15.3 kPa |
| E-276 B r1 to r3 | none | 0 to 2,983 | 3, 192, 226 | | 0 | 17.6 to 20.1% | |

**Timelines.** Values are potable (L), Earth food (BioSim kg), crew alive and habitat O2 (kPa).

| Mission day | W r1 | WE r2 | WE r3 |
|---|---|---|---|
| 0 | 4,122, 3,324, 15, 19.2 | 7,529, 15,700, 15, 19.2 | 4,123, 15,700, 15, 19.2 |
| 60 | 2, 2,364, 15, 18.3 | 1,212, 14,735, 15, 18.3 | 1, 14,735, 15, 18.3 |
| 200 | 2, 89, 15, 16.3 | 1, 12,452, 15, 16.3 | 1, 12,450, 15, 16.3 |
| 300 | | 1, 10,822, 15, 14.9 | 1, 11,188, 6, 36.8 |
| 400 | | 2, 9,191, 15, 13.5 | 1, 10,550, 6, 70.1 |
| 513 | | 2, 7,850, 0, 21.3 | 1, 9,829, 6, 47.2 |

- **Earth food draw was about 16 BioSim kg/d in both arms.** Total intake (Earth plus grown) was about 19 to 20 kg/d here and since E-270 (E-270: 4,486 kg in about 235 days).
- **The configured crew food limit** is 2 x 0.415 = 0.83 kg/h, which is 19.9 kg/d, computed at the design's 4.72 kcal/g.

## T10: NOT CONFIRMED
- Potable reached zero in 2 of 3 W runs.
- Habitat O2 fell to 15.6 to 15.7 kPa (just under 16) in every W run.

## H1 (frozen)
- **Make-up water delays the first death: TRUE.** W 235 to 242, against E-276 B 3 to 226.
- **Earth calorie units delay it further: FALSE.** WE 73 to 483, which overlaps W.

## Earlier records linked (found while preparing)
- **C-271** (Earth food units, E-052).
- **C-270** (food-store bug; E-270 rediscovered it; issue 4 already drafted). Addendum B added to E-270.
- **C-269** (dehumidifier trigger). Addendum added to E-266.
- **C-280** (injector type rule). Addendum added to E-268.
- **C-277** (processor water output zero, untraced). Addendum added to E-271, which traced it.
- **OI-90(b),** the low Earth draw unexplained since E-052, now has a candidate cause: the crew food limit in design units.

## Either way
- **Three runs per arm. The make-up water and the precursor CO2 are allowances.**
- **Starvation with food in store (WE r3) is reported, not explained.** The intake-limit reading is a candidate.
- **Water is still a knife edge** (WE r1 died of thirst on day 73).

## Next [CL]
- **E-278:** set the crew food intake limit in BioSim calorie units (x 4.72), with Earth food in calorie units. One change, three runs.
- **Then the remaining water balance:** water for the O2 maker (IR-10) and the unexplained loss from E-269.


## Addendum A (2026-12-04, after E-278)
- **The intake-limit candidate is withdrawn.**
  - E-278 raised the crew food limit 4.7-fold, and intake over mission days 0 to 60 stayed at 21 to 24 BioSim kg/d, the same as this arm (23.7 to 24.0).
  - So the limit was not binding. The code reading was right: the limit applies per person.
- **Why crews starved with Earth food in store (WE r3) remains unexplained.**
