# E-401 preregistration: thermal-mass water and better insulation (DR-134, OI-530)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-13. Decision DR-134 (Christopher, 07:50): add about 37 to 41 L/m2 of water as thermal mass, with better insulation within reason, and account for the water elsewhere.

## Question
How much water goes into each growth room, where can it sit, what does it restore, which insulation upgrades are "within reason", and what does the water change elsewhere (mass, volume, reserve water)?

## What we measure with (fixed before running)
- **Water target:** each room reaches 50 L per lit m2 counting trays and tank, sized on E-400's low case so every room gets there [CL].
- **Freeze model:** E-376's copy of e068_freeze.py; the same formula is used for other insulation values and checked against the model (C1, C2).
- **Moon insulation:** multilayer blanket at the lab flux times 3 (the present basis) and times 2 (better workmanship target [CL]).
- **Mars insulation:** aerogel 50 mm now; 75 and 100 mm options; density 125 to 130 kg/m3; 100 mm limit [CL].
- **Mass:** water, tanks at 0.05 to 0.23 kg/L, aerogel; Mars heater mass 3.0 to 3.4 t (C-343), assumed to scale with shell loss [CL].
- **Coupling:** natural convection 2 to 5 W/m2 K [CL]; water at most 3 K warmer than room air [CL]; placements P1 under the floor plate (95 m2) and P2 a wall jacket (459 m2).
- **Files:** inputs_E401.json and run_E401.py, hashed in FROZEN_E401.txt with this file.

## Decision rules
- **R1:** PASS if, with the water added, every room holds 5 degC for at least 100 h on the Moon at the present insulation basis (lab flux × 3).
- **R2:** a Moon insulation target is accepted as a planning value only at 2× lab flux or worse (no installed-blanket evidence supports better); it needs a test before it can be relied on. Report the hold and the minimum water at 2×.
- **R3:** a thicker Mars aerogel is accepted only if it is at most 100 mm and its added mass, less the heater mass it saves, is smaller than the water that would buy the same extra hold (fair comparison).
- **R4:** a placement couples well enough at a site only if the water runs at most 3 K above room air at the low convection coefficient. Report every placement and site.
- **R5:** PASS if a room's added water takes at most 10% of the volume under its floor.
- **R6 (report):** mass added per base, usable reserve above the Moon minimum and how many days of reserve it gives at D-301's rate.

## Controls and decoy
- **C1:** the formula reproduces the frozen model at 50 L/m2 (Mars 50 mm and Moon 3× MLI, smallest room).
- **C2:** the formula reproduces E-400's low case on Mars.
- **C3:** water balance: low inventory plus added water equals 50 L/m2 in every room.
- **Decoy:** a Moon blanket at the lab flux (factor 1) would make the hold look easy; R2 must reject it.

If a control fails, the results are reported but not used. The outcome is reported whichever way it lands. The Earth twin is not included: it has no vacuum sink and its design cold is -0.3 degC (SRC-176) [CL].

## Amendment 1 (before any result)
The first run crashed on its first line of arithmetic because the room tables carry a source note ('src') as a key. The fix drops that key; nothing else changed. The crashed version's hashes are kept in FROZEN_E401_v0_crashed.txt.

## Amendment 2 (after controls C1 and C2 failed)
The second run's controls C1 and C2 failed: the inputs carried lit areas rounded to 0.1 m2, while the frozen model reads E-049's exact areas, so the holds differed by about 0.05% (Mars 6.75 h against 6.74 h). As preregistered, those results are not used (kept as results_E401_v1_controls_failed.json, hashes in FROZEN_E401_v1.txt). The fix reads the exact areas from E-049, as the model does; nothing else changed.
