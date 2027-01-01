# E-556 and E-557: the corridor's own air, and every small load in the total

2026-12-31. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Sums on a desk; nothing measured.

## In plain words
- **The corridor must not go without air during meals.** My last report said its air lasts an hour and a half with the openings shut. A double sitting takes 137 minutes. Shut in meals and night boosts, as it was, carbon dioxide would climb to 5.7 and up to 18.7 mmHg. The limit is 3.
- **Six small spring dampers fix it,** one in each opening. A pair opens when somebody is there, which the carbon dioxide sensor sees (2.3 mmHg), and shuts at 1.8. Smoke or a power cut shuts all six within 25 seconds. After smoke nothing opens by itself.
- **They weigh 5.8 kg together and use 9 W.** The worst hour stays at 2.995 mmHg.
- **On the way I found wasted crop light.** An older rule of mine let lamps dim while a room's dampers were still half shut. Now the dampers open earlier.
- **All small loads are in the power total now.** Everything still fits. On Mars less than half a kilowatt is left in the worst hour.

## The choice for the openings
| Way | People have air | Commons keep their meal air | Growth rooms not hurt | Taken |
|---|---|---|---|---|
| A: always open | yes | no, 596 of 670 m³/h | no | no |
| B: shut in meals and boosts | no | yes | yes | no |
| C: opens where people are | yes | yes | no | no |
| D: like C, shut in meals and boosts | no | yes | yes | no |
| E: like C; in a boost the air comes from the commons | yes | yes | yes | **yes** |

Smoke was no problem for any way: at most 0.60 m³ gets through with one device stuck, 1.65 is allowed. In a boost the commons keep 252 m³/h, enough for 3.8 people at any time.

## The lamps
Lamps in a room dim when its oxygen gets 0.4 point above the corridor's. That rule is from E-544, and I never said what it costs. It costs light even with no boost and no corridor.

| If wheat makes this much gas | Light lost before | Now |
|---|---|---|
| 56, our plan | up to 1.3% of a day | 0.0% |
| 78 | 1.8% | 0.1% |
| 96 | 4.7% | 1.2% |
| 129 | 10.7% | 7.7% |

Two rules were in each other's way. A room's dampers were fully open only at 0.45 point, but the lamps dimmed from 0.40. Now they are open at 0.35. And the four rooms shared 494 m³/h all day, which is what is left during a **meal**. Now that limit holds only during meals (446 with the corridor). The price: 24% more air moves through the rooms, and with it more water vapour to the habitat.

## Power (D-200)
| | Before | Now | Allowed |
|---|---|---|---|
| Average, Moon | 296 to 302 kW | 296 to 303 kW | |
| Average, Mars | 298 to 304 kW | 298 to 305 kW | |
| Worst hour, Moon | 333.8 kW | 334.2 kW | 336.8 kW |
| Worst hour, Mars | 335.9 kW | 336.3 kW | 336.8 kW |

Light for the crops with a reactor out falls by 0.2 point at most.

## How it was checked
- Rules, inputs and programs were fixed and hashed before each run. Three amendments, each before the next run.
- **In the first run no way passed.** One rule blamed the openings for light that the lamps lose anyway. I changed the wording to what the openings add, and say so here: the limit stayed at 1%.
- The model repeats E-522 and E-544 exactly. An opening stuck shut fails, as it must (85 mmHg).
- One try did nothing: lifting the 494 limit alone (way F).
- The load program repeats E-539 exactly. All 771 machine names have a class; one taken out was noticed.
- My eight guesses: three right, one nearly, four wrong. I had expected way C to win, and less than 1% light lost at 96.

## What this does not show
- Real gas figures for our wheat (TP-37), and dampers at cabin pressure.
- How long a sensor takes to notice people. The sums take it as well mixed.

**Changed:** D-200, D-310, D-420 (new safety function SF-58), D-514, load-shed plan addendum 3. **Narrowed:** OI-641, OI-638, OI-542.

Sources: SRC-514; E-522, E-539, E-540, E-544, E-553; DR-94. Files: evidence/E556.
