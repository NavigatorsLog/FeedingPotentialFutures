# E-530: planting that follows the crew
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Update, 2026-12-30 (E-534, E-535).** The forecast below failed its fresh test and was repaired. The repaired rule feeds people less, about a third of the need. This study also left out the CO2 intake that the Mars plan has had since DR-50; with it the garden meets about half. The text below is kept as it was.

**Why.** Christopher: fifteen people will hardly all land at once, so the growing may have to be staggered to match the crew that will really be there.

## In short
- **He was right.** Growing for fifteen while four are there would take 4.9 t of extra CO2 over four Moon crews, and 5.3 t over three Mars crews. Four people do not breathe out enough to feed that many plants.
- **None of my four simple sowing rules passed.** The best, sowing for the people on the calendar, came up 13 and 14 kg short on Mars, and 430 kg short if a crew of eight came as four.
- **One rule does work in the model: a weekly forecast.** Before each sowing, add up the CO2 store day by day until that batch's straw has been burned. Sow only if the store stays above a quarter. It needed no extra CO2 in any of five crew calendars or six upsets. I designed it after seeing the first result, so it still needs a fresh test (OI-629).
- **What it means for the rooms (Mars):**

| People there | Lit area growing, mean (m2) | Most (m2) | Rooms |
|---|---|---|---|
| 4 | 121 | 175 | G1, G2 |
| 6 | 141 | 175 | G1, G2 |
| 8 | 216 | 265 | G1, G2, G3 |
| 12 | 276 | 355 | all four |
| 15 | 288 | 355 | all four |

- **Food:** the garden meets 38 to 66% of the need, half on average, about the same share each person gets in the plan for fifteen. The low end is four people on 171-day Moon stays with an empty base in between: every crew starts from bare trays.

## Six ways compared, five crew calendars
| Way to sow | CO2 to bring (kg) | Area lost | Food need met | Worst upset, CO2 (kg) | Passes |
|---|---|---|---|---|---|
| All four rooms from the start | 432 to 5,274 | 0 to 40% | 55 to 97% | 7,495 | no |
| Room by room | 0 to 464 | 0 to 42% | 40 to 68% | 2,061 | no |
| For the people there now | 0 to 200 | 0 to 39% | 40 to 68% | 151 | no |
| For the people on the calendar | 0 to 14 | 0 | 40 to 64% | 430 | no |
| **Weekly forecast, calendar and people there** | 0 | under 1% | 38 to 66% | 0 | yes, found afterwards |
| Weekly forecast, only people there | 0 | under 1% | 38 to 54% | 0 | yes, found afterwards |

The five calendars: on the Moon four people every 182 days (NASA's published pace), every 86, and every 43 up to fifteen; on Mars 4, 8, 15 and 6, 12, 15, one flight window apart.

## Four people and two rooms (OI-621)
G1 and G2 full run 0.71 kg of CO2 a day short for four people. Burning toilet solids and kitchen scraps would close about 62% of that [CL]. The forecast closes the rest by leaving some trays empty. No extra CO2 and no fifth person are needed.

## Checks
| Check | Result |
|---|---|
| Fifteen people from day 0 give E-526's lowest store | 196.5 kg against 196 |
| The gap for four people | 0.71 kg a day, as in the first sums |
| All rooms for four people must fail | fails |
| Wheat at 78 g of oxygen a day; waste back in 2 days | the forecast still passes |

## Predictions
Right: P1 (all rooms fail), P2 (room by room fails for four), P6 (waste does not close the whole gap). Half right: P3 (sowing for those present loses crops on Mars, but it also needs CO2). Wrong: P4 (the calendar rule does not pass) and P5 (four people get 40% of their food on short Moon stays, not half).

## What went wrong in this study
- My script sowed a whole base in one day after it had stood empty. I saw it on the chart. Fixing it took two tries, and the check against E-526 caught both slips (amendment A2). In the first, faulty run P5 looked right.

## Not proven
- One carbon model, no crop trials. Waste is burned on time and evenly.
- Nobody has counted the crew hours, or tested whether lights and pumps run well with part of a room empty.
- At an empty base everything is off. Robots growing crops with nobody there were not looked at.

**Decision:** DR-221 [CL]. **Sheet:** D-416. **Maturity:** one look.
