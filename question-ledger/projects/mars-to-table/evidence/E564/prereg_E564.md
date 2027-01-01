# E-564: cooling water for the lamps (OI-645, HOLD 207)
2027-01-01. AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice. Written and hashed before the programs ran; geometry looked at before (where pipes could stand), heat and water only on the back of an envelope.

## Question
D-311 lets cold plates take 30% of the lamp power (DR-73, Christopher's choice). The fans and ducts are drawn for that. No pipe to any lamp is laid, and the record reads the sheet in two ways: plates on all lamps, each half loop half of them (D-311, D-320), or plates on half the lamps (E-533, OI-645). How many lamps need a plate, does the water get there as drawn, and where do the pipes run?

## What I measure with
`heat564.py` (shares, air sums of E-188 as rebuilt in E-485, jet, pressure, temperatures) and the 3D model of Rev GU. Inputs in `inputs_E564.json`, sources in `sources_E564.json`.

## Rules
**Heat**
1. **Enough at the low end.** The plates, with or without a cold wall for the lamp drivers, take at least 30% of the lamp power in every room, at the low end of every range. Ways in this order: half the lamps, the lower two shelves, all lamps, each first without and then with the cold wall. The first that passes is taken. If none passes, the air sums say what the fans and ducts must become.
2. **My own lamp agrees.** A lamp worked out from its parts gives the water at least 80% of its heat. If not, rule 1 is judged again with what it gives.

**Water**
3. **Dry.** Water to the plates is at least 18.2 degC (dew point 17.2, one degree more) at full, half and a fifth of the light, with 14 and with 10 degC back from the coil. Three ways: the three-way valve as drawn, a jet with a self-acting valve before it, a small pump. The valve alone is expected to fail. The jet is taken if it passes rule 4, else the pump.
4. **The jet can do it.** Lift at least 1.25 times the loss of the way through lamps, risers and mains at the greatest heat; nozzle at least 2.5 mm.
5. **Speed** at most 1.5 m/s (D-321).
6. **The drain tanks still fit.** All water of a half loop, old and new pipes as they lie in the 3D model, is at most what the tanks and bottles were sized for (106 or 164 L). If not, they grow, and weight and place are named.

**Laying, in the 3D model of all four rooms**
7. **Free.** Every new pipe, valve and clamp keeps 10 mm from everything that it does not serve or hang on, and 5 mm from its own kind; nothing stands where people, robot, lifts or tray rows pass (the same space as in E-561 and E-562). A second program measures exact distances.
8. **Held.** No free span longer than E-529 allows for its size, every clamp touches something solid, one tight grip for all pipes that are joined stiffly (DR-241).
9. **Reached.** Every joint and valve that is opened in service can be reached by the short woman and the tall man of E-563, from the floor, a step of at most 1.2 m, or the high step for the top shelf.
10. **The lamps still come off** as in E-563, and no water joint is opened to change a lamp.
11. **Nothing else breaks.** Ends, floating pieces, ways out, walking test and page limits as for Rev GU.

**Comparison.** Rule 1 and the air sums for the room without any plates and with the plates as E-533 counted them. **Controls.** The greenhouse trial must come out at 0.63 (SRC-521); the air sums at 30% must give D-311's table; the jet must agree with a second sum from momentum. **Planted.** The valve alone; water straight from the loop; a pipe through a tray; a clamp that touches nothing; a joint behind a rack.

## What I expect
P1 half the lamps fail. P2 the lower two shelves fail at the low end, with the wall as well. P3 all lamps with the wall pass, without it they miss by a little. P4 the jet passes with nozzles of 3 to 6 mm. P5 the water of G3 and G4 fits the tanks, that of G1 and G2 does not. P6 the new weight is 0.3 to 0.9 t for the base.

## Reported either way
A miss is reported as a miss. What stays unknown: nobody has built or tried any of it.
