# Deep sheet check: standing step on drawing revisions (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Adopted after E-357 (DR-113). Claude's choices marked [CL].

## When
Every time a drawing sheet is revised and published (E331/publish_revision.py), before the release goes out.

## Steps
1. Build two packets for the revised sheet as in E-357 (walkthrough/sheetcheck): the deep check (DSC_PROTOCOL.md section 2) and the plain review (section 3), each with the full record including all drawings, each capped at 8 needs, needs written as questions.
2. Run both arms separately; hash their outputs.
3. Mix, shuffle and hide the arm; one blind judge with the full record scores covered, partly, not covered and invented.
4. Not-covered needs from either arm become open items tagged "DEEP SHEET CHECK"; partly ones stay in walkthrough/sheetcheck quarantine; any invented flag is reported and fixed in the method.
5. Report per sheet: counts by arm, invented, the new open items.

## Review point (fixed now)
After the next three revised sheets: if over all six sheets the deep check's not-covered total is not above the plain review's, drop the deep arm and keep the plain review, which is cheaper [CL]. If it is above, drop the plain arm. Either way, the sheet check continues.
