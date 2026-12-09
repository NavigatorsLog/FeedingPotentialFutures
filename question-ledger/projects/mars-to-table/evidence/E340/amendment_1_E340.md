# E-340 amendment 1 (before any run)

AI safety gate not yet passed; human review required (DR-25).

E-049's script refuses to run if any input file's hash differs from the one frozen in 2026-11 (lines 4, 5 and 7: an integrity guard). Swapping in the P10 inputs therefore cannot run it byte for byte. Amended: S1 runs a copy of e049_run.py with only those three guard lines removed; every computing line is identical (the diff is saved as e049_guard_removed.diff). The S1 control (the guard-removed copy on the original inputs reproduces E049_results.json exactly) shows nothing else changed. The other four scripts have no such guard and run unchanged.
