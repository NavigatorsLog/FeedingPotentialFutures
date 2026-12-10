# E-368: emergency heat sink TCS-EM on the bigger crop plan (OI-508); drawing revision Rev EU, under DR-116

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
- **DR-116 is recorded in your words:** wait on the water until the harvest is re-sized; redo drawings whenever results require it. The rule for that combined water and harvest run is frozen now, before any of its data exists.
- **Under that rule, the emergency cooling loop (D-330) is now redone on the bigger crop plan.** The heat it must carry rises from 50.35 to 50.43 kW. The radiator, pumps, exchanger and pipes don't change, and the radiator's upper mass rises by 0.01 t. D-330 and D-331 are redrawn. All four predictions held.
- **I made a mistake first and caught it.** My plan replaced the wrong inputs, ones that don't feed the heat at all, so the first run changed nothing by construction. I voided it, amended the plan in the open, and re-ran with the right input.
- **The sheet check found two more gaps:** the emergency loops' pressures and relief settings (OI-512), and the inside loop's volume and filling (OI-513).
- **DR-114 and DR-115 are still provisional.** Your reply didn't address them.

## What was frozen
- prereg_E368.md, frozen as 16d1d6ec before the run.
- Amendment A1, written after the void first run and before the corrected one.
- E-173's script unchanged, run in a sandbox copy of its folders.
- **Control:** the sandbox reproduced E-173's results exactly.
- DR-116's rule for the combined water and harvest run: evidence/E367/rule_for_combined_run.md, frozen before any of that data exists.

## Results

| | Earlier plan | Bigger plan |
|---|---|---|
| Residual heat after shedding plus commons (E-064 basis) | 47.48 kW | 47.56 kW |
| TCS-EM survival heat (E-173) | 50.35 kW | 50.43 kW |
| Over the E-064 basis | 6.0% | 6.2% |
| Radiator area, one face | 142 to 312 m² | 142 to 312 m² |
| Radiator mass | 1.99 to 4.36 t | 1.99 to 4.37 t |
| Outside loop pump at full duty (D-331) | 1.26 kW | 1.27 kW |
| Pump, exchanger and pipe selections | | unchanged |

Predictions, all held:
1. Heat about 50.44 kW: 50.43.
2. Area and mass change under 1%.
3. No selection changes.
4. 14-sol duty and the 30 °C room limit unchanged.

The void first run is kept, labelled void.

## Rev EU
- **D-330:**
  - the residual heat per room (6.1, 5.6, 15.0, 15.8 kW) and the commons (5.00 kW) are on the bigger plan;
  - the sizing load comes from the new run;
  - sources and notes updated.
- **D-331:** outside pump power 1.27 kW.
- **D-001 and D-006:** index and history.
- **D-205:** draws from the same results, but its values are unchanged at its rounding.
- **Checks:**
  - a Rev ET rebuild reproduced every sheet;
  - D1 to D20 pass;
  - the site's D-330 explanation ("about 50 kW") still holds.
- **Answers:** two cite D-001's revision index; both were re-recorded unchanged. P281 was accepted, with both reviewers agreeing on every item and catching the decoys. The reopen queue holds only Q-2105, which waits for the OI-511 sweep.

## Deep sheet check (runbook v4): D-330, D-331
- 10 needs. The judges agreed on 9. Nothing was flagged as invented.
- Promoted (both judges):
  - OI-512: design pressures, relief set points and discharge, and proof and leak-test pressures for the inside glycol loop and the outside HFE loop (D-330 and D-331);
  - OI-513: the inside loop and TK-EM-01 volumes, and how the loop is filled, vented and topped up.
- Split, kept in quarantine: how the loss of one of the two running pumps is detected.
