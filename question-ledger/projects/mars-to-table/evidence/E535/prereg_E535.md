# E-535 preregistration: CO2 from the Mars air, and whether to carry more to the Moon

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-30 before any run of this study. Inputs with sources: inputs_E535.json (DR-136). [CL] marks Claude's own choices.

## Why
E-534's repaired rule keeps the CO2 store safe by growing less: about a third of the food. An exploratory sum there showed that sowing everything the crew can harvest would give about half on Mars, for a middling 1.2 kg of extra CO2 a day and 4.1 kg at the high end, and 40% on the Moon for 0.65 kg a day. Mars has CO2 outside the door. The Moon has none.

## What is compared
E-534's rough world (W2), its calendars and its rule **F\***. Against it, **S**: sow everything that the people already there can harvest, nothing while the store is under a quarter, lights dimmed under a quarter. On Mars S has an intake of n freezer units; on the Moon S gets its CO2 from Earth.

## Rules
- **Size.** On the 75 Mars calendars of set A: the fewest units (0 to 8) for which S holds up by E-534's pass rule (at most 100 kg brought, at most 5% of the area lost, lower bound at least 0.90). One spare is added for weight. Written down before set C is drawn.
- **M1. Holds up.** With that size S holds up on the 300 fresh Mars calendars of set C.
- **M2. Worth it.** S feeds people at least 10% more than F\* on set C by the median calendar, and the units, at the heavy guess, weigh less than the Earth food they replace in the median calendar.
- **M3. Safe to breathe.** Over a whole stay in the air of the first-phase base, with no scrubber counted, carbon monoxide stays under 17 mg/m3 and the other gases raise the pressure by at most 1%.
- **M4. Power.** At most 1% of what three of the four reactors give.
- **M5. Hours.** As in E-534: in the median calendar at most 5% of weeks over the two specialists' nominal time.
- **Adopt the intake** (as a design choice, HOLD until drawn and tested) if M1 to M4 pass. If only M5 fails, adopt it and say that hours, not CO2, are then the limit.
- **Moon.** Carry CO2 for S only if the Earth food it replaces weighs at least 1.25 times the CO2 and its tanks, in the median calendar of set D. Otherwise the Moon keeps F\*.

## Controls
- With no units and no supply S must fail on Mars.
- With the intake set to zero the new script must give E-534's F\* on set A to the last digit.
- **Must fail M3:** a plain compressor that brings in all of the Mars air.
- Bookkeeping to 0.1 kg in every run.

## Predictions
- P1. Three units are enough.
- P2. Median food on Mars goes from about 35% to about 50%.
- P3. The freezer passes M3 and the compressor fails it, by carbon monoxide.
- P4. The Moon rule says: do not carry CO2.
- P5. M5 fails: with that much growing, hours become the limit.

Desk study, one look: maturity 1 at most.
