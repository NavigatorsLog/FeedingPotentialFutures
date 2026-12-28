# E-471 amendment A1 (written after run 1, before run 2)
AI safety gate not yet passed; human review required (DR-25).

- **Run 1 stands as recorded** (results_E471_run1.json): 62 in the census, 43 Exact, 0 within 0.1%, 0 Different, 19 did not run. The E-220 chain did not run, because the USDA nutrient tables were not in this workspace.
- **Files added since run 1:**
  - USDA SR28 tables from the public GitHub copy the project has always used. Three of three match the fingerprints frozen in E-043.
  - Frozen inputs for E-004, E-091, E-096 and E-098, and all of E-001 to E-003, from the D: drive. The census grows from 62 to 65.
  - DR-06 and the atlas builder, which some scripts fingerprint before running.
  - BioSim source at the recorded commit 9a45d55, for its schema file.
- **Runner fixes:** E-207 and E-210 take an input file and an output file, but run 1 gave them only one. E-044 and E-045 expect a copy of E-032 or E-034 beside them, checked by fingerprint; the runner now makes that copy.
- **Unchanged:** the outcome classes, Rule A, Decoy A, P1 and P2. P2 is judged on run 1 (62) and reported again for run 2 (65).
- **Decoy B2 had a gap in its rule.** Four of the five drawn scripts refused to run on altered inputs, because they check the inputs' fingerprint themselves. That is the protection working, but the rule only allowed "Different". Both outcomes are now counted as caught, and reported separately.
- **Run 2** covers the chain, its decoy, control B1, and only those census experiments that did not run in run 1, plus E-001 to E-003.

## Pass 3 (added after run 2, before pass 3)
- Run 2: chain 4 of 4 Exact, its decoy 4 of 4 Different, control B1 Exact, census 55 Exact, 0 Different, 10 did not run.
- Pass 3 retries only E-043, E-045, E-210, E-213 and E-214, whose files all survive and only had to be placed beside the script. E-208, E-209, E-211, E-216 and E-217 stay "did not run": they need the lost E-199, E-200 or E-204 inputs.
