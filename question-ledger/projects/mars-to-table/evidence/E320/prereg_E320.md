# E-320 preregistration: explicit connection records for the air side (D-310) and heat rejection (D-320)

Date 2026-12-07. Same method as E-318 (PASS), for walkthrough module 2 (DR-101). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Records (the instrument, frozen before any check)
connections_D310_D320.json: process links (air A, coolant CW, condensate CD, carbon dioxide CO2) and instrument taps (PC, and room sensors that read room air) on D-310 and D-320, Rev EG, typical growth module Gn. Half loop B on D-320 is recorded in full, not as "alike". Each record: from, to, line id, line class, and the generator line it was read from (E071/draw_eg.py). Written by Claude [CL] from the drawing code, not from extracted geometry. Control signals (SIG) and heat trace are out of scope and listed as such. Off-sheet ends name the sheet (for example "D-100 (ECLSS-HAB)").

## Checks
- R1 coverage: every equipment tag on D-310 and D-320 (E-317's tag rule) appears in a record, or in a short out-of-scope list with a reason. Pass: 100%.
- R2 blind review: two AI reviewers (sonnet, then opus; separate runs, the first verdicts moved away before the second starts; no key in their copy) each mark every record correct or wrong against the D-310 and D-320 sheet images. Six planted wrong records (decoys) are shuffled in; the key is kept outside the review copy. Pass: both reviewers flag all six decoys, and every real record is confirmed by both after at most one correction round (a record either reviewer rejects is checked against the code and either fixed and re-reviewed, or kept with the reason recorded).
- R3 cross-check, reported only: records whose two ends are not joined in E-317's v3 registers.
- PASS only if R1 and R2 pass. Reported either way.

## What a PASS allows
Building walkthrough module 2 (the same module's air loop, coil coolant, half loops A and B, and CO2 supply) from these records.
