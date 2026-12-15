# E-403 preregistration: assumption audit (load-bearing weak assumptions)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Christopher's reply "Give it a go" (14:30) to the proposal of an assumption audit tested on the known water error. Recorded as DR-135.

## Question
Can a mechanical scan of the record find load-bearing assumptions with weak sources, well enough that, run on the record as it stood before E-400, it would have flagged the 50 L/m2 tray water figure?

## What we measure with (fixed before running)
- **Snapshot:** the catalog as committed at release 2026-12-12-RevFI-E-399 (commit fab10ecb90), and input files in experiment folders E-001 to E-399 only. Nothing from E-400 onward.
- **Assumption records:** every JSON object in files named sources*, inputs*, params* or *_sources* that holds a numeric field and a text field named src, source or basis. Each such object is one assumption.
- **Provenance chasing:** if the source text cites a catalog record (C-nnn, SRC-nnn, OI-nnn, E-nnn), that record's own catalog text is appended to the assumption's source text before grading. An assumption is only as strong as what it cites.
- **Weakness score** (frozen word lists, case-insensitive, whole-text counts):
  - weak (+1 each): assumed, [cl], planning, placeholder, estimate, typical, rule of thumb, no source, unsourced, tbd, illustrative, guess, simulation, simulated, configuration, not a design, not measured, stand-in, order of magnitude
  - strong (-1 each, floor at 0 total): ntrs, doi, table, measured, datasheet, standard, handbook, test data, primary
  - score = max(0, weak - strong) + 1 if the source text is shorter than 25 characters
- **Load:** the number of catalog rows, other than the experiment's own row, whose text mentions the experiment that owns the file (E-nnn), in the E-399 catalog.
- **Rank:** weakness x log(1 + load); ties broken by load.
- **Files:** this preregistration and audit_E403.py, hashed in FROZEN_E403.txt before the run.

## Decision rule
- **PASS (method works)** if the tray water assumption of E-068 or of E-064 ranks in the top 10 of all assumptions, AND the specific heat of water in E-068's sources ranks below the median.
- Otherwise **FAIL**: the method missed a known error, and its other findings are not used.

## Honesty limits stated in advance
- I already know the answer. The word lists were written to name general classes of weak source, not the culprit, and do not contain "BioSim". The test is still not blind, so the real value is in what else the method finds.
- The top 15 other assumptions are listed and then judged by hand, a second step that is not mechanical and is marked as such.

## Controls
- **Positive control:** the 50 L/m2 tray water figure (known bad).
- **Negative control:** water specific heat (known good).
- **Snapshot control:** the script refuses to read any folder numbered E-400 or above, and checks that the catalog's last experiment row is E-399.
