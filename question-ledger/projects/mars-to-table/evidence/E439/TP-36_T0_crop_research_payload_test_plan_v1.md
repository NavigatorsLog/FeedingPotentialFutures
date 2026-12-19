# TP-36: T0 crop research payload test plan, v1

AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. This plan is for a Moon run of T0 plus its Earth twin. No hardware exists yet, and nothing here approves spending.

**Decisions:**
- DR-161: T0 first.
- DR-164, Christopher 2026-12-18 18:03: "Split".

**Schedule check:** E-439, frozen before running. The schedule delivers E-438's counts at both ends (PASS), and the control passed.

## Plain-language summary
- **The chamber is split three ways:**
  - half Apogee wheat, hurried seed to seed to show two generations grown in space;
  - a quarter Apogee wheat grown to full ripeness for real yield numbers;
  - a quarter lettuce, harvested four times.
- **The fair comparison is an identical T0 on Earth, run in step.** It uses the same seed lot, the same light, the same nutrients and the same days. The Moon result is always read as Moon divided by Earth twin, so differences come from the Moon, not from the hardware.
- **One flight chamber is one sample.** A single run can show what happened in that chamber, not a general Moon effect. Before any claim earns stronger words, it needs a second independent run (the maturity gate).
- **The schedule works, but 7 of its 11 crew touch days fall outside the crew's stay.** This assumes crew come for 28 days, then leave for 28. T0 needs either continuous crew presence or automatic sowing and harvest.

## Layout (DR-164)
| Zone | Area | Crop | Purpose |
|---|---|---|---|
| S | 0.50 m2 | Apogee, speed-cycled (harvest 2 weeks after flowering) | ULP-9 multigeneration: grow G1 and G2 seed in space |
| F | 0.25 m2 | Apogee, full maturity [CL: same cultivar as S, so the only difference is timing] | DN-056 yield, harvest index, phytonutrients |
| L | 0.25 m2 | Lettuce [CL: a cultivar already grown in NASA's Veggie] | Fresh food, food safety, the Veggie link |

**Gas exchange:** the whole chamber is one sealed volume, so CO2 and O2 figures are for all three zones together. They are split by crop using harvest-dated biomass and the drawdown changes at each harvest [CL]. Separate sealed zones would be cleaner but heavier. That is an open design choice, flagged for the next mass check.

## Schedule (135-day run, slow-end timings)
| Day | Zone S | Zone F | Zone L |
|---|---|---|---|
| 0 | Sow G0 (Earth seed) | Sow | Sow cohort 1 |
| 28 | | | Harvest 1, resow |
| 46 to 48 | G1 seed ready: dry 3 to 5 d, chill 4 d, sow G1 | | |
| 56 | | | Harvest 2, resow |
| 79 to 99 | | Harvest at full maturity | |
| 84 | | | Harvest 3, resow |
| 92 to 96 | G2 seed ready: dry, chill, germination test, sow G2 | | |
| 112 | | | Harvest 4 |
| 135 | G2 plants mid-cycle, sample and end | | |

If seed health matters more than speed, harvesting at 4 weeks after flowering still fits two generations (E-439 R3).

## What is measured (DN-056, from E-436)
- Growth: stereo cameras daily, and harvest weights for shoot and root.
- Germination of each generation's seed, against the Earth twin's.
- Gas exchange: CO2 drawdown in the light, CO2 rise in the dark, O2 rise in the light.
- Nutrient uptake and water use: solution volume, conductivity and ion samples at each top-up; condensate weighed.
- Harvest index and edible yield, zone F.
- Phytonutrients: frozen tissue returned to Earth.
- Food safety: microbial counts on lettuce before any is eaten [CL].
- Chamber health: leak rate. The limit is NASA APH's spec of at most 10% of volume a day; above that, gas-exchange data are flagged.

## Decision rules (fixed before any run)
- **Independent unit:** one chamber-run. Plants and trays within a run give precision inside that run only.
- **Multigeneration, S:** a run counts as a success if G2 seed is produced and its germination is within 10 percentage points of the Earth twin's G2 seed [CL threshold]. It is reported whichever way it lands.
- **Yield, F:** report the Moon/Earth ratio of edible dry mass with a 95% interval across the zone's plants.
  - If the lower bound is at least 0.8, the result reads "no sign of a large loss".
  - If the upper bound is below 0.8, it reads "reduced".
  - Otherwise it is inconclusive.
  - The 0.8 cut is Claude's choice [CL].
- **Lettuce, L:** report fresh mass per harvest and microbial counts against the twin. Lettuce is eaten only if counts pass NASA's food-safety limits (to be sourced before flight).
- **Maturity gate:** a "Moon effect" claim needs the same direction in two independent runs. One run gives maturity 1.
- **Freeze:** the analysis script and these thresholds are hashed before launch. Results are published whichever way they land.

## Stop rules
- Leak above the limit for 3 days running: gas-exchange data are flagged and the crop run continues [CL].
- Contamination or mould on lettuce: no eating, sample and continue.
- Power or shadow event: lights-off survival mode (E-436, TP-26). Report the hours dark.

## Open points
- Autonomy for the 7 out-of-stay events: robot sowing and harvest, or continuous presence.
- Zone separation for gas exchange: mass cost.
- NASA food-safety limits: still to be sourced.
- The Earth twin's location and cost: none approved.

## Sources
- E-436, E-437, E-438.
- SRC-264 APH fact sheet.
- SRC-276 Watson et al. 2018.
- SRC-277 Li et al. 2017.
- SRC-278 Massa et al. 2016 (APH leak rate).
