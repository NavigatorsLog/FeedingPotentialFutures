# Deep sheet check (DSC): protocol v1 (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Christopher chose this on 2026-12-09 (DR-113), after four Workforce Walkthrough runs (E-353 to E-356). Frozen and hashed before any sheet is drawn or checked. Claude's choices marked [CL].

## Plain-language summary
Each drawing sheet gets checked by imagining the people who would build it and use it, following each of their tasks down to the number they would rely on, and asking whether the record gives it. The claim is narrow: this finds real gaps on a sheet, without inventing anything. It is no longer asked to rediscover the record's own open items. To see whether the method adds anything, the same kind of reviewer also checks each sheet plainly, with no method, and a blind judge scores both lists without knowing which is which. Three sheets are drawn at random first; the check becomes a standing step for drawing revisions only if it holds on all three.

## 1. The claim (narrowed from the walkthrough, stated openly)
A deep sheet check finds, on a single drawing sheet, at least one engineering or operational gap that the full record (drawings included) does not answer, and nothing it reports asserts a fact the record lacks.

## 2. The method arm (DSC)
A reviewer gets the sheet, the full record and these instructions: name the 2 to 4 roles (from roster v2, walkthrough/roster_v2.json) who build, install, inspect or operate what the sheet shows; for each, list what they touch on this sheet, the checks their trade makes before relying on it, and the numbers those checks need; follow each to the basis (layers L1 task, L2 thing, L3 check, L4 basis) through the four lenses (process, obligation, curiosity, responsibility); search the record for each basis; report a need only where the basis is missing. Needs are written as questions or as "the record needs X"; they must not state how the design works beyond what the record says.

## 3. The control arm (plain review)
The same model, the same sheet, the same record, the same cap, with only: "Review this sheet for gaps: things someone would need to build or operate it that the record does not answer."

## 4. Fairness
- Each arm reports at most 8 needs per sheet [CL], so neither wins by volume.
- The arms run separately and never see each other's output.
- The judge (a third reviewer) gets both arms' needs for a sheet, shuffled together, with arm hidden, and the full record including drawings. Verdicts: covered, partly, not covered, and an invented flag (asserts a fact the record lacks).

## 5. Sheets
Three sheets drawn with seed 4130 [CL] from the register (D-001), excluding the administrative sheets D-001 to D-006 and the site plans D-401 to D-403 (no buildable detail on their own) [CL]. The draw is recorded before any arm runs.

## 6. Decision rule (fixed now)
- **Per sheet, DSC passes** if it has at least 1 not-covered need and no invented flag that survives. An invented flag can be overturned only by quoting the record text that supports the need; the overturn is disclosed.
- **Standing step:** DSC becomes a check on every drawing revision only if it passes on all 3 sheets (the maturity gate: three independent looks).
- **H-CARD (reported, not deciding):** DSC's not-covered count is at least the plain review's on at least 2 of 3 sheets. If not, the method adds nothing over a plain look, and that is reported as such.

## 7. What is promoted
Not-covered needs from either arm become open items with a DSC tag, as they are real gaps whichever arm found them. Partly answered needs stay in quarantine.
