# E-311: how to rerun

Requires Python 3 (standard library only). Run from this folder.

Sweep (census):
    python3 sweep_prep.py          # against release 2026-12-06-RevEG-E-310; seed 311; writes 27 batches of 80 with 6 decoys each and keys/key_Bnn.json (paths inside the script point at the working checkout)
    sha256sum -c FROZEN_HASHES_E311.txt
    # two blind reviewers per batch read INSTRUCTIONS.md and write verdicts/verdicts_Bnn_{opus,sonnet}.json
    python3 sweep_score.py         # writes sweep_results.json; prints the census and reviewers not counted

Corrections:
    # adjudication inputs: adjudication_S1_items.json, adjudication_S2_items.json, adjudication_R1_items.json; outputs adjudication_S1.json, adjudication_S2.json, adjudication_R1.json (R1 final: adjudication_R1_final.json)
    python3 sweep_corrections.py S1 '^B0[1-9]-'
    python3 sweep_corrections.py S2 '^B(1[0-9]|2[0-7])-'   # uses choices.json, overrides.json
    python3 sweep_reroute.py                               # amendment 1 re-routes of stage 1 answers (reroute_S1.json)
    python3 reopen_fix_S2.py; python3 reopen_fix_S3.py; python3 reopen_fix_S4.py; python3 reopen_fix_S5.py   # re-answers after ledger review disagreements
    # each writes a batch into question-ledger/projects/mars-to-table/batches/; record with tools/answer.py

Checks reported in E311_report.md: consistency_E310.txt (agreement with E-310), closed_target_check.txt (amendment 1), review_process_notes.md.
The ledger blind review of the corrections ran through tools/nightly.py (packets P167 to P188); its logs are in reviews/log/.
