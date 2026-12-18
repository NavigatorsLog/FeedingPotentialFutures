# E-421 preregistration: can the plant-care crew-time gap be closed, and by what? (OI-543, DR-151)

AI safety gate not yet passed; human review required (DR-25). Frozen before the run; hash in FROZEN_E421.txt. [CL] marks Claude's choices.

## Starting point (the consolidated model, M0)
- The E-408 lines after its three automations (A1 camera review, A2 salt dissolver, A3 straw cutter).
- Minus every line the harvest cell already does (each crop's harvest, inedible-residue and sowing lines; E-132, D-410).
- Plus robot-cell watching and upkeep w per room per day (E-132: 0.4 / 0.75 / 1.5 h) x 4 rooms x 7.
- **C1 control:** the central total must reproduce E-408's post hoc cell case, 60.5 h a week (with w = 0.75 in every case, as E-408 did).
- The run then uses w at E-132's own low / central / high.

## Allowance
- 47.4 h a week nominal: 90 h, minus cooking 32.81, minus processing at the P10 plan (E-407).
- 9.0 h conservative (E-407).

## Levers (fixed now, each with its evidence status)
| Lever | What it does | Status |
|---|---|---|
| L1 | Small changes that survive the cell: sweet potato tips (S2), pepper unpruned (S4), sweet potato stuck straight into the tray (S5). Each is applied only to lines the cell does not already do. Seed mats (S1) and kale single harvest (S3) act on sowing and harvest, which the cell does, so they are re-scored on that basis. | Needs TP-31 and TP-32 to pass |
| L2 | Robot watching measured (TP-30). Reported as the break-even w* at which the total meets 47.4 h, with all else central. | Needs TP-30 |
| L3 | Camera review scaled by rooms (4x EDEN) instead of the geometric mean of rooms and area (10.7x) [CL], as automated image flagging would allow. | A model change; needs evidence |
| L4 | Automation upkeep factor at E-016's low (1.0) instead of central (1.25). | A model change; needs evidence |
| L6 | Whole-budget view: how much cooking time would have to drop for plant care to fit inside the 90 h. | Outside plant care; galley |

The cleaning overlap from E-409 is checked by reading what each line covers, not by a lever:
- E-407's cleaning line is EDEN greenhouse cleaning scaled by area;
- E-132's is cleaning the cell.

## Decision rule (fixed now)
- **CLOSABLE BY TESTS:** M0 central with L1 all passing and w at E-132's low (0.4) is 47.4 h or less. The gap can close if the planned tests go well.
- **NOT CLOSABLE BY TESTS:**
  - report the smallest set of model levers (L3, L4) and the L6 cooking cut needed on top of L1 and w = 0.4;
  - report the break-even w*;
  - this becomes a decision for Christopher: change the model on evidence, move time from the galley, or record a REQ-007 shortfall (E-407 option D).
- **Also reported:**
  - the conservative-allowance view;
  - every combination's low / central / high.

## Report
Whichever way it lands. Maturity 1.
