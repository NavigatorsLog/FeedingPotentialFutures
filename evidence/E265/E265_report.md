# E-265 report: BioSim's shelf water read directly; where the rest of the water goes

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E265.md (97e03d08), frozen before the run with the runner, both BioSim builds and the counter patch (FROZEN_HASHES_E265.txt).

**Verdict: SINK FOUND, candidate (a), water the crops take up but never return as vapour.**
- It totals about 11,970 L by day 120, against 11,417 L of remaining loss (105%).
- White potato alone took 11,622 L (97%).
- The crops transpired only 4.4 L in 120 days, all in the first two days.
- Controls: K1 PASS, K2 PASS, D2 decoy FAIL. The decoy failed because the nominal crops barely transpire either, so it could not tell them apart.

## In plain words
- **What we added.** Small read-only counters in BioSim, so it now reports how much water each crop shelf holds, gives its plants, and gets back.
- **The counters change nothing.** Six runs, three with and three without them, matched within BioSim's normal run-to-run spread.
- **Most of the water goes into the potatoes.** In this model the potato plants soak up about 100 litres a day. They give none of it back as vapour, and none has been harvested yet by day 120 (potatoes take 132 days).
- **The crops barely breathe out water.** Across all crops, transpiration stopped after day 2. Real crops would breathe out several litres per m² per day, and the real design recovers that water. In this model there is almost nothing to recover.
- **Still open.** Whether the potato water is held in the plants (and comes back at harvest) or is lost is not yet separated. Next, I'll count the water standing inside the plants and run past the first potato harvest.

## Water balance (B0, v0.4.0 with the E-264 allowance, instrumented build)
| Term (litres) | Day 30 | Day 90 | Day 120 |
|---|---|---|---|
| Net loss from potable + grey + dirty stores | 8,321 | 26,440 | 31,375 |
| Rise in shelf reservoir water (now measured) | 5,026 | 15,407 | 16,645 |
| Rise in room vapour (both rooms) | 319 | 436 | 432 |
| O2 generator water use | 720 | 2,160 | 2,880 |
| **Remaining loss R** | **2,257** | **8,437** | **11,417** |
| (a) Taken up by crops | 2,396 | 8,857 | 11,975 |
| (b) Transpired, and vapour actually added to room air | 4.4 / 4.3 | 4.4 / 4.3 | 4.4 / 4.3 |
| (c) Water in harvested biomass | 0 | 89 | 198 |
| (d) Crew: potable in 7,197; grey 3,871 + dirty 2,611 + vapour 1,260 out | | | about −545 (net gain from food water) |

- **Candidate (a)** = taken up − returned as vapour = 11,971 L, which is 105% of R, over the 50% bar.
- **Candidate (b) is ruled out:** vapour added matches litres transpired.
- **Candidate (c) is small so far:** 198 L.
- **Candidate (d) is a small net gain, not a loss.**
- **Shelf reservoirs:** gathered 15,848 grey + 12,772 potable = 28,620 L, of which 11,975 L was taken by plants and 16,645 L was in the shelves at day 120. This confirms E-263 addendum A from a direct reading.
- **BioSim under-reports the crop draw in its flow logs:** 7,462 L reported against 28,620 L measured.

## By crop, day 120 (litres)
| Crop | Shelf water | Taken up | Transpired | In harvests |
|---|---|---|---|---|
| White potato | 3,126 | 11,622 | 0.0 | 0 |
| Wheat | 7,302 | 197 | 4.35 | 157 |
| Peanut | 1,495 | 149 | 0.0 | 35 |
| Dry bean | 1,191 | 5 | 0.0 | 4 |
| Tomato | 218 | 2 | 0.0 | 2 |
| Sweet potato | 2,870 | 0 | 0.0 | 0 |
| Lettuce | 443 | 0 | 0.0 | 0 |

- Sweet potato and lettuce take up no water at all. That suggests they are not growing. This is not yet explained.
- Tomato stands in for pepper, and lettuce also covers kale, because BioSim has neither (a choice made in m2t_biosim v0.1 [CL]).

## Controls
- **K1, the counters change nothing: PASS.**
  - First crew death: day 125, 125 and 126 unmodified; 125, 128 and 127 instrumented. Mean difference 1.3 days, within the 2-day limit.
  - Mean potable at day 30, 60 and 90 differs by 32, 42 and 81 L, against tolerances of 157, 340 and 188 L.
- **K2, the counters read true: PASS.**
  - On every shelf, gathered − taken − level = 0 within 0.0013 L.
  - The crew ate 3,617 kcal per person-day (days 0 to 30).
  - This also fixes the E-264 calories field.
- **D2 decoy (crop power off): FAIL.**
  - Harvests were zero, as required.
  - Transpiration was 4.36 L, the same as the nominal 4.35 L. Both are near zero, so the decoy could not separate them.
  - This is a design flaw in the decoy, and itself evidence that the nominal crops transpire almost nothing.

## Either way
- **One balance run, days 0 to 120, P9 and start-up A1.**
- **Standing plant water is not instrumented**, so (a) cannot yet be split into "held in the plants" and "destroyed".
- **BioSim tests:** run after the verdict on the counter build, 5 of 5 pass.
- **The cause of near-zero transpiration is not tested.** One possibility is low growth-room CO2 shutting the leaves' pores (E-262 saw growth-room CO2 near zero); that is a hypothesis, not a finding.

## Next (E-266, [CL])
- Count the water standing in each crop's wet biomass, and log the factors behind transpiration hourly: growth-room CO2, humidity and leaf conductance.
- Run past day 132 to see whether the potato water returns at harvest.
- Test the low-CO2 explanation against a control.
