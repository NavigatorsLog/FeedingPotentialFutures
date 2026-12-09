# E-343 report: a false claim about the commons panel converter, corrected

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **During E-342 I wrote something false.** I said the commons panel converter was still rated 15.3 kW while its feeder carries 17.6 kW. The drawing says otherwise: D-205's converter table already gives the commons panel 17.51 kW. I had read E-150's converter-load output (15.3 kW) as the drawn rating.
- I checked the drawing before building more work on that claim. The check showed it was false.
- The claim is struck, not deleted, everywhere it appeared:
  - Q-0359;
  - the E-342 report and catalog row;
  - OI-439;
  - README line 7.

  The E-340 report gets a clarifying note.
- **Q-0359 still needed fixing.** It had leaned on the false claim, and both blind reviewers had agreed with it without catching that. I first moved it to Yes. Both reviewers rejected that Yes: "no omission is known" is not the same as boundaries that prevent one. The record also knows of real omissions (conversion losses outside the energy budget, and a published power label without the commons load, OI-97). It is now No, with fix OI-263, and both reviewers agree.

## Check (fixed before any edit)
| Test | Result |
|---|---|
| 15.3 appears anywhere on D-205 (Rev EN) | no |
| PNL-C1 row on D-205 | 17.5 kW (DR-69 row 17.51 kW, E-177's commons feeder, earlier plan) |
| Verdict | claim false |

## Ledger
- The edits to E-342's row and OI-439 stopped the 10 answers resting on them at carry-forward. That is E-341's fix-target pinning working again.
- 9 answers were re-recorded unchanged. Both reviewers agreed with all 9 in P257, and every decoy was caught.
- Q-0359 went to Yes in P257, both reviewers disagreed, and it was re-answered No in P258, where both agreed.
- Ledger PASS: Yes 858, No 2,170, N/A 127.

## Lesson
- **A blind review that agrees is not proof that every sentence is true.** Two reviewers passed a basis that contained a false number. Checking the drawing caught it.
- **Before building on a number taken from a result file, check what the drawing actually prints.**
