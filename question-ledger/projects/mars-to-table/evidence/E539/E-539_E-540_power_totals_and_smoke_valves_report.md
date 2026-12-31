# E-539 and E-540: every power load counted once, and a second way to stop smoke
AI safety gate not yet passed; human review required (DR-25). 2026-12-30. Methods written down and fixed before the run; one amendment, dated.

## In short
- **The food system uses about 3 to 6% more power than its printed total.** D-200 said 288.4 kW. With every load counted once it is 296 to 302 kW on the Moon and 298 to 304 kW on Mars, on average.
- **Four reactors still carry it,** even in the worst hour of the day with the biggest cooking burst. It is close: 336 kW against the 337 allowed on Mars.
- **With one reactor out the crops get 79 to 82% of their light,** not 81 to 83%. The 2.0 t food reserve still covers a whole Mars stay in that state: 1.45 t is needed.
- **Two reactors out for good is covered for 305 days on Mars,** not 314.
- **The cooling was asked for too little.** The habitat has to take away 345 kW at the peak, not 315. It is 362 kW if the same loop cools the converter station.
- **Smoke:** no air duct had two devices that shut on smoke, and the two main ducts of the commons had none. Each has two now, and a hand switch by the hatch.

## Where the missing power was

| Load | kW, average | Where it had been |
|---|---|---|
| Robots in the harvest cells | 2.6 to 7.7 | on D-200, beside the total |
| Commons light, fans, controller, mill | 2.3 | in a note on D-200 |
| Corridor fan coils, emergency loop on standby, battery heaters | 0.9 (Moon), 1.1 (Mars) | in the shedding sums only |
| Dryer, root store, thresher, repair room, cellar | 0.6 | on D-514 (E-538) |
| CO2 freezers, Mars | 1.8 | on D-514 (E-538) |
| Fan of the commons fan coil, control boards, corridor lights, Lookout room, small loads | 0.8 to 2.5 | in no total at all |

A script read all 741 machine names on the 66 sheets and gave each one a class. None was left over. With one class taken out on purpose, it noticed.

## Light and food with reactors out

| Reactors running | Crop light, Moon | Crop light, Mars | Printed before |
|---|---|---|---|
| 3, robots on | 79.5 to 82.3% | 79.4 to 82.2% | 80.8 to 82.9% |
| 3, robots stopped | 82.7 to 83.4% | 82.6 to 83.3% | 84.0% |
| 2 | 47.4 to 48.1% | 47.3 to 48.0% | 48.8% |
| 1 | 12.2 to 12.9% | 12.1 to 12.8% | 13.5% |

- With the CO2 freezers running, Mars has about 0.6 points less with three reactors, and less than 0.4 with fewer. They run in step with the light: fewer crops need less CO2 [CL].
- **Mars, one out for a whole stay, robots on:** 1,454 kg of reserve food (was 1,323). With wheat lost as well: 1,619 kg (was 1,492). Both fit in 2.0 t.
- **Mars, two out from the first day:** 2.0 t lasts 305 days (was 314). One left: 203 (was 206).
- **Moon, 2.0 t:** 662 days with one out and robots on (201 needed), 259 with two out, 155 with one left. The last is short of the 171 days between flights, as before; the extra flight of DR-52 covers it. If the crops already growing are counted, one left gives 204 days (was 206; A2).

## Heat, cables, mass
- **Heat.** Rooms and galley give 315 kW at the peak. All loads give 334. Converters inside the base lose 11 more. The converter station (D-204) loses 16, and D-204 hangs it on the base loop. The radiator grows from 813 to 1,473 m2 to about 890 to 1,614 m2, or 932 to 1,690 with the station.
- **Cables.** The main breaker (4,000 A) needs 3,353 A and holds. The freezers stand outside by the habitat end, with 15 m of cable instead of 29.5 [CL].
- **Mass.** 0.1 to 0.4 t for the extra cooling. The freezers themselves (0.11 to 0.35 t) had been left out of the mass list since E-535; they are in now. Moon 242.5 to 301.8 t, Mars 253.2 to 320.2 t (register v1.17).
- **Earth twin.** Site load on a 40 degC day about 431 kW (was 422).

## Smoke: what was wrong and what changes

| Ducts through a wall | Shut on smoke before | Now |
|---|---|---|
| Growth rooms, 8 | one damper each | damper and tight valve |
| Commons, supply and return | nothing | damper and tight valve |
| Commons exhaust | one damper | damper and tight valve |
| Corridor, 4 | one damper each | damper and tight valve |

- The tight valves were already drawn. They were told to shut on a leak, but not on smoke. Now they shut on both, by a relay of their own.
- One damper is new (DMP-C1-05). DMP-C1-03 was there and gets a smoke order.
- A hand switch by each hatch cuts the current that holds the valves open. It needs no controller.
- With one device stuck, about 1.6 m3 of smoky air gets out before the other shuts, against 16.5 m3 if someone has to notice. That needs a valve that shuts in 2 seconds.
- In the commons, 15 people have about 5 hours before the CO2 passes NASA's one hour limit.

**One of my own rules failed and still fails.** Shutting the tight valves lets the pressure of a small fire rise 12 to 31% more than dampers alone; I had allowed 10%. In real terms that is 0.05 to 0.29 kPa more after five minutes. The hatch's air valve already has to deal with more than that (E-518). I adopted the change all the same, as a judgement made after seeing the numbers [CL]. A fire engineer should look at it.

**Worth knowing:** a 5 kW fire in a closed room raises its pressure by about 1 kPa in five minutes, with or without this change. The hatch cannot be pushed open against that. The crew must turn the lever of its air valve first (E-480).

## Checks
- **Controls.** With the old loads the sum gives the old light (84.0, 82.9, 80.8, 48.8, 13.5%). The reserve model, run unchanged, gives E-453 and E-456 again to the last digit. The Earth sum missed by 0.11 kW at first, because I had typed a rounded factor (A1).
- **Predictions, E-539:** P2, P4 and P5 right. P1 half right: 1.5 to 3.1 kW on the Moon, 3.3 to 4.9 on Mars, where I had said 3 to 6. P3 wrong: the cooking burst fits.
- **Predictions, E-540:** Q1 right. Q2 wrong: half of the rule fails. Q3 half right: option A alone was not enough, option D (A plus two dampers) is taken.

## What went wrong, and is kept
1. E-538 took "light now" from E-200, which E-216 had replaced. Its 0.24 points for the new machines should read 0.23. No decision changes.
2. The name DMP-C1-03 had been used twice since E-537. The cellar vents are DMP-C1-06 and -07 now.
3. I had counted one corridor duct as two (A1).
4. In the ledger I had set a Mars figure, 203 days, beside the Moon's 155. A blind reader found it. The Moon figure is 204 (A2). My first run of A2 was void: the old model had stopped, and my control read its old result and passed.
5. The new notes first ran into the title block on four sheets. The drawing build did not notice. A new check does.

## What this does not show
- Nothing is measured. The smallest loads are guesses, and heat is taken equal to electricity.
- The worst hour assumes the light schedule of DR-82. There are about 1 kW to spare on Mars in that hour. Any new machine has to share the cooking limit or wait.
- No fire was lit and no valve was timed. Detection in 30 seconds is a guess.
- The hatch sums leave out heat lost to the walls, so real pressures rise more slowly.

**Open:** OI-634 (smoke valves: timing, own relay, false alarms, fire review), HOLD 72 (separate channels), HOLD 199, OI-311 (a test of fire isolation). OI-633 is closed.

Sources: SRC-456; E-134, E-156, E-173, E-177, E-216, E-368, E-386, E-453, E-456, E-475, E-485, E-488, E-518, E-535, E-538; D-100, D-200 to D-205, D-310, D-403, D-501, D-600, D-700 (Rev GL). Files: evidence/E539.
