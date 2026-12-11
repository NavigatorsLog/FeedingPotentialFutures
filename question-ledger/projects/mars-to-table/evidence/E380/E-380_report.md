# E-380: both essential-bus sources lost together (OI-128, DR-120)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The question:** if the main bus (MDP-01) and the habitat backup (BKP-HAB) go down at the same moment, can the two ride-through batteries keep the growth modules alive? "Alive" means the cooling, a fan, the controller, the heater and the nutrient pump all keep running.
- **Yes, for longer than they were sized for.** Each battery was sized to carry everything for 1 hour on its own (DR-60). With both working, they last about **2.9 hours** in the worst case, and about 3.9 hours at the lighter survival load.
- **One battery alone lasts about 1.4 hours.** If either battery empties first, the other bus still keeps every module's survival functions running.
- **After the batteries run out**, a Mars module stays above 5 degC for about 5.6 to 6.7 more hours on its insulation. So on Mars, power has to come back within about **8.5 hours** of the loss, or the crops start to freeze. On the Moon the insulation buys about 105 hours more.
- **The open question:** nothing in the record says how fast either source can be restored after a fault that takes out both. That is the number that decides whether 8.5 hours is enough. I opened **OI-519** for it. OI-128 stays open.

## Instrument (frozen before running; FROZEN_E380.txt)
- **Topology:** E-065's bus model (`e065_power.py`), unchanged, as built (split supply, T-P). Only its function definitions are loaded. One rule is wrapped, not edited: a bus also stays live while its own ride-through battery holds energy.
- **Energy:** each source is named in inputs_E380.json.
  - Ten strings, 105.6 kWh nameplate per unit (E-348).
  - 60.8% usable at end of life (E-154 and E-161).
  - Pre-shed load 156.4 kW for 1 to 60 s (E-344 and E-154).
  - Survival load 32 to 43 kW (C-253).
  - Bay heater 281 W on Mars and 18 W on the Moon (E-348).
- **Even split between the two units:** this is the conservative bound. If one unit empties first, its bus's paired loads stop and the total load falls.

## Decision rule (fixed first) and result
| Rule | Result |
|---|---|
| R1a: with both batteries, every module passes | PASS (G1 to G4) |
| R1b: with either battery alone, every module passes | PASS |
| R1c: worst bracket at least 1.0 h (DR-60) | PASS: 2.89 h |
| **R1** | **PASS** |

| Case | Load kW | Both units h | One unit h | Loss to freezing h |
|---|---|---|---|---|
| Mars, worst (43 kW, 60 s) | 43.56 | 2.89 | 1.41 | 8.5 to 9.6 |
| Mars, low (32 kW, 1 s) | 32.56 | 3.94 | 1.97 | 9.5 to 10.6 |
| Moon, worst | 43.04 | 2.92 | 1.43 | 108 to 319 |
| Moon, low | 32.04 | 4.01 | 2.00 | 109 to 320 |

**R4 (restore time): UNKNOWN.** No record gives it.

## Controls
| Control | Required | Result |
|---|---|---|
| C1: dual loss with no batteries | every module fails | G1 to G4 all fail |
| C2: E-065 rerun unchanged | reproduces its output exactly | identical |
| C3: hand formula, worst Mars | within 0.5% | 2.888 h, agrees |
| C4 decoy: single-string unit (E-153) | must fail | 1,098 A per string (limit 119 A), 0.09 h; fails |

The prediction written in advance (R1 passes at about 2.9 h, R4 unknown) held.

## Limits
- **Survival load:** 32 to 43 kW comes from the earlier feasibility appendix (C-253, E-048). E-344 kept it unchanged for the bigger crop plan; it has not been re-derived.
- **Nutrient flow:** it stops when the batteries do. How long the crops tolerate that is not in the record. It may be shorter than the time to freezing, and OI-519 asks for it.
- **Crew life support:** it is not on these buses and was not assessed.
- **Scope:** a desk model, one look, maturity 1. The batteries are not tested hardware; the cell test procedure (TP-04) is still unrun.

## Ledger and drawings
- **Answers:** no answer changes.
  - Q-3187 stays as reviewed: a fault taking out both sources is still not ruled out.
  - Q-2470 says durations past 1 h "are not shown". A desk model now shows about 2.9 h. The No stands because nothing is tested, but its wording is a candidate for the next re-check.
- **Drawings:** no change is required. D-210's duty note (full load, then 1 h) is still true, so the drawings stay at Rev FB.
