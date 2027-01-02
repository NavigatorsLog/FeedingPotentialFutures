# E-563: how a person reaches the high things in a growth room

2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. A 3D model, two programs and hand sums; no person has tried it.

> **Correction, 2027-01-02 (E-569).** The reach test of this experiment skipped everything below the floor and did not say so. What it says holds for what stands above the floor. Below it, a short woman and a tall man reach 56 to 61 of 121 to 125 older joints, valves, pumps and filters of a room, in Rev HA (OI-655).

## In plain words
- **Lamps, sensors, valves and plugs hang up to 4.6 m high, and no sheet had a ladder.** A short woman reaches 1.81 m with her feet on the floor, a tall man 2.33 m.
- **Most of it came down instead.** Lamp drivers are about two thirds of all repairs we expect (34 of 52, C-326). They were planned at the ceiling lamps. Now they are plug-in units in the cabinet beside the hatch, between knee and eye height.
- **The plugs of the robot, the fans and the far wall lamps, and the motors of the tray lifts, came down too.** Sensors and smoke detectors up to 4.6 m are fetched with a pole, as in an office building.
- **For the rest each room has two steps, 0.6 and 1.2 m high.** On the Moon a loose step tips when someone pushes with 11 N, about the weight of a liter of water on Earth. So every step grips the rack beside it with two jaws.
- **Only the top lamps need more:** one high step for the whole base, 2.45 m. The lamps lie in eight pieces a row and slide to the end, so nobody has to lean over the plants. We expect about one such job in five stays in a room; after some years all lamps are worn and are changed together.
- **A real fault came to light.** The fire water valve of each room was not in its pipe. Its cable ended in the air, 2.96 m up. It sits beside the hatch now, with a handle at the way in, 1.7 m up.

See it in the walkthrough: **High places** (choose a growth room) shows eleven jobs, one after another.

## Who stands where
| Thing | Height now | Before | Short woman | Tall man |
|---|---|---|---|---|
| Lamp drivers, in the cabinet | 0.45 to 1.25 | 4.1 | floor | floor |
| Smoke detector over the drivers | 2.07 | 4.25 | step, 0.3 | floor |
| Mist valve, handle | 1.7 | 2.96 | floor | floor |
| Air valves | 1.78 to 2.1 | same | step, 0.6 | floor |
| Air valves, plugs | 1.9 to 2.28 | 2.54 | step, 0.9 | step, 0.6 |
| Robot, plug | 1.56 | 2.51 | step, 0.3 | floor |
| Fans and heater, plugs | 1.6 | 2.06 | floor | floor |
| Wall lamps, far side, upper plug | 1.57 | 2.17 | floor | floor |
| Lift motors | 0.2 | 3.14 | floor | floor |
| Other lamp plugs, hatch and far end | 2.17 | same | step, 0.6 | floor |
| Lamps of the second shelf | 2.17 | same | step, 0.6 | floor |
| Plugs at the light curtains | 2.18 | same | step, 0.6 | floor |
| Escape lamps | 2.3 to 2.78 | same | step, 1.2 | step, 0.6 |
| Gas detector of the outside heater | 2.73 | same | floor, pole | floor, pole |
| Air sensors | 3.93 | same | floor, pole | floor, pole |
| Smoke detector at the ceiling | 4.56 | 4.61 | floor, pole | floor, pole |
| Top lamps, a row pulled to its end | 4.0 | same | step, 2.45 | step, 2.45 |

Heights in m; the highest of the four rooms.

## Every rule
| | Found | Allowed |
|---|---|---|
| Cases judged on the finished model (two bodies, four rooms) | 594, none refused | none refused |
| Highest tread, top lamps apart | 1.2 m | 1.2 m |
| Shelf edge that a jaw grips, 300 N at a tall man's shoulder | 68 MPa | 160 MPa |
| The same, 890 N at the top of the post | 156 MPa | 240 MPa |
| Longest arm a jaw needs | 0.43 m | 0.45 m |
| Cabinet filled, converters included | 33% | 50% |
| Voltage lost in the worst lamp cable at 108 V | 2.7% | 3% |
| Pull to move a row of top lamps, Earth | 120 N | 250 N |

**Comparison.** With the plugs where they were, 21 or 22 of 32 cases in a room stay out of reach, even from a step of 1.2 m. With the new places the floor alone serves 66 to 68 of 124 to 126; the steps and the pole do the rest.

**Weight:** 70 kg a room and 29 kg for the high step, 0.30 to 0.47 t for the base (M-70). The base is now about 250 to 311 t on the Moon and 261 to 331 t on Mars.

## How it was checked
- **The first program chose the places,** and I tried it several times before I wrote the rules down. So its "all reached" is a design made to pass. The test is the second program. It measures exact distances, where the first uses points 2 to 3 cm apart, and it had not run on the rooms before.
- **It took ten amendments.** The second program refused 8 of 594 cases first, then 16, 2, 2 and 2 as the model grew, and none at the end.
- **Three corrections turned a refusal into a pass,** so here they are by name. The point on the air valves lay inside the valve (A2). The judge had left the shoes of the lowered lifts hanging in the air (A7). And it counted a smoke detector as an obstacle to the pole that fetches it (A7).
- **One mistake of mine went the other way.** To reach the fire water valve, my search had put a person behind the end wall, where the model has nothing to bump into. Both programs now ask whether a person stands inside the room. That is why the valve got its long handle.
- **Planted faults:** a step inside a cabinet, a person in a rack, a pole through a cable tray, a thing 0.4 m too far, and three spots nobody can reach. All were refused.

## Ideas that were dropped
- Steps that lock to the floor: 39 places in G1 alone (A3).
- The tray lift brings the top lamps down: taller masts, and a mist pipe is in the way.
- Lamp drivers at the ends of the racks: new cables. In the cabinet the cables of E-561 stay as they are.

## What this does not show
- No person has tried steps, jaws, pole or sliding lamps (OI-646, HOLD 206). In low gravity people fall more often, and only heights are compared here: 1.2 m is like 0.20 m on the Moon and 0.45 m on Mars.
- **Behind a lamp driver the arc-fault breaker no longer sees the cable.** The driver needs a watch of its own (OI-646).
- **The drivers give off up to 3.5 kW in one cabinet.** They need a cold wall. Its pipes belong to the cooling pipes of the lamps, and those are laid nowhere yet: not in the 3D model, not on D-303, in no weight (OI-645, HOLD 207). That is the next piece of work.
- The size and weight of the drivers come from a maker's part for Earth. All weights of small pieces are planning values [CL].
- Pipe joints, nozzles and cable trays under the ceiling are not on the list. They are looked at from the floor; a repair up there needs the high step.

**Changed:** new sheet D-426; D-200, D-205, D-311, D-414, D-424, D-620; mass register v1.26. **Closed:** HOLD 204. **Narrowed:** OI-643. **New:** OI-645, OI-646, HOLD 206, HOLD 207, DR-242, C-522, SRC-518 to SRC-520.

Sources: SRC-488, SRC-518, SRC-519, SRC-520; E-066 (C-326), E-181, E-503, E-561, E-562. Files: evidence/E563.
