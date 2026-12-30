# E-521: one growth room in one model, and one cooling loop lost (OI-606, parts three and four)
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). Choices are Claude's [CL]. Frozen 2026-12-29 15:30 PT.
Before the freeze only one thing was run: G4's steady day (23.0 degC, 70.1%, coil 107.6 kW, valve 0.62 open).

## Why
R-12 asked for air, coolant and CO2 of one room in one model, and for one coolant loop to be taken away. The sheets work each out alone: D-311 air, D-320 and D-321 coolant, D-310 CO2, D-612 trips. Nobody has checked that they agree with each other when something breaks.

## What I measure with
`room_E521.py` (hash below). One room: air temperature, vapour, leaves with pores that open with light, tray water, racks, two coolant half loops with their coil halves and plate exchangers, CO2. Every size and flow comes from the room tables (E-485). Two things are fitted: how open the leaf pores are by day and by night, so that a steady room gives off the water on the sheets. All four rooms.

## Controls
- C1 Steady day and night give the sheets' room state: within 0.3 K, 3 points of humidity, 3% of the coil duty and the water.
- C2 Vapour in and out balance to 1 g.
- C3 With no cooling at all, the air warms at the rate a hand sum gives, within 10%.
- Decoy: both loops lost with the lights on and no trip must pass 27 degC.

## Questions and rules, written before any run with a fault
- **J1 The trip works** (lights off and load shed 10 s after a half loop is lost, SF-03). Pass: no room above 26.5 degC, above 90% humidity or below 18 degC.
- **J2 The sheet's sum holds** (D-320: what is left is well inside what the other loop carries). Pass: yes in J1 with the valve not fully open at the end.
- **J3 Half the lights come back** after 15 minutes: the half whose cold plates are on the live loop. Pass, with load shed: at most 24.5 degC and 80% humidity after that. The same without load shed is reported.
- **J4 The trip fails** and only the separate switch TSH-Gn-134 (27.5 degC) cuts the feeder. Reported: minutes from the loss to the alarm (24.5), to 26.5 and to 27.5, and the highest temperature. Pass: at most 30 degC.
- **J5 The CO2 valve sticks open at its cap** when the lights go off. D-311's rule says at least 1 h to the crew limit; its table gives 2.2 h for G4. Pass: at least 1 h in every room.
- Also reported: the most light one loop could cool if the cold plates were no limit; lights off without load shed.

## How sure
Every rule is judged on the middle case and on nine others: leaf area index 2 and 6, light caught by leaves 70 and 100%, tray water 5 kg/m2, pores that react at once, in 20 minutes or in a straight line, and the measured-running load instead of the design load. A rule passes only if it passes in all ten.

## My guess
C1 to C3 pass. J1 and J2 pass. J3 passes with load shed. J4 passes on temperature but leaves only one to three minutes. J5 passes.

## Limits known now
One air state for a whole room: no hot corners. No walls, no condensation on them. Coil surface temperatures by simple rules from D-321. Leaf model fitted, not measured. Trays keep their pumps. Nothing built.
