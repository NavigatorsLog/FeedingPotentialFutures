# E-311 preregistration: sweep every No answer's open-item pointer (OI-345, option A)

Date: 2026-12-06. Decision: Christopher, 2026-12-06: "A - continue" (sweep all No answers, recommended by Claude [CL] after E-310). AI safety gate not yet passed; human review required (DR-25).

## Population and order
Every No answer whose named fix is a catalogued open item at release 2026-12-06-RevEG-E-310, shuffled with seed 311 into batches of 80 (sweep_prep.py).

## Instrument (frozen before any batch is reviewed)
- Two blind reviewers per batch (Claude opus and Claude sonnet as subagents), with the same task and wording as E-310: does the named open item address the gap the reason describes (fits, does not fit, unsure; name a better item or none)?
- Each batch hides 6 decoys: real answers whose fix is replaced by an open item sharing no TF-IDF term with the question and reason.
- A reviewer counts for a batch only if it calls at least 5 of the 6 decoys "does not fit". A batch with a non-counting reviewer is rerun once with a fresh reviewer of the same model; if that also fails, its items stay DISPUTED.
- sweep_score.py: an item is WRONG if both counted reviewers say "does not fit", FITS if both say "fits", and DISPUTED otherwise.

## What is done with the outcome
- WRONG with an agreed better item: the answer is re-pointed to it.
- WRONG with different or no better items: Claude chooses among the named items, or adds a new open item when both say none [CL]. Each such choice is marked.
- Every correction goes through the normal ledger blind review (nightly packets with planted wrong answers) before publication. A correction the ledger reviewers reject goes back once more, then is left as it was and listed.
- DISPUTED items are not changed. They are listed, with counts.
- The work is published in stages (several releases), each passing the release gate and ledger check.

## Reported either way
- The census rate of WRONG pointers, with a Wilson 95% interval (this measures what two AI reviewers agree on, not truth); counts of FITS and DISPUTED; decoy catch rates per reviewer and batch.
- A consistency check: agreement with the E-310 judgments on the answers that both reviews saw (reported, no pass mark).
- The open items that collected the most wrong pointers.

## Maturity
This corrects bookkeeping in the ledger. It changes no design claim.
