# E-470: can past experiments be rerun from the repository? (OI-282, DR-191)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Plain-language summary

- **About half the record has no files in the repository at all.** 236 of the 469 experiments have no evidence folder there, including everything before E-220. Their files live on Google Drive or D:, if anywhere.
- **Of the rest, far fewer can really be rerun than a file check suggests.**
  - **A file check passes 148 experiments:** every file their scripts name is in the repository.
  - **Actual reruns:** only 1 of 5 sampled experiments really reran and matched. The other 4 needed outside software (the BioSim Java build, its Python client, an external drawing program) or the review keys lost in the reset.
  - **A follow-up scan, done after seeing that:** 60 of the 148 have hidden needs like these, and about 88 look self-contained.
- **49 experiments are blocked by named missing files.**
  - **The drawing workspace (E-071) blocks 47 of them.**
  - **The Mars and Moon crop-model files (E-043, E-047, E-136, E-213, E-216) block 5 to 7 each.**
- **Some missing pieces are on your Drive:**
  - the BioSim Python package (m2t_biosim_v0.1.0.zip);
  - the drawing library (E058_lib_draw.py);
  - the E-043 crop model (sr28.py);
  - the E-047 and E-071 folders.
- **Not found by name:** the BioSim Java build, and folders for E-136, E-213 and E-216.

## What was frozen

- prereg_E470.md, inputs_E470.json (DR-136: PASS) and run_E470.py (FROZEN_E470.txt), fixed before the run. No amendments.
- **Instrument:** a static scan of every experiment's repository evidence and the experiment files its scripts reference, plus 5 real reruns in a scratch copy (seed 470). Nothing in the repository was changed.

## Results

| Class | Meaning | Experiments |
|---|---|---|
| A | script present; every named file is in the repository | 148 |
| C | script present; a named file is missing | 49 |
| D | evidence present, but no script | 36 |
| N | no evidence folder in the repository (all of E-001 to E-219, and others) | 236 |
| **Total** | | **469** |

**Sampled reruns (control C1):**

| Experiment | Result | Why |
|---|---|---|
| E-444 | Reproduced exactly | |
| E-246 | Failed | needs the review keys (lost, DR-189) |
| E-272 | Failed | needs the BioSim Python client (m2t_biosim), not in the repository |
| E-285 | Failed | needs the BioSim Java build (biosim_fix7.jar), not in the repository |
| E-383 | Failed | calls an outside program that is not installed here |

**Most common missing folders (class C):** E071 drawing workspace (47 experiments), E213 (7), E047 (6), E043, E136, E216 and E148 (5 each).

## Controls and predictions

| Check | Result |
|---|---|
| C1: at least 4 of 5 sampled reruns reproduce | **Failed: 1 of 5** |
| C2: the E-453 chain is class C, missing E043, E047, E136, E213 or E216 | Pass |
| D1 (decoy): a planted script naming a file that doesn't exist is class C | Pass |
| P1: fewer than half of the 469 are class A | Right (148) |
| P2: at least 4 of 5 sampled reruns reproduce | **Wrong (1)** |

## Follow-up scan (made after seeing the results, not preregistered)

explore_E470.py scans the 148 class-A scripts for the kinds of needs the reruns exposed. 60 of them have at least one:

| Need | Experiments |
|---|---|
| BioSim Python client (m2t_biosim) | 32 |
| BioSim Java build (.jar) | 30 |
| Calls an outside program | 46 |
| Drawing library (lib_draw) | 6 |
| Installable packages (sklearn, playwright, iapws) | 9 |
| Review keys | 2 |

It flags all 4 failed reruns and not E-444, which ran. On that reading, about 88 experiments (19% of the record) can be rerun from the repository alone.

## Limits

- The scan follows the folder convention used since E-220. A few class-C entries are scan errors: names assembled in code, such as "shot_", and a docstring's trailing full stop (E-295, E-297, E-321, E-326, E-328). So class C is slightly too high.
- The scan can't see dependencies outside the experiment folders; that is what C1 exposed. The follow-up scan is a rough estimate only.
- Drive was searched by file and folder name only, and only for the main missing pieces.
- Maturity 1: one look.

## What it means [CL]

1. **Most of the record can't be rerun as it stands,** which is the risk OI-282 named.
2. **The cheapest big win is recovery from Drive.** Copying the BioSim client, the drawing library and the crop-model folders into the repository would unblock up to dozens of experiments. The repository is public, though, so that needs your go-ahead.
3. **The BioSim Java build would have to be rebuilt** from the BioSim source, as the E-051 notebooks did, unless a copy turns up.
