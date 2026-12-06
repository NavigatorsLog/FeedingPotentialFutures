# E-306: how to rerun

Requires Python 3 and the iapws package (pip install iapws). Run from this folder.

    python3 e306_cooker.py                       # writes results_E306.json (boiling points, minimum gauge rating)
    python3 eval_e306.py <revEF_dir> <revEG_dir> checker/chk_revEG.json           # needs the Rev EF and Rev EG sheet PDFs
    python3 eval_e306.py <revEF_dir> <revEG_dir> checker/chk_revEG.json --decoy   # decoy run: R1 must fail
    sha256sum -c FROZEN_HASHES_E306.txt

E-309 clean rerun: e306_cooker.py regenerated results_E306.json byte for byte.
