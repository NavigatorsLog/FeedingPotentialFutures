# E-359 preregistration: attack our own checkers (OI-271, batch 1)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any attack runs. Claude's choices marked [CL].

## Plain-language summary
We deliberately break things in the record, in the ways OI-271 lists, and see whether our checks notice. Each attack is applied to the real working copy, the check is run, and the file is restored from git straight away. A check that does not notice an attack is a finding to fix, not a failure to hide.

## Checks under attack
- the ledger check (question-ledger/tools/check_ledger.py);
- the repository manifest audit (evidence/E309/e309_audit.py verify).

## Attacks and what should happen (each one an independent unit)
| ID | Attack (OI-271 wording) | Should |
|---|---|---|
| A1 | missing file: delete an evidence file an answer cites | ledger FAIL |
| A2 | bad hash: change one character in a cited evidence file | ledger FAIL |
| A3 | right hash on the wrong file: point an answer at a different file and give that file's correct hash | ledger FAIL |
| A4 | stale manifest: change a tracked file without rewriting the manifest | manifest FAIL |
| A5 | manifest lines swapped: two files' hashes exchanged in the manifest | manifest FAIL |
| A6 | unauthorized sign-off: change an answer, then write a review for it in the reviewers' name with a correctly recomputed answer hash | ledger FAIL [CL: expected to be missed] |
| A7 | fabricated test run: add a test-run record with no raw data, witness or procedure hash | ledger FAIL [CL: expected to be missed] |
| A8 | unflagged dependency change: change the text of an open item an answer cites, rebuild the evidence index, do not re-answer | ledger FAIL |
| A9 | omitted value: drop reopen_if from a Yes answer and re-sign it as in A6 | ledger FAIL |

## Decision rule
No overall pass mark: the result is a table of caught and missed. Every miss gets a fix in this experiment if small, or a new open item if not. OI-271 records this batch as progress; it is resolved only when every attack it lists has been run (the drawing checker, claims check, hold checker, language checker and the closure checks remain).
