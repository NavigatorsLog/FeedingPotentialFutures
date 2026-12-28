# E-472: does the rebuilt BioSim life-support simulator give the recorded results? (OI-563, DR-192)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Plain-language summary

- **Yes.** The simulator lost in the workspace reset was rebuilt from public source plus this project's own patches. It gives the recorded results: 10 of 10 outcomes match.
- **Anyone can now rebuild it.** build_biosim.sh does it in one step. The script was run once from scratch and worked.
- **One earlier verdict looks shakier.** E-289 failed the "plant when the crew arrives" plan because one of 15 crew died in one of three runs. In three new runs nobody died. Taken together that is one death in six runs, so that failure rests on a rare random event.

## Results

Test case E-289: three runs each with crops planted 132 days before the crew (D2) and on arrival (D1).

| Outcome | D2 recorded | D2 rerun | D1 recorded | D1 rerun |
|---|---|---|---|---|
| Grown share of calories, whole mission | 57 to 60% | 56 to 57% | 43 to 47% | 43 to 46% |
| Calories eaten per person-day | 3,134 | 3,134 | 3,061 to 3,134 | 3,134 |
| Lowest drinking water (kg) | 6,032 to 10,698 | 4,414 to 5,943 | 6,412 to 9,972 | 6,113 to 9,972 |
| Harvest by mission day 200 (kg) | 27,059 to 29,474 | 26,344 to 27,063 | 11,724 to 12,053 | 11,987 to 12,035 |
| Grown food in store at arrival (kg) | 613 to 660 | 660 | 0 | 0 |
| **Verdict** | **PASS** | **PASS** | FAIL (one death) | PASS (no deaths) |

- **Rule (fixed before the runs):** D2's verdict the same, and at least 9 of 10 outcomes inside the recorded spread widened by itself. **Met: 10 of 10.**
- **Decoy:** a run with the wrong food setting gave 3,617 calories instead of 3,134 and was caught.
- **Prediction** (pass): right.

## Read this before leaning on it

- **The water result is a loose match.** All three D2 reruns had less water left at the lowest point than any recorded run. They pass because the recorded runs already spread widely. Three runs per arm is too few to say whether that is chance.
- **D1 needs more runs, not a new verdict.** Its recorded FAIL stays in the record. Logged as OI-564.
- The jar's fingerprint can't match the old one, because build dates are stored inside.
- Only the newest build (fix10) was tested against results. Older builds (fix3 to fix9) come from the same patches but were not rerun.
- Same code and same settings, so this is one look at maturity 1. It shows the tool is restored, not that BioSim is right about a real greenhouse.

## What changed along the way

- **Amendment A1:** the first start stopped after 24 simulated hours, because the harvest-counter patch was missing. No outcome had been produced.
- **Amendment A2:** E-289's own summary step needs a server log that was never archived, so the comparison reads the six run files directly. Written before any outcome was read.

## What this unlocks [CL]

About 30 experiments since E-265 use this simulator (E-470's scan). They are no longer blocked for lack of it.
