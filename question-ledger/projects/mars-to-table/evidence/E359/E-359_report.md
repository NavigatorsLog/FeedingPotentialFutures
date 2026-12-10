# E-359: attacking our own checkers (OI-271, batch 1)

AI safety gate not yet passed; human review required (DR-25). Preregistered (prereg_E359.md, hash d81cc9a0) before any attack ran. Claude's choices marked [CL].

## Plain-language summary
We broke the record nine ways on purpose to see whether our checks notice. They caught eight. The one that got through was the one we expected: someone could change an answer and write a fake review for it in the reviewers' name, with a correctly recomputed fingerprint, and the ledger check would accept it. We built a second check that traces every review back to the actual review packet and its log; it catches the fake in both forms we tried, and it passes on all 3,155 real answers. It now runs before every release.

## Results (each attack applied to the working copy, checked, then restored from git)
| ID | Attack | Check | Result |
|---|---|---|---|
| A1 | delete a cited evidence file | ledger | caught (L6, L7) |
| A2 | change one character in a cited file | ledger | caught (L7 stale) |
| A3 | point an answer at a different file with that file's correct hash | ledger | caught (L9 changed after review) |
| A4 | change a tracked file, leave the manifest | manifest | caught |
| A5 | swap two hashes in the manifest | manifest | caught |
| A6 | change an answer and forge its review with a recomputed hash | ledger | **missed** (as expected) |
| A7 | add a test-run record with no raw data, witness or procedure hash | ledger | caught, bluntly: any new run trips the standing fact that no runs exist; nothing checks the record's own fields |
| A8 | change an open item's text that answers cite | ledger | caught (26 answers stale) |
| A9 | drop reopen_if from a Yes and forge its review | ledger | caught (L3) |

## The fix for A6 (built after the miss: post hoc, disclosed)
tools/check_signoffs.py: each answer's review must name a packet that exists and holds the question; one of that packet's items must match the answer's content exactly; the packet's combine log must exist, be accepted, and list the reviewing models or reviewer. Baseline on the real ledger: PASS for all 3,155 answers (after two calibration fixes made before the re-run: early packets can hold a planted item on the same question, and standing facts were renamed SF to FACT; both are handled as check_ledger handles them). Frozen, then A6 re-run in two forms: both caught (S2), while the ledger check alone still passes them.

## Limits
- Someone who also rewrites the packet file and its log is not caught by these checks; such a rewrite shows in git history.
- A7: when real test runs start, a test-run record needs its own required fields (raw data hash, procedure hash, witness); this belongs to OI-298 (the test-run record form), which stays open.
- Not yet attacked (OI-271 stays open): the drawing checker, the claims check, the hold checker, the language checker, and mass, carbon, water and energy closure checks.
