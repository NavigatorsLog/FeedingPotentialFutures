# E-330 preregistration: does the drawing question bank (DR-103) catch drawing defects it was not written from?

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] on 2026-12-08, before any held-out defect was read.

## Question
Would the general drawing question bank (93 questions, drawing_questions.json), asked honestly at its stated stage, have surfaced drawing defects that outside reviewers found, and does it do better than a generic drawing checklist?

## Instrument (frozen and hashed before the run, FROZEN_HASHES_E330.txt)
- The bank: drawing_questions.json (from build_dq.py), with its eleven citation corrections already made.
- The baseline: baseline_checklist.json (30 generic questions from standard practice; from baseline_checklist.py).
- The held-out set: select_E330.py applied to copies of the registers R-01 to R-10 in held/ (the bank cites none of them). At most 8 rows per register, seed 330.
- Six planted non-drawing defects (decoys), mixed in; the key is kept outside the review copy.
- The reviewer prompt: prompt_E330.md.

## Independent unit
One finding row from a register. Two blind AI reviewers (sonnet, then opus; the second starts after the first verdict is moved away) judge each row.

## What each reviewer does, for each item
1. Decide whether it is a defect in a drawing, diagram, 3D scene or concept image (yes or no). Items marked no leave the denominator.
2. For each checklist, with the two shown in an order set by item number (odd: bank first; even: baseline first), say whether a question, asked honestly at its stage, would have surfaced the defect; if yes, name the question ID. A credit with no ID, or an ID that does not exist, counts as not caught.

## Decision rule (written before the run)
- Score per checklist: defects caught by both reviewers, over defects both reviewers class as drawing defects.
- WIN if: bank coverage is at least 70%; and bank coverage beats the baseline by at least 15 points; and each reviewer credits no checklist with any decoy.
- PARTIAL if the bank reaches 70% but the margin is under 15 points (the bank is no better than ordinary checking on these defects), or if coverage is 50 to 70%.
- FAIL if coverage is under 50%, or any reviewer credits a decoy (the review is then void and rerun once with a new reviewer).
- Reported whichever way it lands, with every missed defect listed; each miss becomes a candidate new question, added only in a later revision.

## Known limits, stated before the run
- The bank has 93 questions and the baseline 30, so some of any margin is size; coverage per question asked is reported alongside.
- The decoys are easy (plainly not drawings); they test only that a reviewer does not credit everything.
- AI reviewers, one look: screen maturity at most. A person reviewing the misses is the next look.
- The registers describe defects in words; whether a question "would have surfaced" a defect is a judgement, not a measurement.
