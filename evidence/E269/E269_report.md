# E-269 report: growth-room CO2 held near the design 1,200 umol/mol

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E269.md (42d1fbc7), frozen before the run with the runner and model (FROZEN_HASHES_E269.txt).

**Verdict: FAIL, as preregistered. Mechanism test T3: NOT CONFIRMED.** Its potato part passed and its CO2-band part failed.
- **What CO2 control fixed:** the crops now grow at believable sizes and yields.
- **The crew die of thirst on day 168.** That is earlier than E-268's day 240.
- **The crew never ate grown food.** It sat in store, and the cause is not found.

## In plain words
- **Holding CO2 near the design level fixed the giant potatoes.** Peak potato plant mass was 1,110 kg, against 14,245 kg before. Every crop now harvests real amounts: by day 165, 2.9 t of wheat, 0.5 t each of potato and sweet potato, and others.
- **My controller was too slow.** It only topped up what was missing at the start of each hour. Big canopies used CO2 faster, so the level sagged as low as 574, and was in the 1,000 to 1,400 band only a third of the time.
- **The crew ran out of drinking water on day 168.** Water now leaves faster as harvests grow: about 25 litres a day early on, about 130 later.
  - About 24 L/day goes to the oxygen generator.
  - Up to about 48 L/day is water inside harvested plants, thrown away because the food processor's water outlet is not connected.
  - About 55 L/day is not yet explained.
- **Food is no longer the limit, but the crew are not eating what is grown.** 324 kg of grown food sat in store on day 165 while they ate only Earth food.

## Rules (B0, full stay)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0; thirst on day 168 | no |
| R2 grown food rises, then falls | rose to 722 kg; never fell | no |
| R3' O2 16 to 23 kPa while crew alive | 16.7 to 19.5 kPa | yes |
| R4 potable never zero | reached zero | no |
| R5 habitat CO2 at most 1.0 kPa while crew alive | max 0.20 kPa | yes |

## T3: NOT CONFIRMED
- **Growth-room CO2, days 0 to 120:** in the 1,000 to 1,400 band in 33.3% of hours (rule: at least 90%). Range 574 to 1,200.
- **The controller refills only the start-of-hour shortfall,** so uptake during the hour drags the level down. That is a controller design fault, mine [CL].
- **Peak potato wet biomass:** 1,110 kg, under the 2,780 kg bound. That part passed.

## Control
- **C1** (no controller): first death day 229; potato wet biomass 13,087 kg at day 120. PASS.

## Water, B0
| Day | Potable | Grey | Shelves | Water in plants | Transpired (cumulative) | Condensate returned |
|---|---|---|---|---|---|---|
| 30 | 12,363 | 15,588 | 3,096 | 208 | 4,298 | 4,268 |
| 60 | 20,000 | 95 | 8,509 | 1,518 | 16,405 | 16,349 |
| 120 | 5,985 | 1 | 15,323 | 2,393 | 41,882 | 41,781 |
| 165 | 249 | 1 | 15,369 | 2,261 | 60,885 | 60,751 |

- **Potable reached its 20,000 L store capacity on day 60** (one day). Any overflow that day is small and not measured.
- **Loss from all stores, shelves and plants:** 25 L/d (days 1 to 40), 62 (40 to 80), 119 (80 to 120), 129 (120 to 165).
- **Accounted for:** water in harvests (0, 12, 40, 48 L/d) and the O2 generator (about 24 L/d).

## Food, B0
- **Harvests to day 165 (kg wet):** wheat 2,924, sweet potato 544, potato 451, dry bean 320, lettuce 289, peanut 182, tomato 65.
- **Stores:** grown food reached 324 kg by day 165 (722 kg peak over the stay). Earth food eaten: 2,768 kg.
- **The crew ate no grown food.** The config lists Grown_Food_Store first for the crew, so why they skip it is not explained. E-268 showed the same.

## Either way
- **One run per arm; P9 and A1.**
- **The controller is runner-side, not a BioSim module.**
- **CO2 is held at all hours,** although the design says "in light".
- **The day-168 death is earlier than E-268's day 240,** even though the crops are now realistic. The loss terms above grow with harvests, and the unexplained part is open.

## Next [CL]
- **E-270, the food chain:**
  - why the crew do not eat grown food;
  - why the processor's water outlet is unconnected;
  - the remaining ~55 L/d.
- **The controller:** a better one is a small change (refill shortfall plus last hour's uptake), to be preregistered with it.
- **Then:** P10 and pre-planting.
