# E-558 and E-559: what holds the corridor's pipes, and signs you can see

2026-12-31. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Sums and a 3D model; nothing built or measured.

## In plain words
- **Until now the corridor's pipes, ducts and cables hung on nothing.** They were drawn, but no sheet said what holds them. Now 520 clamps, hoops and clips do, and each stands on the hull, the deck, a wall plate or a small rack.
- **The cold is the hard part.** Without power the corridor can fall to -61 °C on Mars. Hull and pipes shrink by different amounts. A big water pipe fixed in every wall would pull at the wall plates with 35 kN, the weight of two cars on Earth.
- **So each pipe is fixed at one point only.** Everywhere else it can slide in its clamps. Where it goes through an inner wall, a metal bellows lets it move up to 21 mm and keeps the air in.
- **I looked for anything else that floats** and found 19 lamps, a duct opening, signs in every room and some boxes. All of them hang on something now.
- **Three signs at the low way out of the commons** could be read from too few places. They have better places now.

## Two ways to lead a pipe through the inner walls
| | Fixed in every wall | One fixed point, bellows at the walls | Allowed |
|---|---|---|---|
| Pull on a wall plate, cold water pipe | 35.2 kN | 0.2 kN | 2 kN [CL] |
| Pull, emergency glycol pipe | 10.5 kN | 0.1 kN | 2 kN |
| Pull, fire pipe | 15.4 kN | 0.1 kN | 2 kN |
| Worst heat stress anywhere | 171 MPa | 163 MPa | 172 MPa |
| Taken | no | **yes** | |

## What else is settled
- **Racks.** Beside each door up to eight pipes and cables rise side by side, too close for a foot each. They are clipped to a bar on two posts.
- **Low points.** The program found 38 places where water would stay when a line is drained. Twenty-one are under deck plates and get a plug. Twelve are in the fire pipes under the ceiling. Each of those gets a small drain cock, its handle 2.07 m above the floor.
- **Noise.** With all coolers of a piece at medium speed the loudest place has 49 dB(A), at night 35. The limit is 57.
- **Leaks.** All holes together lose about 13 g of air a day; 23 are allowed. These are planning values [CL].
- **Duct bends** are made of five pieces. Three pieces would take 1.8 times the pressure.
- **Cables.** Six lengths on D-205 follow the model now. The worst voltage drop is at most 1.88%.
- **Weight:** 136 kg for everything that holds, 0.15 to 0.24 t with dampers, cocks and the longer duct (register M-66).

## I was wrong about the fire pipes
My last release said that three fire pipes run through an air duct in each growth room, and that I would move them. **They lie inside the ducts on purpose.** I put them there myself in E-541: the harvest robot passes 40 mm below the ducts, and every other place failed the test. My check of the page had forgotten that. They stay. New on D-621: a sealed collar where each pipe enters and round each nozzle.

## A duct that ended too early
The last opening through which the corridor's air goes back, at x = 25.2 m, hung in free air. Its duct stopped four meters before it. It had been drawn and counted that way since the last release. The duct now reaches it.

## How it was checked
Rules, inputs and programs were fixed and hashed before use. Seven amendments are on file.
- The frame program gives the textbook answer for a straight pipe, an L-shaped one in three positions, weight and sag.
- **My judge had four faults at first.** The worst: 13 lines were never checked for touching anything, because their path in the model has the same point twice. I found that by asking why a line passed so easily. All four are repaired, and everything was judged again.
- The first layout failed at 76 places. The last one passes: 1,634 pieces, all judged, at least 5 mm from everything else, with every door in every position.
- Planted faults: a pipe held hard beside a tee was caught, and so was a missing support. My first missing support was none, the pipe could spare it. A planted dip was found.
- The finished page was judged once more, and a second program checked that nothing floats.
- My guesses: three right, three wrong. I had expected 30 to 80 kg, noise closer to the limit, and that one sign would need more than a new place.

## E-559: the signs
All three stand at the way out from the commons into the next room. The dining table and the mushroom room hid them.

| Sign | Could be read from | Now |
|---|---|---|
| "Keep clear", on the floor | 46% of the places | 100% |
| "Keep clear", on the wall, now hung | 72% | 85% |
| "Mind your head", now hung | 67% | 81% |

80% is the rule; the two "keep clear" count together. I tried 148 places. On the wall no place was good enough, so two of the signs now hang 1 m in front of the hatch.

## What this does not show
- Makers of the bellows and seals, and the strength of the wall plates (HOLD 75, OI-581).
- Shaking at launch or from pumps. The racks were not sized for a person who steps on them.
- Supports in the rooms. Only the corridor's are worked out.

**Changed:** new sheet D-423; D-205, D-404, D-417, D-621. **Narrowed:** OI-636, HOLD 75, OI-425, OI-151. **Corrected:** OI-641, E-553.

Sources: SRC-515, SRC-516, SRC-517; E-541, E-544, E-545, E-547, E-553. Files: evidence/E558, evidence/E559.
