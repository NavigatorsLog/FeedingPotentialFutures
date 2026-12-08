# OI-419 plan: correct FACT-11 and re-record the answers that cite it

Date 2026-12-08. Written by Claude [CL] before any answer is re-read. AI safety gate not yet passed; human review required (DR-25).

## What is wrong
FACT-11 says experiment scripts, frozen inputs and hash files are kept on Google Drive and the D: drive, not in the repository, except E-220's. On 2026-12-08, 89 experiments from E-220 to E-322 keep scripts (.py) in the repository (evidence/ or question-ledger/projects/mars-to-table/evidence/); none before E-220 do. Its check (regex "repo_root" in config.json) does not test the statement, and because the check value is always "ok", answers citing FACT-11 were never flagged stale.

## Fix
1. Strike the old statement and add the corrected one; replace the check with a regex on the repository manifest (docs/archive/MANIFEST_SHA256.txt) that holds only if a script from E-220 and one from the newest experiment folder are listed. check_ledger.py is not changed (40 answers cite it).
2. Every answer citing FACT-11 (53) is re-read against the corrected fact.

## Decision rule (fixed before reading the answers)
- An answer CHANGES if its answer word, basis, follow-up or fix rests on scripts, frozen inputs or hashes being absent from the repository for an experiment from E-220 on.
- An answer whose claim concerns only experiments before E-220, or only the reports, keeps its answer word; its FACT-11 wording is updated to the corrected statement if it quotes the old one.
- Every changed or reworded answer goes to ledger blind review (two reviewers, a planted decoy), as before. Outcome reported either way, including if no answer word changes.
