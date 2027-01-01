# E-560 and E-561: a lighter walkthrough, and where every cable in a growth room runs

2027-01-01, Rev GS. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## In short
- **Every cable of a growth room now has a way.** Until now no sheet and no 3D view showed one. Six trays carry them: two under the ceiling, one on each long wall, two under the floor. They are in the walkthrough and on the new sheet D-424.
- **One burnt tray can't stop a room.** Fans, coolant pumps and plant food pumps are there twice, and the two halves never share a tray.
- **The cables warm up, and nobody had counted that.** 1.7 to 4.1 kW on average. In the busiest hours the base would then ask for 339 kW (Moon) and 341 kW (Mars), where 337 is allowed. So in six hours a day the freezers and the dryer wait and the lamps dim by about 1%.
- **Some things hang too high.** Top lamps, trays and some sensors are 2.5 to 4.6 m up, and there is no ladder or step for the rooms. That is new open item OI-643.
- **The walkthrough is lighter.** A phone draws the cut view in 428 pieces instead of 606, and the picture is the same.

## E-560: a lighter walkthrough

| Rule | Result |
|---|---|
| Under 500 drawing calls in every state, phone and computer, both worlds | Yes: at most 428 and 488 (606 and 709 before) |
| At most 0.5% of the pixels differ | Yes: 0.0022% at most |
| 400 taps in each view give the same part | Yes, all |
| Walk, tap, sign and way checks no worse | Yes |
| The checker's list of sizes is up to date; its rules on sizes, counts and load read true | Sizes and counts yes. Load no: on a computer the view along the corridor takes 684 calls and one view of the Moon base 516, over the 500 that E-480 set. Phones stay under |

Planted parts were caught, and the old way against itself gave no difference. Of twelve old sizes on the checker's list all twelve were an old list or an old way to measure. One real fault turned up beside them: the text of the water panels was out of date.

I had expected 280 to 380 calls. Wrong.

## E-561: cables in a growth room

**What I compared.** Three ways to feed the lamps (one cable each, one for two lamps, one for a whole rack side) and three places for the trays (overhead and under the floor; all under the floor; all on the walls).

| | Chosen | Why the others failed |
|---|---|---|
| Lamps | One cable for the two lamps of a rack side at one height | A cable for a whole rack side is too big for its breaker and darkens almost a fifth of the room. A cable each weighs the same, with more pieces |
| Trays | Overhead, on both walls and under the floor | The other two have two trays only, so two of three voting sensors would share one |

| Rule | Result |
|---|---|
| Every part on the sheets has a cable | Yes: 101 kinds of parts. The left-out tag was noticed |
| Size, breaker, at most 3% voltage drop | Yes: 2.6% at most |
| Trays at most three quarters full | Yes: 66% at most |
| A and B apart; three sensors that vote in three trays | Yes |
| One failed cable darkens at most an eighth | Yes: a sixteenth |
| 10 mm to everything else, all four rooms, robot and lifts and people included | Yes: 657 pieces, the nearest at 10.6 mm |
| Every end can be reached from the floor | **No: 13 places are too high (OI-643)** |
| Control: the six circuits of D-412 come out as printed | **Five of six.** For the harvest controller the rule gives a 3 A breaker and D-412 prints 4 A. The wire is the same. The reason isn't in the old report |

**Heat and power** (amendments A3 to A6)

| | Before | Now | Allowed |
|---|---|---|---|
| Average, Moon | 296 to 303 kW | 297 to 307 kW | |
| Average, Mars | 298 to 305 kW | 300 to 309 kW | |
| Worst hour, Moon | 334.2 kW | 338.7 kW | 336.8 kW |
| Worst hour, Mars | 336.3 kW | 340.7 kW | 336.8 kW |
| Light with one reactor out | 79 to 82% | 77.5 to 81.5% | my line: 78% |
| Heat at the peak | 345 kW | 350 kW | |

- The line of 78% is missed by half a point. I keep that as a fail. The food reserve still holds: Mars with one reactor out for the whole stay needs 1.58 of 2.0 t, and with two out the 2.0 t last 297 days (305 before).
- These figures count the room heaters as if they never stopped. With the heaters at rest the lamps on Mars dim by 0.5 kW and the light would be half a point better. I thought of that after seeing the result, so it is only mentioned here.

**Also put right.** Rev GR raised the busiest hour on D-200 and forgot three sheets: D-203 still said 335.9 kW, D-402 and D-409 had the older heat of the Earth twin. All carry the new figures now. On the Earth twin the heat to reject is 306.6 kW and a design day takes 437 kW.

**Weight.** 842 kg of cable and 412 kg of trays and hangers in four rooms. I had said 60 to 130 kg a room; it is 278 to 352. Mass register v1.24: 0.8 to 1.4 t more on both worlds, and 0.2 to 0.6 t for taking the heat away. Some tray was counted before, and so was 15 m of cable for every instrument (E-505); the low end leaves both out.

**What my judge missed at first** (A7). It compared the new pieces with everything else, but not with each other. Two cables ran through other cables, one through the edge of its tray, three began just beyond the end of theirs, and a panel, a short tray and two cables hung a few centimetres from what should hold them. Two older checks found it. All are mended, and the judge looks at this too now.

## What is not known
- Most sensors have no body in the 3D model. Their places are mine [CL].
- Weight of the insulation, fill of narrow trays and the weight of trays are planning values. NEC tables are from memory.
- Cables in the commons and the cellar are not drawn yet.
- Two pumps of a pair stand 0.4 m apart. A fire at the pumps themselves is another case than a burnt tray.
- The rule that every end must be reached named a service step on D-414. There is none; I had believed it without looking (amendment A5).

## Next
What holds the pipes and ducts inside the rooms, and a step or ladder that holds on to the racks.
