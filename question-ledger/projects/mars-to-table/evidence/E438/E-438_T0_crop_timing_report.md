# E-438: T0 crop timing (wheat generations, lettuce harvests)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-163. Christopher, 2026-12-18 17:44: "Crop timing"

**Instrument:** prereg_E438.md, inputs_E438.json and run_E438.py, frozen in FROZEN_E438.txt before running. A rough sense of the counts from reading the sources was disclosed in the prereg. DR-136 inputs rule: PASS.

## Plain-language summary
- **Grown the normal way, to full ripeness, wheat takes about 79 to 99 days from seed to seed.** That fits only one generation in a 135-day run, and 3.7 to 4.6 a year.
- **Grown the "speed breeding" way, two generations fit in a run.** That means long days, picking the grain two weeks after flowering, then drying and chilling it.
  - Ordinary spring wheat takes about 56 to 62 days, about 6 a year.
  - NASA's fast dwarf wheat, Apogee, takes about 46 to 48 days, about 8 a year. Picked a little later for full seed health, it is about 6 a year.
- **The catch: going fast costs seed quality.** Seed picked two weeks after flowering germinated about 80% of the time, against 100% at four weeks, and speed-bred plants set somewhat fewer seeds per head.
- **Lettuce gives 4 harvests in a run and 13 a year.** Its seed would still come from Earth, because lettuce takes much longer to go to seed.
- **What this means for T0:** to show NASA that plants survive several generations in space (long pole ULP-9), T0 should speed-cycle part of its wheat. To show what a crop actually yields (data gap DN-056), part should be grown to full ripeness. One chamber can do both if it is split.

## Results
| Look | Seed to seed | Per 135-day run | Per year | Two generations in one run? |
|---|---|---|---|---|
| L1 full maturity (BVAD 75 to 90 d plus 4 to 9 d handling [CL]) | 79 to 99 d | 1 | 3.7 to 4.6 | No |
| L2 speed breeding, spring wheat | 56 to 62 d | 2 | 5.9 to 6.5 | Yes |
| L3 Apogee, harvested 2 weeks after flowering | 46 to 48 d | 2 | 7.6 to 7.9 | Yes |
| L3b Apogee, harvested 4 weeks after flowering (full viability) | 60 to 62 d | 2 | 5.9 to 6.1 | Yes |
| Lettuce, 28 d to harvest | n/a | 4 harvests | 13 harvests | n/a |

- **R3 holds:** full maturity gives one generation per run, and speed-cycling gives two. Multigenerational results inside a single run depend on speed-cycling.
- **Control:** L2's method gives 6.5 generations a year at its fastest, matching Watson et al.'s "up to 6". PASS (5 to 7).

## Options for a T0 run (not decided)
These options are Claude's suggestion [CL], for Christopher to choose.
- **A:** split the 1 m2: about half Apogee speed-cycled (generations), a quarter wheat to full maturity (yield and harvest index), and a quarter lettuce (fresh food and the Veggie link).
- **B:** all wheat at full maturity for clean yield data; generations only across several runs.
- **C:** all Apogee speed-cycled for the most generations; yield read only as a by-product.

## Limits
- Apogee's 25-day flowering was measured at 23 C under continuous light. Our 20 to 24 h light may slow it somewhat.
- The speed-breeding figures come from Earth chambers. Whether Moon gravity or radiation changes them is exactly what T0 would measure.
- Each sowing and harvest needs crew or a robot. Phase 2's 28-day crew stays leave gaps, so seed-to-seed turnover needs either continuous Phase 3 presence or an automated harvest.
- Maturity 1.

## Sources
- SRC-276 Watson et al. 2018, Nature Plants 4:23-29.
- SRC-277 Li et al. 2017, BMC Genomics 18:838.
- SRC-03 BVAD (DV-008, DV-040).
- SRC-264 APH fact sheet (135-day runs).
