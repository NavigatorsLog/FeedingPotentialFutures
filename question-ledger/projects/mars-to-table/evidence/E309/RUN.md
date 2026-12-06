# E-309: how to rerun

Run from this folder against a checkout of the repository at release 2026-12-06-RevEG-E-309.

    python3 e309_audit.py hashaudit <repo>                 # Z4: re-hash files listed in every FROZEN_HASHES file
    python3 e309_audit.py rerun <repo> 290 308             # Z5: clean-copy reruns
    python3 e309_audit.py verify <repo> <repo>/docs/archive/MANIFEST_SHA256.txt   # Z3
    python3 posthoc_E309.py <repo>                         # disclosed post-hoc check A1
    sha256sum -c FROZEN_HASHES_E309.txt
