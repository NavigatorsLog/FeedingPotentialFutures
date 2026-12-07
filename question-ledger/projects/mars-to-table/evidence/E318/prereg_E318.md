# E-318 preregistration: explicit connection records for the water module (D-300)

Date 2026-12-07. Follows the E-317 stopping rule: connections are written down, not inferred. Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Records (the instrument, frozen before any check)
connections_D300.json: process links (water W, nutrient NS, condensate CD, solids SOL, waste water WW) and instrument taps (PC) on D-300, Rev EG, typical growth module Gn. Each record: from, to, line id, line class, and the generator line it was read from (E071/draw_eg.py). Written by Claude [CL] from the drawing code, not from extracted geometry. Control signals (SIG) and heat trace are out of scope and listed as such. Off-sheet ends name the sheet (for example "D-100 (ECLSS-HAB)").

## Checks
- R1 coverage: every D-300 equipment tag (E-317's tag rule) appears in a record, or in a short out-of-scope list with a reason. Pass: 100%.
- R2 blind review: two AI reviewers (sonnet, then opus; separate runs, the first verdicts moved away before the second starts; no key in their copy) each mark every record correct or wrong against the D-300 sheet image. Four planted wrong records (decoys) are shuffled in; the key is kept outside the review copy. Pass: both reviewers flag all four decoys, and every real record is confirmed by both after at most one correction round (a record either reviewer rejects is checked against the code and either fixed and re-reviewed, or kept with the reason recorded).
- R3 cross-check, reported only: records whose two ends are not joined in E-317's v3 register.
- PASS only if R1 and R2 pass. Reported either way.

## What a PASS allows
Building walkthrough module 1 (one growth module's water, nutrient and condensate loops) from these records, with each pipe linked to its D-300 line id.
