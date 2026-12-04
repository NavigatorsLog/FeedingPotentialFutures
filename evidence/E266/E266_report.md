# E-266 report: BioSim's exp function fixed; the full stay rerun

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E266.md (3051bece), frozen before the verdict run with the runner, the three BioSim builds and both patches (FROZEN_HASHES_E266.txt).

**Verdict: FAIL, as preregistered. Mechanism test T1: NOT CONFIRMED.**
- **The crew die of thirst on days 126 to 127.**
- **The one-line fix to BioSim works as intended.** Crops now see the correct saturation point.
- **Transpiration still stops after two days, for a second reason.** BioSim's dehumidifier can never switch on in breathable air, so the growth room saturates and stays saturated.
- **A third, separate problem: potato biomass at 14 t, in an extreme CO2 environment.** By day 120 the potatoes hold about 12,700 L inside 14 tonnes of plant mass, roughly ten times a real crop, while the crops see 7,000 to 30,000 umol/mol CO2.

## In plain words
- **BioSim had a math bug.** Its "e to the power of" function returned the plain number instead, so crops thought the air was full of water at a third of the true point. That bug is fixed here, and it is a real bug in BioSim itself, there since 2008.
- **With it fixed, the growth room fills with water vapour in two days, and then the plants stop breathing out.** BioSim's dehumidifier only starts when more than half of all the air is water vapour. That cannot happen in breathable air (saturated air here is about 5% vapour), so it never runs.
- **The missing water is mostly inside the potato plants.** They grow far too big because they sit in air with 10 to 30 times normal greenhouse CO2. The water would come back at harvest (day 132 and later), but the crew run dry first.

## Rules (B0, full stay, exp fix)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 alive at end | 0 alive; thirst on days 126 to 127 | no |
| R2 grown food rises, then falls | rose to 75.3 kg, never eaten before deaths | no |
| R3' habitat O2 16 to 23 kPa while any crew alive | 17.3 to 19.5 kPa (whole stay 17.3 to 293.9, after deaths) | yes |
| R4 potable never zero | reached zero | no |
| R5 habitat CO2 at most 1.0 kPa while crew alive | max 0.40 kPa | yes |

## Mechanism test T1 (separate from the verdict)
- **Transpiration, days 0 to 120: 26.6 L.** That is 6 times E-265's 4.4 L but under the 440 L bar.
- **Dehumidifier return: 0 L.** NOT CONFIRMED.
- **Why:**
  - The crops' saturation pressure is now 2.81 kPa (was 0.93).
  - Growth-room vapour reaches 2.81 kPa by day 2 and stays there.
  - BioSim's dehumidifier acts only when vapour is above 52% of all moles in the room (Dehumidifier.java, OPTIMAL_MOISTURE_CONCENTRATION = 0.52, compared with vapour moles / total moles).
  - At 56.5 kPa and 23 degC the most vapour air can hold is about 2.81 / 56.85, or 4.9%, so the trigger is unreachable.

## Where the water is, day 120 (litres)
| Crop | Taken up | Held in standing plants | Transpired | In harvests |
|---|---|---|---|---|
| White potato | 11,312 | 12,724 (14,245 kg wet) | 0 | 0 |
| Wheat | 374 | 183 | 27 | 153 |
| Peanut | 166 | 3 | 0 | 46 |
| Others | 38 | 27 | 0 | 11 |

- **Potato water held in the plant is more than the water taken up** (12,724 vs 11,312 L). BioSim builds plant water from dry mass times a fixed water fraction, and the shelf supplies only part of it. The model creates about 1,400 L of water inside the potatoes. This is reported, not explained.
- **Potato wet mass of 14,245 kg on 69.5 m2 is about 205 kg/m2**, many times a field potato crop. Growth-room CO2 seen by the crops ran 6,781 to 30,712 umol/mol (daily readings), outside the range crop models of this type are usually fitted to.

## Controls
- **C1 (no fix): PASS.** First death day 126; transpiration 4.36 L, as in E-265.
- **D2 decoy (fix, crop power off): FAIL.**
  - Transpiration was 26.59 L, the same as B0's 26.57 L.
  - In both runs the growth room saturates in two days, before light matters, so the decoy cannot separate them.
  - That is the same design flaw as E-265, and it is itself evidence that saturation, not the crops, sets the limit.
- **K1 (new counters change nothing): PASS.**
  - First death days 126, 126 and 126 unmodified; 126, 127 and 126 instrumented.
  - Potable differences of −39, 68 and 12 L at days 30, 60 and 90 were all within tolerance.

## Either way
- **One full-stay run per arm; P9 and A1.**
- **The fix is mine** [CL]. It is not yet reported to BioSim's maintainers.
- **The dehumidifier trigger and the CO2 range are each a single cause found by reading code and traces.** Neither has been tested by changing it yet.

## Next [CL]
- **E-267:** make the dehumidifier trigger on relative humidity, at a growth-room humidity setpoint taken from the design. One change only.
- **E-268:** hold growth-room CO2 in the crop model's range (design setpoint), so potato growth and its water are realistic.
- **Then:** P10 and pre-planting.


## Addendum A (2026-12-04, found while preparing E-277)
- **The dehumidifier part was already on record.** BioSim's 52% trigger was recorded in November as C-269 (E-052): "air saturated by day 4 and BioSim's crops then transpired nothing (VPD floored at zero)". It was to be asked as a question (OI-89), not reported as a bug. This report should have cited it.
- **What is new here** is the exp bug (MathUtils.exp returning abs), which explains why C-278 saw almost no transpiration even at 53% humidity.
