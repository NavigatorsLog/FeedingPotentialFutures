# E-286 report: planting on arrival has about 7% intake headroom, and the margin arithmetic predicted it to within 2 kg

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04. Preregistration prereg_E286.md (ca309c82), frozen before the runs together with the runner, jar, model and parameters (FROZEN_HASHES_E286.txt).

**Verdict:**
- **Margin model SUPPORTED:** P1 and P2 both hold.
- **Arms:** M PASS (all six rules, three runs). H FAIL (R1 in two of three runs, as predicted).
- **T16 FALSE in one run:** an arm H crew survived while eating below need.

## In plain words
- **The question.** In E-285, planting on arrival kept everyone alive at the design's planned 3,134 kcal per person per day, but with little Earth food left over. From that leftover I predicted the crew could afford about 3,362 kcal before running out: they should live at 3,300 and not all live at BioSim's 3,617.
- **At 3,300 kcal, all 15 lived in all three runs.** Earth food left at the end was 146, 144 and 322 kg. I had predicted about 145 kg for the worst case.
- **At 3,617 kcal the Earth food ran out on day 450 to 467.**
  - Two runs lost crew: 8 and 12 alive at the end, first deaths on days 499 and 502.
  - The third run kept all 15 alive by eating less than needed for the last seven weeks (an average of 3,440 kcal over the stay).
- **The planting-on-arrival plan has roughly 7% intake headroom** over the design's planned diet. Pre-planting has more: it survives at 3,617 with two to four weeks of food left (E-285).

## Results
| Arm | Intake need | Alive at day 514 | First death | Earth food gone | Earth food left | Crop share, whole stay |
|---|---|---|---|---|---|---|
| M r1 / r2 / r3 | 3,300 | 15 / 15 / 15 | none | not gone | 146 / 144 / 322 kg | 40.2 / 40.1 / 42.4% |
| H r1 / r2 / r3 | 3,617 | 8 / 15 / 12 | day 499 / none / day 502 | day 450 / 467 / 467 | 0 | 39.4 / 40.8 / 40.7% |
| E-285 D1 (control) | 3,134 | 15 / 15 / 15 | none | not gone | 533 to 697 kg | 42.3 to 44.5% |

- **Intake check (T16):** M ate exactly 3,300. H r2 averaged 3,440 against a need of 3,617, so T16 is FALSE: that crew survived underfed. BioSim lets crew run a calorie deficit for some weeks before anyone dies.
- **Rules:** water, oxygen and CO2 stayed within the rules in every run (R2 to R6 pass in all six).

## Process note
- **The runner's parent process was stopped partway through** (the session paused), after four of six runs had finished.
- **The missing runs, M r2 and M r3,** were rerun with the same frozen script in its worker mode.
- **The analysis section was copied verbatim** into analyse_e286.py and run. No rule, input or code path changed.

## What this means
- **For the deliverable.** The design's planting-on-arrival plan works at the planned diet but has thin headroom: about 230 kcal per person per day, or about 7%. A crew that needs BioSim's figure would run short in the last two months. Pre-planting (DR-93) roughly triples the margin.
- **For the method.** A number predicted in advance from one run's leftovers matched the next experiment within 2 kg. That is good evidence the model's food accounting is now internally consistent.

## Also in this folder
- **BioSim_issue_drafts_2026-12-04.md:** five short issue drafts for you to post if you choose. I could not check the repository's issue list from my workspace.

## Files
- prereg_E286.md, FROZEN_HASHES_E286.txt, run_e286.py, analyse_e286.py, server.py, pkg/, dev_log_E286.md, results_E286.json, run_{H,M}_r1..3.json, trace_E286_*.json, server logs, BioSim_issue_drafts_2026-12-04.md.
