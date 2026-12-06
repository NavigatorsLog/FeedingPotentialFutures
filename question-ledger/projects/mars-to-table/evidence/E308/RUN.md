# E-308: how to rerun

Run from this folder against a checkout of the repository at release 2026-12-06-RevEG-E-308.

    python3 eval_e308_v2.py <repo>/site <repo>            # rules R1 to R4
    python3 eval_e308_v2.py <repo>/site <repo> --decoy    # decoy: R3 must fail
    sha256sum -c FROZEN_HASHES_E308_v2.txt
