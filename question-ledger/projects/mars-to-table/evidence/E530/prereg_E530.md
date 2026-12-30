# E-530 preregistration: planting that follows the crew who are really there

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-30 before any run. Inputs: inputs_E530.json. [CL] marks Claude's own choices.

## Why
Christopher, 2026-12-30: fifteen people will hardly all land at once, so the growing may have to be staggered to match the crew that will really be there. He has no numbers in mind and asked for current mission plans as the guide.

## What is measured, and with what
E-526's carbon model, unchanged: people breathe out CO2, crops take it up, straw and leaves give it back when burned. New is a sowing calendar, one batch a week for each crop and room, that decides at each slot whether to sow.

**Six crew calendars:** three for the Moon (4 people every 182 days; 4 every 86; every 43 up to 15), two for Mars (4, 8, 15 and 6, 12, 15, one window apart), and fifteen people from day 0 as a check.

**Four ways to sow:**
- **All:** all four rooms full from day 0, as the design for fifteen.
- **Rooms:** two rooms for up to 7 people, three from 8, four from 12, each sown full when enough people are there.
- **Present:** sow a batch only if the people there now breathe out enough for everything growing plus this batch.
- **Plan:** the same, but counting the people the calendar says will be there while this batch grows, and never sowing what cannot be harvested before the base is empty. It also stops sowing while the CO2 store is under a quarter.

With nobody at the base nothing is sown, lights go off, and what still grows is lost.

## Rules
- **V1.** In every planned calendar no CO2 has to be brought beyond the full store at the start.
- **V2.** In each of the six upsets at most 100 kg has to be brought.
- **V3.** At most 5% of the sown area is lost because nobody is there to harvest.
- **Choice.** Among the ways that pass V1, V2 and V3 at today's wheat rate, the one that feeds people most, averaged over the five real calendars.

Reported for each: CO2 brought, CO2 let out, share of the food need met by the garden, area lost, longest time with no harvest.

## Controls
- Fifteen people from day 0 with all rooms sown must give back E-526's lowest store at today's wheat rate, 196 kg, within 5 kg.
- Four people with G1 and G2 full must be about 0.71 kg of CO2 a day short once running, as in the scoping sums.
- **Must fail:** all rooms sown full for 4 people.

## Predictions
- P1. All fails V1 in every calendar that starts with 4 or 6 people.
- P2. Rooms fails V1 for 4 people, because of the 0.71 kg a day.
- P3. Present passes V1 but fails V3 on Mars, where the base stands empty.
- P4. Plan passes V1, V2 and V3 and is chosen.
- P5. With 4 people and Plan, the garden still gives at least half of their food.
- P6. Burning toilet solids and kitchen scraps closes less than the whole gap for 4 people.

Everything is also run with wheat at 78 g of oxygen a day and with waste back after 2 days, reported, not scored. Desk study, one look: maturity 1 at most.
