# E-471: do the recovered files let past experiments be rerun? (OI-563, DR-192)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Plain-language summary

- **The early record is not gone.** Files survive for 217 of the first 219 experiments, and 118 of those still have their scripts.
- **They still work.** 65 early experiments have both a run script and a recorded result. 59 were rerun and gave exactly the recorded numbers. None gave a different number.
- **The Moon and Mars food reserve results rerun exactly.** E-220, E-453, E-456 and E-462 had looked blocked. All four match every recorded value.
- **The crop baseline behind them (E-213) also reruns exactly.**
- **What is really lost is small:** four input files (E-198, E-199, E-200, E-204). Six early scripts need them. The recorded results and reports of those six survive.
- **E-470 overstated the loss.** It searched the repository and one of two project folders on the D: drive, then listed files as not found. The corrections are below.

## Results

| Test | Result |
|---|---|
| Food reserve chain (Rule A: all four must reproduce) | **Pass: 4 of 4 exact** |
| Decoy A: same chain, 1.7 instead of 1.8 kg of Earth food per person-day | Caught: 4 of 4 different |
| Control B1: E-444, which reproduced in E-470 | Exact |
| Census, run 1 (as frozen) | 43 of 62 exact, 0 different, 19 did not run |
| Census, final (after adding missing files, amendment A1) | **59 of 65 exact, 0 different, 6 did not run** |
| Decoy B2: five experiments with every input raised 10% | Caught: 1 gave different numbers, 4 refused to start |

- **Prediction P1** (the chain reproduces): right.
- **Prediction P2** (at least 70% of the census reproduces): **wrong on run 1 (43 of 62, 69%)**, by one experiment. It is met only after the missing files were added (59 of 65, 91%).
- **The four refusals are good news.** Those scripts check their inputs' fingerprints and stop if anything changed. The rule had not allowed for that, so it was recorded as a gap in amendment A1.

## Corrections to E-470

| E-470 said | What E-471 found |
|---|---|
| Folders for E-136, E-213 and E-216 were not found | E-213 and E-216 are complete on the D: drive. E-136 survives as its report only |
| The E-453 chain is blocked by missing files | It reruns exactly. Two small input files were rebuilt from quoted values |
| The BioSim Python client is not in the repository | It is there, inside several experiments' own folders (for example evidence/E261/pkg) |
| Named files are missing for 49 experiments | 27 of the 90 distinct missing names exist elsewhere in the repository, under another experiment's folder |
| The BioSim Java build would have to be rebuilt | Right. It builds from public source plus this project's patches; whether it gives the recorded results is E-472 |

E-470's counts for the public repository alone still stand: 236 experiments have no evidence folder there.

## How the files were checked

- The project recorded a fingerprint (sha256) of many files when each experiment was frozen. 736 of the 2,083 recovered files match a recorded fingerprint exactly.
- The USDA nutrient tables were fetched again from their public source. All three match the fingerprints frozen in E-043.
- **Two inputs are rebuilt, not recovered:** the E-136 and E-200 values the chain uses (15 crew, 1.8 kg per person-day, 2,000 kg reserve, 171.2-day gap, 30-day margin). They come from other frozen records that quote them. They are labelled as rebuilt.

## Limits

- An exact rerun shows the arithmetic repeats. It does not show the inputs or the design are right.
- E-116 to E-206 survive mostly as reports and preregistrations, without scripts, so they were not rerun.
- The six that did not run: E-208, E-209, E-211, E-214, E-216, E-217.
- The rebuilt E-136 and E-200 files carry only the values the chain reads.
- Same author, same code, so this is one look at maturity 1.

## What happens next [CL]

1. A backup of the recovered files was made and tested: it was unpacked elsewhere, all 11,858 files matched, and the food reserve chain reran exactly from it. Both copies sit on the same drive for now, so a copy somewhere else is still needed (the file is too large for the Drive connector).
2. The recovered files are **not** published yet. They have not been checked for personal details, and that step waits for Christopher.
3. E-472 tests the rebuilt BioSim simulator.
