# E-510 to E-513: thicker Mars insulation, three heavy choices, and a walkthrough without floating parts
2026-12-29. AI safety gate not yet passed; human review required (DR-25). Desk work and computer models only. [CL] marks Claude's choices.

## In plain words
- **Mars rooms now wear 75 mm of aerogel instead of 50, with half the freeze water (DR-206, Christopher).** With all power gone, the coldest room stays above 5 degC for 14.7 hours under its soil and 9.1 hours before the soil goes on. It was 12.9 and 6.2.
- **It saves less weight than he was shown.** 2.0 to 2.6 t, not 2.5 to 4.1 t. Two reasons: thin panels keep all their plastic, and the gas heater now allows for heat that leaks past the insulation.
- **The thicker blanket copes with leaks; the old one did not.** A growth room may now leak 8 W per degree around doors, seams and pipes and still pass. With 50 mm it could afford 0.5. The estimate is 3 to 11, so the limit is on the sheets and must be measured at start-up.
- **Three heavy choices are made [CL].** Inside liner: pressed aluminium, 0.4 to 0.5 mm, above the floor only. Soil bags: a quarter of a cubic metre each, 375 kg, woven aramid. Ducts: 0.64 mm aluminium. Together 6.2 to 8.3 t, where the guess was 7.2 to 19.3 t.
- **The base now weighs about 238 to 296 t on the Moon and 248 to 314 t on Mars.**
- **The 3D walkthrough was sloppy, and now has a test.** Christopher saw floating parts, a robot passing through things, and flicker. Measured on the released version, one growth room had 135 loose lumps, 32 pairs of faces fighting for the same place, and 77 clashes on the robot's round. The new version has none of any, in every room, the corridor and outside.

## E-510: 75 mm with half the water
| Mars growth room, coldest of four, half of every floor opening blocked | 50 mm, all the water | 75 mm, half the water |
|---|---|---|
| Hours above 5 degC, soil on | 12.9 | **14.7** (others to 17.1) |
| Hours, before the soil | 6.2 | **9.1** (others to 11.1) |
| Hours, floor openings closed | 9.4 and 5.3 | 12.0 and 7.8 |
| Hours, worn finish | 12.1 and 6.0 | 14.2 and 8.8 |
| Middle case, soil that insulates well | 31 to 33 | 27 to 31 |
| Freeze water a room | 2,600 to 3,900 L | 1,486 to 1,939 L |
| Water that may be drawn as a reserve, base | 4.06 t | 5.43 t |

The need is 11.51 h with soil and 6.12 h before it (E-417, E-496). **One rule failed:** in the middle case the new design holds a little less than today's, because it has less water. It is still more than twice the need. My rule for picking the panel layout was badly worded; amendment A1 says what I did about it. Panels: 91 a room, 50 mm deep.

## E-511: heat that goes around the insulation
| Way out | W per degree, one room |
|---|---|
| Door neck, 2.54 m across | 1.3 to 3.3 |
| Escape tunnel | 0.4 to 1.0 |
| Seams between blankets | 0.6 to 2.5 |
| Blanket squeezed under soil | 0.6 to 3.1 |
| Valves outside | 0.1 to 1.5 |
| Heater pipes | up to 0.1 |
| **Sum** | **3.0 to 11.4** |

Limit: 8.0. The top of the estimate is over it, so this is a budget to be met and measured, not a pass (HOLD 188, OI-604). The start-up test is on D-802: a warm room may lose no more than 69 W per degree in all. The heater is sized for the full leak: 7.6 kW a room, 1.29 t of gas, 1.9 to 2.2 t with composite tanks.

## E-512: liner, bags, ducts (OI-602)
| Part | Choice [CL] | Mass, base | Was |
|---|---|---|---|
| Inside liner | Pressed aluminium with DR-45's triangles: 0.5 mm where people pass, 0.4 mm behind racks, 1,658 m2 above the floor | 2.25 to 2.56 t | 2.63 to 6.58 |
| Soil bags | 1.0 x 0.5 x 0.5 m, 375 kg, woven aramid, 5,804 bags | 2.18 to 3.05 t | 3.13 to 9.39 |
| Ducts and pipes | Aluminium 0.64 mm | 1.72 to 2.68 t | 1.44 to 3.32 |

My first rules picked a bag twice as big. It does not fit in the 0.85 m gap between Mars rooms, a rule I had left out (amendment A1). Still open: whether a wall of bags stands, sunlight on aramid, and pipe lengths.

## E-513: is the walkthrough sound?
The test takes the triangles the page really draws and asks four things.

| | Released version | New version |
|---|---|---|
| Loose lumps: growth rooms G1 to G4 | 135, 133, 128, 127 | 0, 0, 0, 0 |
| Loose lumps: commons, corridor, outside | 41, 17, 5 | 0, 0, 0 |
| Faces in the same place: growth rooms | 32, 33, 32, 32 | 0, 0, 0, 0 |
| Faces in the same place: commons, corridor, outside | 24, 1, 4 | 0, 0, 0 |
| Robot clashes in one round | 77, 61, 56, 63 | 0, 0, 0, 0 |
| Flickering patches, share of the picture: over the rooms, along the racks | 0.26%, 0.69% | under 0.001% |

**The flicker** came from the lights, as he said. The white tops of the lamp housings lay in exactly the same plane as the dark rack tops, so the screen drew one or the other from one picture to the next. **My rule for the flicker failed as I wrote it:** single points along thin edges still jump, 3 to 7 times fewer, not ten.

**The drawing work found faults in the design, not only in the picture:**
- The lifting arm on D-410 and D-414 cannot be one stiff piece: it would hit the return duct. It needs four telescoping parts.
- The harvest cell does not fit the tray. The tray lift is 0.30 m deep for a 0.60 m tray, and the rack posts leave 0.503 m for a tray 0.55 m wide. Opened as OI-605.
- The air outlets stood in the robot's way and moved.

**The gauge that flipped like a puck.** At 11:44 Christopher sent a recording of the hatch: "Looks like the circle inside the gage flips like a puck when the needle moves." It was the air valve, a disc in a pipe, drawn as an open ring with a yellow bar. It looked like a gauge with a needle. The valve now has a pipe, a wire guard, a label and a quarter-turn handle; the real gauge is bigger and its needle moves (amendment A2). The sheet needs the guard too, because the disc turned where a hand could reach it (OI-609).

## What is not shown
No test of any of this on hardware. One heat model. The leak estimate rests on usual figures for small vessels. A clean walkthrough shows that parts don't overlap, not that they work.
