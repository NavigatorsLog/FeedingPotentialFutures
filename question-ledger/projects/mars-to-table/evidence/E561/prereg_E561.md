# E-561: where does every cable in a growth room run?

Written 2026-12-31, before any route was drawn or sum was run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
DR-12 and REQ-035 ask for drawings of every system, wiring included. The feeders are drawn up to the panel in each growth room (D-205, D-417). What leaves the panel is on one-lines only: 36 lamps, fans, pumps, heater, harvest cell and some seventy sensors and valves. No sheet and no 3D view shows a cable, a tray or a hole for them, and nobody has checked that they fit, or that one burnt tray cannot take both halves of what keeps a room alive.

## What I decide
1. **Lamp circuits:** L1 one cable for each lamp; L2 one for the two lamps of a rack side at one height; L3 one for a whole rack side (all heights).
2. **Ways for the trays:** O overhead and under the floor, by where the load stands; U everything under the floor; W everything along the walls.

The lightest that passes all rules is taken. Within 10% the one with fewer pieces.

## Rules
1. **Complete.** Every part of a growth room that the sheets give power or a signal (D-200, D-210, D-300, D-310, D-311, D-320, D-340, D-412, D-620) has a cable with a way from panel to part. The list is taken from the sheets by a program. Decoy: one tag taken out must be noticed.
2. **Size.** As in E-183: 114 V, breaker at least 125% of the load, copper by NEC 310.16 (75 °C) times 0.85 for thin air, at least as much as the breaker, drop at most 3% from panel to load. Nothing thinner than 14 AWG for power. Control: the six circuits of D-412 must come out as printed there.
3. **Fill.** A tray holds no more than NEC table 392.22(A) allows, with a quarter of it left free.
4. **Two halves apart.** Section A (fan, coolant pump, plant food pump) and section B never share a tray, and run at least 0.3 m apart except within 1 m of the panel and of a part that takes both. Of three sensors that vote, no two share a tray.
5. **Power and signals apart:** 0.15 m, or a metal wall between them in the tray [CL].
6. **One fault, little dark.** One cable that fails darkens at most an eighth of the lamps' power in a room [CL].
7. **Fits.** In the 3D model every tray and cable keeps 10 mm from everything else, with door, robot, lifts, tray rows, carts and hatch covers in every position. The ways of people stay free to 2.03 m. Nothing hangs over an open water surface. No tray runs under a joint of a water pipe unless it has a cover.
8. **Can be reached.** Every end at a part and every breaker can be reached by hand from a floor, or by the person on the service step named on D-414.
9. Weight and heat loss are reported; the power totals of D-200 change only if they round differently.

**Planted faults:** section B laid in tray A; a lamp cable two sizes too thin; a tray through the robot's way.

**What I expect.** P1: L2 wins. P2: overhead and under the floor (O) wins; W fails at the escape door. P3: trays and cables weigh 60 to 130 kg a room. P4: the largest drop is at the far fans or the heater, between 1.5 and 3%. P5: at least one place needs a part of the model moved.
