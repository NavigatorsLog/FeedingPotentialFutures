# E-544 and E-545: where every duct, pipe and cable runs between the corridor and the rooms
AI safety gate not yet passed; human review required (DR-25). Written 2026-12-31 before any layout was checked. Numbers and sources: inputs_E544.json.

**Question.** HOLD 75 says since November that the corridor's pipes and cables and the holes in the walls have no layout. E-543 found that the air branches and their valves are not in the 3D model (OI-635). Where does everything go, and does it fit?

**What I measure with.** A check (check_E544.py) that takes a list of routes and holes (places_E544.json) and measures against every triangle of the 3D model, in world coordinates, with the doors in seven positions. It is fixed and hashed before the first full layout is judged. A router (route_E544.py) proposes pipe routes on a grid; it only proposes. The check decides.

**Rules. A layout passes when all hold.**
1. **There and back.** Every growth room and the commons has air in from the habitat and a way back; the commons exhaust has its own way. Every pipe and cable starts at its header or board and ends at the machine it serves (within 30 mm).
2. **Nothing touches.** At least 10 mm between any two things that are not joined, foam and flanges counted in; 10 mm to the liner.
3. **People.** Nothing over the walkway lower than 2.03 m; the walkway at least 0.711 m wide between what stands on both sides; the way through each door free over its full 1.02 m and 2.03 m.
4. **Doors.** At least 20 mm to every leaf in any position. A space of 0.20 m radius and 0.30 m depth stays free on both sides of each air valve.
5. **Hands.** Every valve's lever between 0.30 and 1.81 m above the floor, at most 0.60 m from where a person can stand. A valve overhead may have a rod that hangs down to that height.
6. **Speed.** Air at most 5.0 m/s in ducts and 7.0 in a valve; water at most 2.0 m/s in headers and 1.5 in branches.
7. **Smoke and leaks.** Every duct through a pressure wall has a tight valve at that wall and a second closing device (DR-227).
8. **Power.** A and B feeders cross at least 0.50 m apart, on two sides of the door. Trays no fuller than the code table. No liquid pipe above an open tray, seen from the top, unless a drip sheet is between.
9. **The plate.** At least 25 mm of metal between any two holes, and to the door opening.

**Control.** The model as it stands (one duct overhead) must fail rule 1. **Decoys.** Three planted faults must be found: a duct in the swing of a door, a pipe 5 mm from a cabinet, a hole 10 mm from another. **Ruler test.** Two test cylinders 12 mm apart must read 12 mm, plus or minus 3.

**If a rule fails,** the layout changes, not the rule. Every judged layout is kept and counted. A rule is changed only by a dated amendment that says why.

**Also reported, not judged:** the pressure the habitat's fans must give for the longest way there and back; the sum of all flows when a night boost runs; metres and kilograms of pipe, duct and tray beside what mass register v1.18 holds.

**Predictions.** P1: two ducts overhead and all branches fit with at least 2.20 m under them. P2: the air needs 40 to 120 Pa there and back. P3: two trays of 450 mm carry every cable at every place. P4: the new lines add 0.1 to 0.4 t to the register. P5: the first layout that I judge fails somewhere.

**What this will not show.** Bends in thin sheet, brackets, noise, how a crew joins the pieces, how the plate carries the holes (OI-581), and anything built.
