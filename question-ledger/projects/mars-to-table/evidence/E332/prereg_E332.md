# E-332 preregistration: the drawing question bank in use (second look, OI-427)

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] on 2026-12-08 before any question was applied.

## Question
E-330 showed, on paper, that the drawing question bank (DR-103) would have caught most defects earlier reviews found. Does applying it to real drawings now turn up real defects and unrecorded missing values that no record already holds?

## Instrument (frozen)
- The bank exactly as E-330 tested it: drawing_questions.json, sha256 e35dc5a52ff7eeca... (unchanged; the two candidate questions from E-330 are not added).
- The artifacts, as published in release 2026-12-08-RevEH-E-331: sheet D-400 (Mars structures, Rev EH, its sheet record manifest_D-400.json and PDF), the Mars structures 3D scene (walkthrough/data/structures_mars.json), and concept image EA-03 (Earth twin chamber build) with its page caption.
- Which questions apply: CORE to all three; PLAN to D-400; SCENE to the Mars scene; IMAGE to EA-03.

## Independent unit
One finding: a defect, or a value the artifact needs that no record gives, raised by a question. Each finding names the artifact, the question ID, what is wrong or missing, where it is seen, and whether any record (open item, HOLD, review register, ledger answer) already holds it.

## Procedure
1. Claude answers every applicable question for each artifact, writing Yes, No (with the finding) or Not applicable, and a one-line reason (answers_E332.json, hashed before review).
2. Each finding is checked against the record for whether it is already known (open items, HOLD register on D-003 and D-005, review registers R-01 to R-12, OI-417), and marked new or known.
3. Two blind AI reviewers, in turn, check each finding against the artifact itself: is it real (true of the artifact as published), and is the new or known mark right? They do not see the bank's answers for questions with no finding.
4. Control: the same procedure on sheet D-300, the most-reviewed sheet (E-314, E-318, OI-417 items 2 to 6). Its known defects (OI-417 items 2, 3, 5, 6) should be found again; this shows whether applying the bank finds what we know is there.
5. Decoy, applied blind by someone else: a separate AI agent, not told which copy is planted, applies the bank's CORE and PLAN questions to two copies of D-400's sheet record, the real one and one with a single planted defect (a second label giving a different value for a size already printed on the sheet). It must report the planted defect in the planted copy and not in the real one. This also shows whether someone other than the bank's author can use it.

## Decision rule (written before the run)
- USEFUL IN USE if: at least 3 new findings across the three artifacts that both reviewers confirm as real; and the control recovers at least 3 of OI-417's 4 D-300 items; and the decoy is found in the planted copy only.
- PARTIAL if new confirmed findings are 1 or 2, or the control recovers 2.
- NOT SHOWN if no new confirmed finding, or the control recovers fewer than 2, or the decoy is missed.
- Every placeholder the questions expose is written to the placeholder rule (P1 to P8) and becomes an open item or HOLD candidate; none are added to the drawings in this experiment.
- Reported either way; findings become open items or are attached to existing ones.

## Known limits, stated before the run
- The person applying the bank (Claude) also wrote it and drew much of what it is applied to: answers may be generous to the bank or to the drawings. The blind check of each finding and the control limit this; they do not remove it.
- "New" depends on how well the records are searched; a finding marked new that a reviewer shows is known is counted as known.
- Three artifacts and one control: screen maturity at most.

## Disclosure before freezing
While choosing the decoy, Claude read D-400's size labels and noticed that the growth vessel is labelled "cylinder 13.7 m" while DR-88 gives 13.67 m. That observation was made before the run, so if the bank's application raises it, it is reported but not counted as a new finding found by the bank.
