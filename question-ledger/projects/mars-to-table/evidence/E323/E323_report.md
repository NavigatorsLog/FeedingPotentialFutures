# E-323 report: explicit structure records for the Mars base

Date 2026-12-08. First step of the structures walkthrough decided by Christopher (DR-102, OI-423). Built by Claude [CL] under a plan frozen before review (prereg_E323.md). AI safety gate not yet passed; human review required (DR-25).

Verdict as preregistered: FAIL (coverage check R1). Records corrected in two disclosed rounds and confirmed; usable for the build.

## Plain-language summary
Before drawing the Mars base in 3D, every shape, size and placement was written down as a record pointing at the Mars drawings D-400 and D-403, with an honest status saying whether the number is printed, only drawn, only a distance, undecided, or someone else's. Two AI reviewers checked the records blind against the drawings, with planted wrong records mixed in. They caught every planted record and confirmed every real one. But the coverage check, which Claude ran only after the review instead of before, showed that three undecided items and one item outside the shell had been left out, so the experiment fails as planned. Those were added, and the reviewers also found five records whose status was wrong. Every fix went back through blind review and passed.

## Results
| Check | Result |
|---|---|
| R1 coverage (D-400 plan and D-403: vessels, hatches, crossovers, connectors, outside items, HOLDs) | FAIL as frozen: HOLD 60, 61, 65, burner box CMB-Gn and tags HT-Gn-01, HT-XO-01A, TCS-EM missing; hatch details and panels not in the out-of-scope list. Run after review, not before (Claude's error). Fixed in round 2. |
| R2 blind review, round 1 (23 records, 4 decoys) | Both reviewers flagged all 4 decoys and confirmed all 23 records. Both questioned the status of 3 records (upheld). |
| Round 2, disclosed (7 changed or added records, 2 decoys) | Decoys caught by both; 5 confirmed; 2 rejected by both for wrong status (upheld). |
| Round 3, disclosed (3 status fixes, 1 decoy) | Decoy caught by both; all 3 confirmed. One fix (S03) was Claude's, for the same flaw reviewers had passed in round 1. |
| R3 status mix, final (25 records) | dimensioned 9; drawn, not dimensioned 3; distance only, direction illustrative 4; value printed, position not given 2; not established 4; partner volume, not defined 2; partner item, size printed 1 |

## What this allows
E-324 may build the Mars structures walkthrough from structures_mars.json (hash 0fa3c417) only.

## Lessons
- Run the coverage check before the blind review.
- A status describes what the sheet gives for the whole record: a record of hatches with no printed size is "drawn, not dimensioned" even when other facts in it are printed.
