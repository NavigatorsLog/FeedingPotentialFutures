# E-312: how to rerun

Python 3, standard library. Run from this folder against release 2026-12-06-RevEG-E-311.
    python3 sample_E312.py                 # paths inside point at the working checkout; writes sample_E312.json (seed 312)
    sha256sum -c FROZEN_HASHES_E312.txt
    # writer subagent fills /tmp/e312/extended.json (copy kept as extended_E312.json)
    python3 build_review_E312.py           # writes the blind set and key_E312.json (seeds 3120, 3121)
    # two reviewers follow REVIEW_E312_template.md and write verdicts_opus.json, verdicts_sonnet.json
    python3 score_E312.py verdicts_opus.json verdicts_sonnet.json
    python3 fix_basis_E312.py              # the four basis corrections (batch b_E312_basis.jsonl)
