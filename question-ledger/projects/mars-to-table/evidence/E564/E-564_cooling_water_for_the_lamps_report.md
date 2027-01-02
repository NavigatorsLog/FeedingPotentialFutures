# E-564: cooling water for the lamps

2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Sums and a 3D model; nobody has built any of it.

> **Correction, 2027-01-02 (E-569).** The reach test of this experiment skipped everything below the floor and did not say so. What it says holds for what stands above the floor. Below it, a short woman and a tall man reach 56 to 61 of 121 to 125 older joints, valves, pumps and filters of a room, in Rev HA (OI-655).

## In plain words
- **The lamps of the big rooms give off so much heat that air alone can't carry it away.** That's why Christopher chose to let water take 30% of the lamp power (DR-73). The fans and ducts are drawn for that. But no pipe led to any lamp.
- **Every lamp needs cooling, not half of them.** The record read the old sheet wrong. With bars behind half of the lamps, water takes 15 to 21% of the power. Behind all of them, and with a cold wall in the two cabinets, it's 32 to 45%.
- **The valve on the old sheet couldn't work.** Water from the loop is 14 degC. In the moist air of a growth room anything colder than 17 degC drips. So warm water has to be mixed in, and the old valve asked that warm water to run uphill against the pump.
- **A jet does it.** Cold water shoots through a nozzle of 3 to 6.5 mm and drags warm water along. Out comes water of 19 degC. It needs no pump of its own and no signal. The coolant pumps work a little harder for it, 0.05 to 0.13 kW a room.
- **The cold bars stay on the rack.** A lamp hangs under them on two clips and comes off dry.
- **The pipes are laid in all four rooms,** with clamps, valves and joints, and people can reach every one of them. All of it weighs 1.0 to 1.4 t, a third of a ton of that is water.

See it in the walkthrough: **Lamp water**, and the jets under **Under the floor**. New sheet: D-427.

## How much heat the water takes
| Cold bars behind | Without cold walls | With a cold wall in each cabinet | Needed |
|---|---|---|---|
| half of the lamps | 15 to 21% | 17 to 25% | 30% |
| the lower two shelves | 22 to 31% | 25 to 35% | 30% |
| all lamps | 29 to 41% | **32 to 45%** | 30% |

Share of the lamp power, low to high. Only the last one passes at its low end. Without any water G3 and G4 fail: ducts would fill 28 and 31% of the room.

## Every rule
| | Found | Allowed |
|---|---|---|
| Water to the lamps, full light to a fifth, 14 or 10 degC back | 19 degC, or the valve is shut (G4, a fifth of the light, 10 degC back) | 18.2 degC or more |
| Lift of the jet against the loss on the way | 1.29 to 1.70 times | 1.25 times |
| Nozzle | 3.2 to 6.5 mm | 2.5 mm or more |
| Fastest water | 1.3 m/s | 1.5 m/s |
| Water in a half loop, G1 and G2 | 98 to 106 L | 106 L |
| Water in a half loop, G3 and G4 | 144 to 156 L | 164 L |
| Nearest thing to a new pipe | 9.9 mm | 10 mm, judged at 9.8 |
| Stress between hot and cold | 150 MPa | 172.5 MPa |
| Push on a clamp | 233 N | 500 N |
| Sag | 4.2 mm | 5 mm |
| Joints and valves out of reach, above the floor | 0 of 374 | 0 |
| Jets, valves, strainers, hose ends with no place to kneel | 0 of 64 | 0 |

**In each room:** 118 to 126 pipes, 84 to 88 clamps, 20 to 22 valves, two jets. Half loop A cools the 16 lamps at the hatch end, B the 20 to 22 at the far end.

## What I expected, and what came
| Expected | Came |
|---|---|
| Half of the lamps fail | yes |
| The lower two shelves fail at the low end | yes |
| All lamps with cold walls pass, without them they just miss | yes, 29% without |
| The jet passes, nozzles of 3 to 6 mm | yes, and nearly: 3.2 to 6.5 |
| Water fits the drain tanks in G3 and G4, not in G1 and G2 | yes; thinner pipes in G1 and G2 then made it fit |
| New weight 0.3 to 0.9 t | **no, 1.0 to 1.4 t** |

## How it was checked
- **Two checks against the outside.** The same sum gives 63% for a greenhouse trial where 63% was set from measurements (SRC-521). A second sum of the jet, from momentum, gives the same lift to four digits.
- **The layout was fitted, then judged.** I moved pipes until a judging program found no clash. That part is no test. The test came after: the pipes were built into the walkthrough, and exact distances were measured there. It refused one pipe beside an old clamp bar in two rooms. The bar moved by 3 mm, and nothing was refused after that.
- **The work of E-563 was judged again,** because pipes now stand where people stand: 594 cases. Six were refused at first. In each room the short woman had to step aside for a new pipe and then touched a cable tray; in two rooms the tall man stood behind the end wall. Other places to stand were found, and none is refused now.
- **Planted faults:** a riser 15 cm into a tray, a clamp off its post, mains without hangers (they sag 129 mm) and a valve behind a rack were all refused. The valve alone and water straight from the loop fail in the sums.
- **Two planted faults weren't faults.** A riser without clamps holds, because twelve short pipes carry it. A hand reaches a valve in the middle of a shallow rack. I put two real faults in their place (A6).

## One thing got worse, and an older fault came to light
Eleven escape lamps had to move 75 mm for the pipes, so I ran the light sums of E-547 again. Nobody had done that since clamps, trays and straps were added.
- **In G1 one spot on the way out stays dark when one certain lamp is dead.** Before, it had 0.57 lux; the rule asks for 0.55.
- ~~**The corridor, G3 and G4 have dark spots even with every lamp lit,** and had them before this work too. In the corridor the ordinary lamps hang right under the escape lamps.~~ **G3 and G4 have dark spots even with every lamp lit,** and had them before this work too. In G3 and G4 a clamp sits a centimeter under one.
- **Correction of 2027-01-01 (E-565): the corridor was never dark.** My program had added the height of the corridor floor twice, so its lamps hung above the ordinary ones in the sum, not in the model. E-565 moved and added lamps, and every space passes now.
- So "nothing else breaks" isn't fully met. The lamps get new places in the next piece of work (OI-649).

## My mistakes
- The first jet sum missed a term; the second sum showed it (A1).
- The next one allowed a jet that can't exist, and it looked wonderful. Shapes that give no lift are refused now (A2).
- In the first stress sums some pipes hung on nothing, because two pipes that start at one point overwrote each other. Those numbers are void. After the repair the layout failed at 194 MPa, and I changed the layout, not the limit (A4).
- One wide plate for each lamp was my first idea. It fails: it takes heat out of the room air and gives too much of the lamp's heat back to it (A2).

## What this does not show
- **Nobody has built a jet this small for this job.** It needs a trial with a real nozzle, valve and lamp (OI-647, HOLD 208). If it fails, a small pump for each half loop takes its place.
- The freeze push with nitrogen (D-321) has to reach these pipes too. That takes a second outlet with a check valve after each jet. It's not drawn.
- The bars and the foam inside a lamp, and the cold walls, aren't drawn either.
- **The drain tanks and nitrogen bottles of the cooling loops are missing in the 3D model** (OI-648). The sheets and the weights have them.
- **The new power isn't in the base's totals yet:** 0.4 to 0.65 kW for the pumps and eight small fans at the cold walls. That's 0.2% more. In the six busiest hours the lamps would dim by 2.1 to 2.4 kW, not by 1.5 to 1.8 (OI-647).
- Heat shares lean on one greenhouse trial. Weights of small parts are planning values [CL].

**Changed:** new sheet D-427; D-005, D-205, D-311, D-320, D-321, D-807; mass register v1.27 (M-71): about 251 to 313 t on the Moon, 262 to 332 t on Mars. **Closed:** HOLD 207, OI-645. **New:** OI-647 to OI-649, HOLD 208, DR-243, C-523, SRC-521 to SRC-524.

Sources: SRC-488, SRC-520 to SRC-524; E-181, E-188, E-195, E-196, E-485, E-533, E-547, E-562, E-563. Files: evidence/E564.
