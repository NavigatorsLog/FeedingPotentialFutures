# E-516: do the site's headline claims, counts and older pages match the current drawings?
Written 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why:** outside AI review R-12 (items A-001, A-002, A-011, A-021): the baseline file says Rev FR and 53 sheets, the claims page compares with Rev DZ, the drawings page says 53 sheets, the two older walkthrough pages are from Rev EG.

**Not a blind test, disclosed:** the 20 claims were read beside the Rev GB sheets before this was written, because the wording to look for has to come from the sheets. What is frozen here is the rule and the decoys, and the check then runs at every release.

**Rule**
- Each claim that is drawn gets one or more exact pieces of sheet text that say the same thing (`claims_vs_drawings.json`). The claim "agrees with Rev X" only if every piece is on its sheet and no hold it lists as open is marked RESOLVED on D-003.
- A claim whose number is on no sheet, or differs, is corrected on its page and on the claims page with the old wording struck.
- `baseline.json` and the sheet counts on the home and drawings pages are written from the installed package, and the release stops if they differ.
- The older walkthrough pages keep Rev EG in their title line and must also name the current set.
**Decoys:** (1) the text "Total 2,340" on D-300 must fail; (2) HOLD 84 listed as open must fail; (3) a sheet count of 53 must fail.
**Limits:** agreement with a drawing is not proof that the drawing is right.
