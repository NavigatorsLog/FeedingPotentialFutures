# E-535: CO2 from the Mars air, and whether to carry more to the Moon
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** E-534's rule keeps the CO2 store safe by growing less, about a third of the food. Mars has CO2 outside the door, and the design already takes it in: Christopher approved it in DR-50, and D-403 draws a filter and a compressor. **I had left it out of E-526, E-530 and E-534, and found it only while drawing this up.** So the idea is not new. New are what it is worth, its size, and that a plain compressor will not do.

## In short
- **On Mars the intake is worth having.** Six small freezers that catch CO2 from the outside air lift the garden from 35% to 49% of the food need. On 300 fresh crew calendars 292 hold up; without the freezers 209 do.
- **It pays for itself in one stay.** The freezers with one spare weigh perhaps 105 to 350 kg. They save about 1.3 t of Earth food for each crew.
- **It must be a freezer, not a plain pump.** Mars air holds about 0.06% carbon monoxide. A plain compressor, as drawn until now, would bring in 20 times what people may breathe on a long stay. A freezer leaves nearly all of it outside.
- **Hours become the limit.** With hand times, 44% of weeks go over the two specialists' nominal time. With the automation planned in E-421 none do.
- **On the Moon, do not carry CO2.** A crew would have to pack about 65 kg of CO2 and tank to save about 43 kg of food.

## Mars
| | Repaired forecast, no intake | Sow all that can be harvested, six freezers | The same, no intake |
|---|---|---|---|
| Calendars that hold up, of 300 | 300 | 292 | 209 |
| Food need met, median | 35% | 49% | 40% |
| CO2 taken in, kg a stay (median, most) | 0 | 868, 2,044 | 0 |
| Weeks over nominal hours, by hand | 24% | 44% | 31% |

| Gate | Result |
|---|---|
| Holds up on fresh calendars (0.90) | 0.952, pass |
| At least 10% more food, and lighter than the food it replaces | 39% more; pass |
| Carbon monoxide under 17 mg/m3, no scrubber counted | 3.4, pass |
| Other gases raise the pressure by at most 1% | 0.04%, pass |
| At most 1% of the power from three reactors | 1.8 kW, 0.66%, pass |
| Hours within the nominal time | fails by hand |
| A plain compressor must fail | 339 mg/m3, fails |

**The freezer.** NASA Kennedy ran small cryocoolers that each froze out about 54 g of CO2 an hour for about 240 W. Six would catch about 7.8 kg a day at best; I counted 70 to 100% of that and a month's stop each year.

**How it would sit.** Dust filter, freezers in pairs (one freezes while one warms), a flush of the leftover gas to the outside, a check for carbon monoxide, then into the CO2 store SK-CO2-HAB. D-403 now says so. Filter, dust purge, place and a test are open (HOLD 107, OI-239). E-088 put the crops' need at 9.0 kg a day when no waste is burned, so six freezers cover most of that too.

## Moon
**The rule I froze says carry CO2, and I am not acting on it.** It compared the food saved with the CO2 that turned out to be used, a ratio of 3.5. A crew has to pack before it knows. To be covered nine times in ten it must pack 38 kg of CO2 and about 27 kg of tank for each crew, and it saves 43 kg of food, a ratio of 0.66. So the Moon keeps the repaired forecast. The rule was badly made; that is my error.

On the Moon alone the repaired forecast passes 261 of 300 fresh calendars, short of the 0.90 bar (lower bound 0.834). In 38 of the 39 that fail, a crew left early. Of the 233 calendars where nobody left early, 232 pass.

## Predictions
Right: P2 (35 to about 50%), P3 (carbon monoxide rules out the plain compressor), P5 (hours become the limit). Wrong: P1 (six units, not three) and P4 (by the rule as frozen).

## What went wrong in this study
- I planned it as if the intake were new. The record had it since November; I had searched for "Mars air" and missed "outside air".
- The Moon rule, as above.

## Not proven
- Desk study. The freezers were run in a laboratory in Mars-like gas, not on Mars. Their weight, and the 1% of other gases that slips in, are my guesses.
- What frozen dust, cold seasons and thin air do to them is a rough guess.
- The food figures rest on E-534's model.

**Decisions:** DR-222, DR-223 [CL]; DR-223 changes how DR-50's intake works, not whether there is one. **Sheets:** D-403, D-416. **Maturity:** one look.
