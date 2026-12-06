# E-310 preregistration: can a frozen word-overlap rule find ledger answers that point to the wrong open item?

Date: 2026-12-06. Desk experiment by Claude [CL], under Christopher's "Continue". AI safety gate not yet passed; human review required (DR-25).

## Why
Blind review packets P142 to P164 kept finding No answers whose named fix (open item) does not address the gap they describe: 11 such corrections are recorded in the answer histories. Most came from the 2026-12-01 batch. Reviewing all 2,165 No answers by hand is too costly, so this tests a cheap screen first.

## Instrument (frozen before any output exists)
e310_flag.py, as its header states: TF-IDF fit between the question plus the answer's reason and every open item's task text; FLAG if the named item ranks worse than 15th and the best item scores at least twice as high (or the named item scores zero).

## Calibration (known labels, scored after freezing)
The 11 recorded corrections give 11 known-wrong pairs (the pointer before correction) and 11 known-right pairs (the accepted pointer after). Rule K: the screen is usable only if it flags at least half the known-wrong pairs and at most a fifth of the known-right pairs. If K fails, the blind review below still runs, and the screen is reported as not useful.

## Blind review with a control and decoys
- Sample: 20 flagged and 20 unflagged No answers, drawn at random with seed 310, shuffled together. Reviewers do not know which are which.
- Decoys: 4 more items, each a real answer whose fix is replaced by a randomly chosen open item from an unrelated subject (drawn with seed 3100 from items sharing no TF-IDF term with the answer). A reviewer who calls fewer than 3 of the 4 decoys wrong is not counted.
- Two reviewers (Claude opus and Claude sonnet, as subagents) each see, per item: the question, the answer's reason, the named open item's text, and the full open-item list. They judge: does the named item address the gap the reason describes? (fits, does not fit, unsure).
- An item is "wrong pointer" if both counted reviewers say "does not fit".
- Rule R: the screen is useful if the wrong-pointer rate among flagged items exceeds the rate among unflagged items, with a one-sided Fisher exact test p < 0.05. Both rates are reported with Wilson 95% intervals.

## What happens next
If R passes, every flagged answer becomes a work queue (a new open item) to re-answer in batches, each through the normal blind review. Nothing is corrected inside E-310. If R fails, the screen is dropped and the ledger keeps relying on the blind reviewers' second looks.

## Report either way
All results are published in E-310. The judgments are AI reviews; they estimate how often pointers are wrong but do not settle any single answer.
