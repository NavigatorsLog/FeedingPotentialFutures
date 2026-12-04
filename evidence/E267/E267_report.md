# E-267 report: BioSim's dehumidifier set to the design humidity

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E267.md (71ef9025), frozen before the run with the runner, both BioSim builds and both patches (FROZEN_HASHES_E267.txt).

**Verdict: FAIL, as preregistered. Mechanism test T1: CONFIRMED.**
- The crops now transpire and the dehumidifier returns that water.
- The crew still die of thirst, and sooner than in E-266: on days 99 to 100 rather than 126 to 127.

## In plain words
- **The water cycle now works the way it should.** Crops breathe out water and the dehumidifier collects nearly all of it (99.7%).
- **The collected water piles up as dirty water.** The model's water processor cannot clean it fast enough, so about 5,300 litres sit waiting by day 100.
- **More water is now tied up in moving through the plants and the backlog**, so the drinking water runs out sooner.
- **The potatoes still hold about 10,000 litres**, because they still grow in air with far too much CO2.
- **Two things to fix next:** the water processor's capacity, and the growth-room CO2.

## Rules (B0, full stay, exp fix + dehumidifier at 70% RH)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0; thirst on days 99 to 100 | no |
| R2 grown food rises, then falls | rose to 48.5 kg; not eaten before deaths | no |
| R3' O2 16 to 23 kPa while crew alive | 17.7 to 19.5 kPa | yes |
| R4 potable never zero | zero on day 100 | no |
| R5 CO2 at most 1.0 kPa while crew alive | max 0.20 kPa | yes |

## T1, days 0 to 120: CONFIRMED
- **Transpiration:** 18,453 L (E-266: 26.6 L).
- **Growth-room dehumidifier return:** 18,403 L, 99.7% of transpiration.
- **Humidity:** growth-room relative humidity, as BioSim reports it, held at 0.86 to 0.88 on its own scale (the setpoint corresponds to 70% RH on the corrected scale).

## Where the water was on day 100 (litres)
| Place | Litres |
|---|---|
| Crop shelf reservoirs | 15,721 |
| Inside potato plants | 9,997 |
| Dirty water waiting for the processor | 5,272 |
| Potable + grey | 1 |

- **Dirty water rose steadily from day 30** (167 L) to day 100 (5,272 L).
- **The water processor is set at 2,000 W in m2t_biosim v0.1 [CL].** That was not sized for this condensate load.
- **The habitat dehumidifier returned 1,039 L** (crew vapour).

## Controls
- **C1 (exp fix only): PASS.** First death day 127.
- **D2 decoy (crop power off): FAIL.**
  - The crops still transpired 3,315 L, 18% of B0, against the under-5% rule.
  - In BioSim the crops transpire without light, so this decoy cannot separate them. That is the third time this decoy has failed for a model reason, and it should be redesigned rather than reused.

## Either way
- **One run per arm; P9 and A1.**
- **The setpoint is a single BioSim constant shared by both rooms** (70% RH also in the habitat).
- **Habitat total pressure rose to 283 kPa after the deaths, as in earlier runs.**
- **Ties to earlier work.**
  - Closes the transpiration part of OI-92, open since E-052. E-052 A3's dehumidifier fix (C-278) could not show transpiration because of the exp bug found in E-266.
  - The rest of OI-92 is now named: shelf reservoirs (E-263, E-265), water held in oversized potatoes (E-266), and the processor backlog (this test).

## Next [CL]
- **E-268:** size the water processor to the design. The design figure is to be found in the catalog first.
- **E-269:** hold growth-room CO2 to the design's 1,200 ppm (D-311). One change each.
