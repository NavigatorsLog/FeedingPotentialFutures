#!/bin/bash
# copy finished verdict files from the reviewers' output folder, then score
cp -n /tmp/sweep_out/verdicts_B*_*.json verdicts/ 2>/dev/null; python3 sweep_score.py
