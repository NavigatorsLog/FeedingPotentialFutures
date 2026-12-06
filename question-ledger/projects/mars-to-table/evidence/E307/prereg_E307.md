# E-307 preregistration: the smallest set of physical tests that checks what the design leans on most (R-08 R08-02, R08-03; OI-288)

Date: 2026-12-06. Desk experiment by Claude [CL], under Christopher's "Proceed" of 2026-12-06. AI safety gate not yet passed; human review required (DR-25).

## Question
Of the 35 written procedures in test procedures v7 (TP-01 to TP-28, P1 to P7), which should run first, and what is the smallest set that touches every occupancy hold and every headline claim that any procedure names? Which of those can run at bench scale in an outside lab, and which need a room at base pressure?

## Instrument (frozen before any output exists)
- e307_features.py codes each procedure from its heading and text by fixed keyword rules: which occupancy holds it closes or is part of, which HOLD numbers, which headline claims (PC-, REQ-), whether it is blocked, and its scale (desk, bench, maker, or room). It also counts the ledger answers whose latest record cites the procedure, split by Yes, No and N/A.
- e307_rank.py scores each procedure: 4 per occupancy hold closed, 2 per hold it is part of, 3 if it tests a headline claim, log2(1 + ledger No citations), 0.5 per HOLD closed (at most 4), minus 1 if blocked. Scale is not in the score; it sets the stage. The weights are a judgment [CL] and are fixed here.
- Minimum viable test set: a greedy set cover (not guaranteed minimal) of every OH, PC and REQ code that any procedure names, using only unblocked procedures. Ties go to the higher score.

## Fair baseline, control and decoy
- Baseline: rank by ledger No citations alone. The overlap with the frozen top 8 is reported; no pass mark.
- Sensitivity control: each weight halved and doubled, one at a time (12 runs). Rule S: the frozen top 8 keeps at least 6 of its members in every run. If S fails, the ranking is reported as weight-dependent and only the cover set (which does not use weights except for ties) is carried forward.
- Decoy: a fake procedure "TP-99" (no hold, no claim, no citations) is added inside the ranking. Rule D: it must score lowest. If D fails, the score is broken and the ranking is void.

## Decision rules
- Rule C: the cover set uses only procedures that exist and covers every code that is coverable. Codes no unblocked procedure covers are listed as gaps, not hidden.
- Rule G (the claim I hope for, written down so it can fail): every occupancy hold in the cover set can be tested at bench or maker scale, without building any Earth twin room. If any occupancy hold needs a room, G fails, and the minimum viable demonstrator must include a room.
- Coding check K: Claude reads the coded scale of each cover-set procedure against its text after the run and reports every disagreement. A disagreement is not corrected silently: the frozen result stands, and the correction is shown beside it.

## Report either way
All rule results go into E-307, pass or fail. Maturity: this is a planning judgment, not a finding. It ranks tests; it does not show that any test would pass.
