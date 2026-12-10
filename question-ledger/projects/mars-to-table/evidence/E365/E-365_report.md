# E-365: drawing revision Rev ES

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **Earlier-plan sheets now say so where they are read.** All eleven sheets still on the earlier crop plan carry one line under their heading naming the hold that keeps them there. Before this, only a package note on D-005 said so, and readers (judges included) kept missing it.
- **D-200's stale numbers are fixed:** commons load 5.00 kW, G4 lighting feeder about 390 A. Correcting those turned up two more in the same notes, which I fixed too: connected load 288.4 kW and G4 essential load about 58 kW.
- **D-610 has an oxygen balance table**, with every number from E-217 and E-340.
- **The site's D-300 bullet** is labelled as earlier plan.
- **Answers:** the 22 that cite a changed sheet were rechecked and agreed by both blind reviewers. The reviewers also sent back four older answers, three pointing at the wrong fix item and one naming a release from 1 December. All four were corrected and agreed on a second look.
- **Sheet check:** it found five real gaps, now open items: whether cooking works in low gravity (OI-503); how long the panels stay dangerously charged after switching off (OI-504); where the special breathing gas comes from (OI-505); three safety actions that are named but defined nowhere (OI-506); and the rating of the LED isolator switch (OI-507).
- **The arm question is decided by the rule fixed this morning (DR-115):** the method arm found 5 agreed gaps on fresh sheets, the plain review 1, which the method arm also found. The plain review is dropped. Future sheet checks cost about a third less.

## What was frozen
- prereg_E365.md, frozen as 8bc915bf before any change.
- Rev ES built from draw_er.py by counted replacements (patch_es.py), with the same build command as Rev ER.
- The label-only sheet for the deep check was drawn with seed 365: D-510.

## Results against the decision rules

| Rule | Result |
|---|---|
| 1. A Rev ER rebuild reproduces the published sheets | PASS: all 53, 0 differing |
| 2. Only the named sheets change | PASS: the 11 marked sheets, D-200, D-610, D-001 (index) and D-006 (history). D-003 and D-005 did not change once the hold numbers were written as plain text. |
| 3. Every new value equals its source | PASS, 9 of 9 (value_check.json) |
| 4. Drawing checks D1 to D20 | PASS after two layout fixes. (a) Registering each hold on its sheet made the script add a per-sheet hold table that collided with the legends on D-301, D-302 and D-311 and ran off the frame on D-321 and D-501; the hold number is now plain text, and D-005's register already lists it. (b) On D-410 and D-510 the line hit the plan titles; it moved to a clear strip found from the sheet records. Also fixed before checking: lower-casing had turned "G4" into "g4". |
| 5. Changed answers pass blind review | 22 re-recorded unchanged: P275 and P276 accepted, all 22 agreed by both reviewers, decoys caught. In second looks, both reviewers sent back 4 older answers: Q-0645 (fix OI-284 to OI-352), Q-1864 (OI-273 to OI-373), Q-1215 (OI-273 to OI-355) and Q-0008 (its basis named release 2026-12-01-RevDZ-E-220). Re-answered, and both reviewers agreed with all 4 in P277. Reopen queue empty; ledger check PASS. |
| 6. Deep sheet check, runbook v3 | Below |

## Deep sheet check: D-200, D-610, D-510 (Rev ES)

| Sheet | Method arm: needs / agreed by both judges | Plain arm: needs / agreed |
|---|---|---|
| D-200 | 4 / 2 | 8 / 0 |
| D-610 | 5 / 2 | 8 / 1 (the same gap as one of the method arm's) |
| D-510 | 3 / 1 | 8 / 0 |

- The judges agreed on 33 of 36 verdicts. Three splits stay in quarantine: the rack return-to-service sequence, the rules for live work on the 160 V dc panels, and who signs the BR-C1 cleanout permit.
- Nothing was flagged as invented. The second judge noted three small slips inside needs (a figure placed on the wrong galley sheet, an assumed manual mist release, a hold misquoted) and treated them as errors in a question, not claimed design facts.
- **DR-115 review point** (rule fixed before these sheets were checked): method arm 5, plain arm 1, so the plain arm is dropped (DSC_RUNBOOK_v4.md). The plain arm's one find duplicates one of the method arm's (EAN36 supply).
- **Cost limit (disclosed in the prereg):** the other 10 label-only sheets were not deep-checked. Their only change is one line repeating D-005's note. Christopher can ask for them.

## Corrections and limits
- The prereg says the plan was offered "at 09:2x", a placeholder I did not fill in before freezing. It was offered in my reply before 09:26.
- The D-300 water table, and every other earlier-plan sheet, still needs real re-sizing (HOLDs 152 to 154 and 156 to 159). Rev ES only makes their status visible.
