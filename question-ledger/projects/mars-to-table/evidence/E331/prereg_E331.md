# E-331 preregistration: Earth chamber length for the longer growth room (HOLD 160)

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] on 2026-12-08 before any number was computed. Decision: Christopher Blake Head, 2026-12-08, on HOLD 160: "proceed with your recommendation but make sure it's done correctly".

## Question
DR-88 lengthened each growth room cylinder from 13.54 m to 13.67 m. The Earth chamber VC-E-01 was sized by E-138 to hold one whole room at 13.54 m and drawn 13.6 m long. What length holds the 13.67 m room under E-138's own rule, does it still meet E-138's ground limit, and is every place that shows the chamber updated with nothing left at 13.6 m?

## Instrument (frozen and hashed before running, FROZEN_HASHES_E331.txt)
- E-138's script e138_run.py and inputs_frozen.json, unchanged (their E-138 hashes verified first). e331_run.py imports E-138's inputs and changes only two values: the room cylinder (13.67 m, DR-88) and the candidate length from E-138's own rule.
- E-138's rule, unchanged: chamber cylinder = room cylinder rounded up to 0.1 m (E-138's stated assumption [CL]); adopt if the load on the two 6 m2 saddles is at most 72 kPa (presumptive bearing, E-098).
- Consistency check e331_consistency.py, frozen before Rev EH is built.

## Control and decoy
- C1: e331_run.py at E-138's inputs (13.54 m room, 13.6 m) must reproduce E-138's published R1 exactly: 73.11 t, 59.8 kPa, 481 kN, 745 m3.
- D1: a planted copy of the D-407 sheet record still saying "13.6 m cylinder" must be flagged by the consistency check.

## Decision rules
- R1: length = 13.67 m rounded up to 0.1 m = 13.7 m; ADOPT if bearing <= 72 kPa, else HOLD 160 stays open and options go to Christopher.
- R2: in the Rev EH sheet records (manifests), the site pages and the Earth walkthrough data, no current text gives the chamber as 13.6 m; revision history and struck text excepted. The decoy D1 must fail.
- R3: Rev EH passes the drawing checker; HOLD 160 is listed as resolved, not open.
- R4: the Earth walkthrough checks (E-326 acceptance and E-329 provenance) pass with the chamber at the new length.
- Verdict: PASS if C1, R1 (adopt), R2, R3 and R4 all pass; otherwise reported as it lands.

## Known limits, stated before running
- E-138's rule rounds up to 0.1 m: the room has 0.03 m of the cylinder to spare, against 0.06 m before. Fit inside the heads and the final length are for the code design (OI-203).
- Only E-138's R1 depends on the length. Cooling (D-409) uses the Earth room's heat at E-138's basis; whether the bigger crop plan (DR-87) raises it is outside HOLD 160 and is checked, not assumed, under the hold register sweep in this experiment's report.
- Desk calculation; maturity 1.
