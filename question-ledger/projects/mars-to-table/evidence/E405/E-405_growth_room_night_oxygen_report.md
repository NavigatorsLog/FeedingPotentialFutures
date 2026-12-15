# E-405 report: how many crew can work in a growth room at night (OI-539)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Decision DR-137. Preregistration prereg_E405.md, frozen with inputs_E405.json and run_E405.py in FROZEN_E405.txt before the run. The flow figures at the end are post hoc and marked as such.

## In plain language
- **On today's design, no one should work in a growth room at night.** In the worst case even an empty room ends the night only 0.04 to 0.15 mmHg above the 127 mmHg floor. One working crew member pushes it under.
- **The cause isn't the crops; it's a thin margin everywhere.** The lowest oxygen the habitat is allowed to supply (33.8%) sits just 0.1 point above the level that gives 127 mmHg (33.71%). Any closed room with anything breathing in it starts on the edge. That is why the commons needed DR-94's extra air at meals.
- **If the room starts a little higher, at 34.0%** (E-204's normal starting value), 2 crew can work the whole night in every room.
- **To let 4 crew work at night,** a room needs about 400 m3/h of habitat air, against the 29 to 52 m3/h it gets now. That's the same kind of fix DR-94 made for the commons.

## Results (design case: start at 33.8%, all crops dark, 8 h worked, work factor 1.5)
| Room | Crop night uptake (mol/h) | Empty room lowest (mmHg) | Most crew holding 127 |
|---|---|---|---|
| G1 | 1.70 | 127.09 | 0 |
| G2 | 2.18 | 127.04 | 0 |
| G3 | 1.71 | 127.12 | 0 |
| G4 | 1.51 | 127.15 | 0 |

**Rule outcome:** limit 0 from oxygen (the shelter cap of 6 doesn't bind).

**Sensitivities** (reported, not used for the limit):
- **Nominal start of 34.0%:** 2 crew in every room.
- **Lowest dark breathing fraction (0.1):** 1 crew in G3 and G4.
- **Highest dark breathing fraction (0.3):** even an empty G1, G2 and G3 falls below the floor.
- **Crop oxygen ±30%, work factor 1.0 to 2.0, half exchange air:** 0 in every room, except G2, where an empty room falls below the floor with crop oxygen 30% higher.

**Controls:**
- C1 reproduced E-301's commons case exactly (126.68 mmHg).
- C2: halving the exchange air never raised the headcount.

Both pass.

## Post hoc: exchange air needed at night (not preregistered)
| Crew | G1 | G2 | G3 | G4 |
|---|---|---|---|---|
| 2 | 219 | 248 | 222 | 209 |
| 4 | 399 | 423 | 402 | 394 |
| 6 | 569 | 588 | 567 | 559 |

All flows are m3/h. One room at a time at about 425 m3/h, plus the 167 m3/h spine trunk, fits the 1,164 m3/h spine duct. It would not fit alongside DR-94's 670 m3/h meal boost.

## What this means for the open question
The growth-room headcount is no longer a free choice. On today's air it is set by oxygen at night. Three ways to set it, for Christopher's decision (OI-541):
- **A. Day work only.** No routine work in a growth room during its dark period. Emergencies use a portable oxygen monitor (as OI-303 already proposes).
- **B. Night boost, like DR-94.** About 400 m3/h of habitat air into an occupied room at night allows 4 crew, one room at a time and not during meals.
- **C. Entry gate.** Up to 2 crew may enter at night only if the room's analyzer (DR-75) reads at least 34.0%.

Separately, the thin margin between the habitat band (33.8%) and the floor (33.71%) shows up in every closed room. Whether the habitat band itself should sit higher is a question for the habitat interface (IR-09).

## Limits
- **Daytime not modelled:** the crops make oxygen in the light, but seedling stages make little, and that isn't checked.
- **Approximations:** crop oxygen is scaled from E-204's P9 values by lit area [CL]. The work factor is Claude's choice. The room is treated as well mixed.
- **Checker change:** tools/check_inputs_rule.py was amended (v1.1) during this run so that a table nested under a sourced object inherits that source. E-405's inputs failed v1.0 only on nested tables.
