# E-310: how to rerun

Requires Python 3 with scikit-learn and scipy. Run from this folder against a checkout of release 2026-12-06-RevEG-E-309 (the answers as they stood before E-310's corrections).

    python3 e310_flag.py <repo>/question-ledger/projects/mars-to-table/answers <repo>/question-ledger/ledger/questions.jsonl <repo>/site/assets/data/catalog.json scores_E310.json
    python3 e310_sample.py            # needs the paths inside the script edited to your checkout; writes the blind review folder and key_E310.json
    python3 e310_score_printfix.py e310_verdicts_opus.json e310_verdicts_sonnet.json
    sha256sum -c FROZEN_HASHES_E310.txt
