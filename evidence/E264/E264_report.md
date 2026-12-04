# E-264 report: water for BioSim's crop-shelf reservoirs (m2t_biosim v0.4.0)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E264.md (81bc4d08), frozen before the run; hashes in FROZEN_HASHES_E264.txt.

**Verdict: FAIL, as preregistered. The allowance helps but is not enough: the crew die of thirst on day 125 instead of day 56.**

## In plain words
- BioSim's crop shelves soak up a fixed 17,000 litres. We gave the model that much extra water.
- The crew lived 69 days longer, then ran dry anyway.
- So the shelves explain part of the water loss, not all of it. About 110 litres a day is still going somewhere we cannot see yet.
- The air was fine while the crew were alive.

## Rules (nominal B0, full stay)
| Rule | Result | Pass? |
|---|---|---|
| R1 all 15 crew alive at the end | 0 alive; thirst on days 125 to 127 | no |
| R2 crops feed the crew | grown food rose to 7.4 kg before the deaths, never eaten | no |
| R3 habitat O2 16 to 23 kPa | 17.4 to 298.8 kPa over the stay | no (see note 1) |
| R4 potable never zero | reached zero | no |
| R5 habitat CO2 at most 1.0 kPa | max 0.33 kPa | yes |

## Controls
- **C1** (same model without the allowance): thirst on days 56 to 58, as in E-262. Behaved as expected.
- **D2** (crop power off): no food grown; the crew starved on days 234 to 241 when Earth food ran out. Behaved as expected.

## What the numbers show
- **The allowance bought 69 days, about 250 L/day of the 17,000 L.**
- **Post-hoc diagnostic run** (not part of the verdict):
  - Over days 1 to 90, grey water fell about 240 L/day and potable about 62 L/day: about 27,000 L in all.
  - Shelf fill can account for at most 17,000 L of that.
  - That leaves about 10,000 L, or 110 L/day, unexplained.
  - Growth-room vapour stayed flat at about 11 L.
  - Habitat vapour rose to about 435 L, then levelled.
  - Dirty water stayed at zero.
- **Earth food eaten:** B0 2,038 kg by day 125; D2 all 3,324 kg by day 237.

## Notes, either way
1. **R3** fails only because O2 builds up after the crew die. While they were alive, habitat O2 stayed between 17.5 and 19.2 kPa. The rule was written for the full stay, so the FAIL stands. Next time the rule should count only the days with crew alive, and that change has to be preregistered first.
2. **calories_consumed reads 0 in every run.** The runner reads the wrong field. That instrument defect is carried from E-262 and is now fixed in the plan for E-265. Earth food eaten is the usable measure.
3. **BioSim does not report shelf water or plant uptake through its interface.** So the shelf share is still worked out from the code, not read off the model.
4. **The O2 fix in BioSim's code is unaffected.** The air loop and CO2 removal hold (max 0.33 kPa).

## Next (E-265, [CL])
- **Add read-only reporting to BioSim's REST shelf record** (shelf water level, plant water uptake, litres transpired) so the full water balance can be read off directly. It changes no physics, and a control checks that every store trace matches v0.4.0 exactly.
- **Find the remaining 110 L/day.**
- **Fix the calories field.**
