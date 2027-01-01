# E-563 preregistration: how a person reaches the high things in a growth room

AI safety gate not yet passed; human review required (DR-25). Written 2027-01-01 by Claude [CL], before the second judge was run on anything. Opens from OI-643 and HOLD 204 (E-561).

## The question
Lamps, sensors, valves and plugs in a growth room hang up to 4.6 m high. No sheet has a ladder. Who reaches what, standing on what, and what has to come down instead?

## What was looked at before this was written
The first program (`reach563.py`, `pole563.py`, `run_E563.py`) was tried several times on the rooms of release RevGT while the places of the new plugs, the sizes of the steps and the list of things were being chosen. So its "all reached" is a design made to pass, not a test. The test is the second judge (`judge563.py`): other means (exact distance to the triangles), written but never run on the rooms before freezing.

## What is measured, and with what
- The 3D model of release RevGT, four rooms, every solid part, holds of E-562 included.
- Two bodies: a short woman (5th percentile) and a tall man (95th percentile), SRC-488. If both can do it, nearly everyone can.
- Ways: floor; a step of two treads (0.6 m); a step of four (1.2 m); a pole from the floor; for the top lamps alone a high step (2.45 m).

## The proposal under test [CL]
1. The lamp drivers (34 of 52 expected repairs, C-326) leave the top lamps. They go as plug-in units of 1.05 kW into the room's right-hand cabinet PNL-Gn, rows between 0.45 and 1.65 m. The cables of E-561 stay as they are and now carry the driver's output at up to 108 V.
2. The smoke detector that watches the drivers goes with them, over the cabinet.
3. These plugs come down: robot, far wall lamps, fans and heater, lifts (motor and plug at the foot of the mast). The plugs of the air valves move 10 cm.
4. Sensors and smoke detectors high up sit in twist bases and come down on a pole. The ceiling detector moves 0.64 m, away from above the cable tray.
5. Steps lock to the floor and have a post to hold on to. In low gravity a loose one tips.
6. The top lamps hang as rows of eight pieces of 0.6 m that slide on two runners to the end of the row. This is rare work: two people, lifts down, robot away, one high step for the whole base.

## Rules, fixed now
- **R1** Every thing on the list is reached by both bodies in all four rooms, in the eyes of the second judge: body, step, way on to it, arm and pole free, reach long enough. A refused place may be searched again and judged again, and both counts are reported.
- **R2** Nobody stands higher than 1.2 m, except for the top lamps.
- **R3** A step holds: 300 N sideways at the shoulder of a tall man on the top tread with a safety of 4 at the lock; 890 N at the post without reaching the lock's breaking load; four times 113 kg on a tread under half the yield stress; the legs do not buckle. All in Earth gravity, the worst case.
- **R4** The drivers fit: cabinet at most half full with the converters in it; enough places on its front; voltage drop at most 3%; current under 100% of the breaker.
- **R5** A row of top lamps moves with at most 250 N by hand on Earth, and a piece weighs at most 10 kg.
- **R6** One step of each kind and one pole have a place in each room, clear of walkways (way_check of E-525 and the lanes of DR-214 still pass in the built model), and the folded high step passes the hatch.
- **Comparison (control):** the floor alone, and the plugs where E-561 had put them. If the floor alone reaches as much, none of this is needed.
- **Planted faults:** two things no hand can reach and one no pole can, for the first program; a step inside a cabinet, a person in a rack, a pole through a tray and a thing 0.4 m too far, for the second. Every one must be refused, or the run does not count.

## What each result would mean
- All rules hold: HOLD 204 closes with the sheet and the 3D model; OI-643 closes for the growth rooms.
- R1 fails somewhere: that thing stays open by name.
- R4 fails: the drivers need another place.

## What this does not test
No person has tried it. Bodies are upright, arms are straight, hands are 15 cm of free space. Strength is a hand sum, not a test. Falls: only the height is compared (1.2 m is like 0.20 m on the Moon and 0.45 m on Mars), and people fall more often in low gravity. Heat of the drivers inside the cabinet is a sum. The cold-plate pipes of the lamps (D-311) are not in the model.
