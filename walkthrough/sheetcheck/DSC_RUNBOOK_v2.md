# Deep sheet check: standing step on drawing revisions, version 2 (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Version 1 (DSC_RUNBOOK.md) is kept unchanged. Changed by DR-114 (2026-12-10) after E-360 showed a single blind judge's "not covered" held on a second look for only 23 of 33 promoted gaps. Claude's choices marked [CL].

## Plain-language summary
A gap found by the sheet check or the walkthrough becomes an open item only when two separate blind judges, working apart, both say the record does not answer it. That is the same rule the question ledger uses for answers. Everything else in version 1 stays.

## Changes to version 1
- Step 3: ~~one blind judge with the full record scores covered, partly, not covered and invented~~ **two blind judges, run one after the other and never shown each other's verdicts, each with the full record including the current drawings (checked by tools/check_drawing_rev.py first), score covered, partly, not covered and invented.**
- Step 4: ~~not-covered needs from either arm become open items~~ **a need becomes an open item only if both judges say not covered and neither flags it invented. If the judges split, it stays in quarantine with both verdicts recorded.**
- New: the split rate between the two judges is reported every run, so the reliability of the judging itself is measured, not assumed.

## Unchanged
Both arms (deep check and plain review), the 8-need cap, needs written as questions, and the review point after three more revised sheets.
