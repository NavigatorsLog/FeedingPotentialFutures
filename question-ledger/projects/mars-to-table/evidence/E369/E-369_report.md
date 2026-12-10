# E-369: harvest cells, trays and elevators re-run on the bigger crop plan (HOLD 156): one favourable rule flip, hold stays open by the frozen rule

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **The harvest design holds up on the bigger crop plan.** I re-ran the four harvest experiments (E-132, E-134, E-141 and E-143), using the scripts unchanged and swapping in only the bigger plan's crops and the longer rooms. Each first reproduced its original results exactly on the old inputs. On the bigger plan:
  - the robots do 3 to 9% more operations a day;
  - the upper tier gains 1% of space;
  - the harvest power load is unchanged;
  - the gantry rail clearance is unchanged;
  - room G3's planting changes (wheat in 7 blocks instead of 6, peanut in 1 instead of 2).
- **Nothing that passed now fails. But two checks moved the other way, from fail to pass.** The crew-time check (people's share of the harvest work at most 25% of a standard baseline) now passes for rooms G2 and G3: they go from 25.5% to 24.7%, because bigger crop areas raise the baseline. G1 and G4 still fail, as before.
- **My frozen rule said every check must keep its earlier outcome, so the hold stays open.** I wrote "keeps its outcome" when I meant "nothing gets worse". This is the second rule-writing slip today (after E-367), and I won't reinterpret the rule after seeing the result.
- **Your call (below).** I also propose a fix for future rules.

## What was frozen
- prereg_E369.md, frozen as 3ddd6e24 before any run.
- Every rule was classified (calibration check, or must keep its outcome) by reading the scripts before any bigger-plan run.
- The scripts were unchanged. E-134's script was fixed for serialization only, recorded with its new hash at the time, and that hash matches.
- **Controls:** all 6 result files were reproduced exactly from the original inputs.

## Results
- **Must-keep rules:** 47 checked; 45 unchanged. Two flipped, both favourable: E-132 R7 for G2 and G3, fail to pass.
- **Calibration checks** (E-141 control_K1, E-143 G1 centreline): pass on the control run. E-134's control is recorded as 1.0 (pass).

| | Earlier plan | Bigger plan |
|---|---|---|
| Crop area per room (G1 to G3; G4) | 82.7; 72.4 m² | 85.3; 78.8 m² |
| Robot operations per day (G1, G2, G3, G4) | 11.1, 14.4, 13.5, 12.2 | 11.4, 14.8, 14.0, 13.3 |
| People's share of harvest work vs BVAD (G1, G2, G3, G4) | 27.3, 25.5, 25.5, 29.1% | 26.4, 24.7, 24.7, 26.7% |
| G3 blocks: wheat; peanut | 6 (every 15.0 d); 2 (every 52 d) | 7 (every 12.9 d); 1 (every 104 d) |
| Work-area zone | 10.68 m² | 10.78 m² |
| Harvest power, avg; peak | 2.6 to 7.72 kW; 10 kW | unchanged |
| Rail clearance | | unchanged |

**Predictions:**
1. Wrong: two rules changed.
2. Upper tier about +1%: held.
3. Harvest load: held.
4. Rail clearance: held.

**Disclosed:** E-134's hole-time inputs (E-084 and E-128's DR-46 vessel run) are still the earlier room size, about 1% smaller. They were not swapped, as the plan said.

## Decision for Christopher
1. **Accept the harvest re-size now.** The two flips are improvements, and nothing got worse. HOLD 156 is resolved, the harvest sheets are redrawn (DR-116), and the combined water and harvest run goes ahead under the rule frozen this morning. For all future plans [CL], the rule template becomes "no passing rule may fail; any failing rule that passes is reported", fixed before any data.
2. **Keep the hold open.** Re-state the rule correctly in advance for a fresh experiment. But the scripts are deterministic, so a re-run would give the same numbers and test nothing new. That makes this option mostly a formality.

My recommendation is option 1. It's the honest reading of what the results show, and the slip is recorded here either way.

## Also recorded
E-131, E-139 and E-140 (adoption and partner studies) still read the earlier room length. They get an open item (OI-514).

## Correction (E-370)
E-369 swapped only the shared input files. E-143 also had two earlier-plan values typed into its own inputs: the crop area (320.4 m²) and the rail length (3.11 m). E-370 corrected both. No E-143 rule changed outcome, and the gantry mass is unchanged to the kg. This report's E-143 conclusions stand, now on the corrected inputs. Christopher chose option 1 (DR-117, 14:59).
