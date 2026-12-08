# E-325 preregistration: explicit structure records for the Earth twin (D-402, D-407, D-408, D-409)

Date 2026-12-08. Second site of the structures walkthrough decided by Christopher (DR-102, OI-423). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Question
Can every shape, size and placement the Earth twin structures walkthrough will draw be written down as a record traced to a printed value on D-402, D-407, D-408 or D-409 (Rev EG), with anything not printed marked as such, so that the walkthrough invents nothing?

## Records (the instrument, frozen and hashed before any review)
structures_earth.json. Each record: id, item, tags, what is stated (values with units), the sheet and the printed text it rests on, and a status:
- dimensioned: the value is printed on the sheet;
- drawn, not dimensioned: shown on the sheet, no number printed (the walkthrough may draw it at the drawn proportion, labelled so);
- distance only, direction illustrative: the site sheets are not to scale and give distances, not bearings;
- not established: the sheet says it is undecided (a HOLD) or gives no value;
- partner volume, not defined: "by others" or outside the food system's scope; drawn as a labelled empty volume with nothing inside (DR-102).
Written by Claude [CL] from the published Rev EG sheet PDFs (site/drawings) and the sizes table they are generated from (E071/sizing_dr88.json, 4e28ff60).

## Checks
- R1 coverage: every vessel, hatch, crossover, connector, outside item and HOLD that D-402, D-407, D-408 and D-409 show appears in a record or in an out-of-scope list with a reason. Pass: 100%.
- R2 blind review: two AI reviewers (sonnet, then opus; separate runs; the first verdicts moved away before the second starts; no key in their copy) mark every record correct or wrong against the four sheets. Four planted wrong records (decoys) are shuffled in; the key is kept outside the review copy. Pass: both reviewers flag all four decoys, and every real record is confirmed by both after at most one correction round (a record either reviewer rejects is checked against the sheet and either fixed and re-reviewed, or kept with the reason recorded).
- R3 status check, reported only: count of records by status, so the share of the scene that is printed, drawn, illustrative, unknown or partner is published.
- PASS only if R1 and R2 pass. Reported either way.

## What a PASS allows
Building the Earth twin structures walkthrough (E-326) from these records only: every object links to its record and sheet, and its status is shown on screen.

## Changes from E-323 (lessons)
- R1 coverage is run before the blind review, not after; its result is recorded in FROZEN_HASHES_E325.txt with the hash.
- The status key from E-323 (seven statuses, as finally reviewed) is used from the start and given to reviewers.
- The Earth twin has no partner volumes; the twin is wholly the food system's.
