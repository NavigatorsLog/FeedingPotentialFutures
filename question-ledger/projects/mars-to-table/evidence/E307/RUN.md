# E-307: how to rerun

Run from this folder. The features step needs the test procedures page and the ledger answers from this repository.

    python3 e307_features.py ../../../../../site/reports/TP-V7.html ../..    # writes features_E307.json
    python3 e307_rank.py                                                     # reads features_E307.json, writes results_E307.json
    sha256sum -c FROZEN_HASHES_E307.txt

Note: the ledger answers change with every release, so rerunning e307_features.py on a later release can give different citation counts. The archived features_E307.json is the frozen input to e307_rank.py. E-309 clean rerun: e307_rank.py regenerated results_E307.json byte for byte.
