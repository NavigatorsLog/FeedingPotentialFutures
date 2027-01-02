# E-569, amendment 1 (written after the first list, before any place is chosen and before any reach test)

2027-01-02. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

## What the list says (list569.py, list_before.json)
Of 238 machines, lines, valves, sensors and handles that the sheets put into a growth room, 114 are in the 3D model and **124 are missing (52%)**: 21 of 66 machines, 20 of 48 lines, 36 of 56 valves, 45 of 65 sensors, 2 of 3 handles. Of 44 things outside the shell (the gas heater), none is drawn by its tag. One class was wrong and is put right: the exchanger HX-HL-Gn sits in the burner box outside (D-340). More than 60 are missing, so rule 6 splits the work.

## What nobody had asked
1. **How does anyone get under the floor of a growth room?** The pumps, exchangers, tanks, filters, half of the pipe joints and, in G1 and G4, the fire water bottles are down there. Right under the floor plates hangs a closed layer of 91 water panels, 44 kg each on the Moon and 22 kg on Mars, joined by water lines. D-621 says "lift a floor plate and a water panel". The reach tests of E-563, E-564 and E-568 left out everything below the floor; their code skips it. So no sheet and no test shows that a person gets to a pump.
2. Between the two lines of floor posts there is a free lane, 0.8 m wide and about 1.95 m high, from z = -4.7 to -1.2 and from 3.3 to 6.8 (find569.py).

## Group 1, done in this experiment (safety and no power)
- Heater inside the room: RP-Gn, TK-HL-Gn, HW-Gn-01 to -03, HS-Gn-353, TSL-Gn-350, and the burner box CMB-Gn outside as the end of its pipes.
- Draining without power: TK-DB, CYL-N2, PCV-CW, FPV-CW-1 and -2, VO-DB, for both half loops; FPV-NS-Gn, FPV-CD-Gn, VB-CD-Gn.
- Cooling loops' own safety: TK-CW-Gn-A/B, PSV-Gn-306/316, TK-CT-Gn, CW-Gn-23/-24, LS, FS, TS (305, 307, 308, 315, 317, 318), and TCV-Gn-321 of the emergency loop.
- Air and fire: AT-Gn-109, -144, -154, -362, FS-Gn-135, TSH-Gn-134, -136, FL-WM-Gn, FS-WM-Gn, HV-PSV-Gn-02/-03, HS-Gn-361, KIT-CO2-Gn, and the valves of the CO2 line: V-CO2, XV-CO2, FCV-Gn-106, RO-CO2, CV-CO2.
- In the cooler's case or on other parts, so the sheet has to say so and the room for it is checked by a sum: coil HX-Gn-E, heater HTR-Gn, dampers BDD-Gn-A/B, trace heat HTT-Gn with its thermostat TSL-Gn-340.
What is left (water, plant food, robot, trends) goes on the open list with its number and its tags.

## New rule 7: a way under the floor
a. An opening of at least 0.60 x 0.60 m (SOLAS II-1/3-6: room for a person with breathing set, and to hoist a hurt one). b. A stair or ladder with treads 0.25 to 0.36 m apart (SRC-518). c. Below it a lane at least 0.60 m wide (same SOLAS text for a passage; E-504 used the same) where a man of 1.87 m stands upright. d. The cover lies flush, opens by hand from above and from below, and is shut whenever nobody passes; no open hole in the aisle. e. The water left in the panels still covers the need of every room (2,972 / 3,783 / 3,877 / 3,828 L, DR-200). f. The opening does not cut a floor beam or the grating.

## Rule 3 below the floor
A place below the floor counts as reached if, for both bodies, one of these works with the body and the arm free: (S) standing in the lane, feet on its deck, at a spot that joins a stair's foot by 0.40 m of free deck; (K) kneeling there; (P) lying on the floor of a robot lane beside a lifted plate (x 2.16 to 2.70 m, where no water panel hangs), the arm down through the opening. Things that were there before are tested too: pumps, exchanger valves, joints and valves of the plant food pipes, filter, fire water manifold. This is counted before and after; before, the answer is zero by rule.

Planted for this rule: a valve at x = 2.0, y = -1.9, z = 5.5 (behind the posts, against the shell) must fail.

## Added expectations
P6. At least a quarter of the old things under the floor are not reached even with the new way. P7. The nitrogen outlet of D-321 (1.7 m from any work or walk position) cannot stand where the sheet puts it, at the air inlet of the cooler, unless it is raised above 3.5 m.

## What counts as a win (unchanged, with rule 7)
Rule 1 holds for group 1, rule 7 holds, all of group 1 is reached; what of the old things is not reached is listed and either moved or put on the open list with its number.
