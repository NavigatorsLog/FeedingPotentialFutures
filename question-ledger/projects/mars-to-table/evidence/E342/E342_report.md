# E-342 report: MDP-01 re-totalled with the E-177 commons feeder (OI-439)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- D-205 printed a main board load that counted the commons feeder at its old value, under a commons row at the newer, higher value. The sheet disagreed with itself by about 2.3 kW.
- **Re-totalled with the newer value, the main board is 357.0 kW and 2,349 A on the bigger crop plan.**
- The existing 4,000 A main breaker still holds; it needs 3,314 A.
- The main cable stays 16 x 500 kcmil, and nothing else changes.
- Rev EN prints the new figures.

## Method and controls
- **Rule, fixed before running:** E-150's total, minus its commons term, plus E-177's E-C1-01 load. Current is computed at V_min, and the breaker is chosen by E-150's own function.
- **The main cable:** E-151 layout C, unchanged, rerun at the new load.

| Check | v1 | v2 (post hoc, unrounded) |
|---|---|---|
| Identity: rule with E-150's own commons term reproduces E-150 | **FAIL on the bigger plan by 1 A** (it started from the rounded 354.7 kW); PASS on the earlier plan | PASS on both plans |
| E-150 rerun matches its published output | | PASS on both plans |
| E-151 at the old load reproduces E-340's as-drawn result | PASS | |
| Decoy: +400 kW changes the breaker answer | PASS (no standard rating fits) | PASS |

## Results
| | Earlier plan | Bigger plan |
|---|---|---|
| E-150 main bus (published) | 337.0 kW, 2,217 A | 354.7 kW, 2,333 A |
| Re-totalled with E-177 commons | 339.3 kW, 2,232 A | **357.0 kW, 2,349 A** |
| Needed rating / breaker | 3,150 / 4,000 A | 3,314 / 4,000 A |

- **Main cable:** 16 x 500 kcmil, voltage drop 0.124 to 0.125%.
- **Other runs:** no other run changed; worst path 1.94% and aluminium 1,227.7 kg are unchanged.

## Drawings: Rev EN
- **D-205:** buses and totals, the main run row and the main cable note.
- **D-001 and D-006:** revision entries.
- **Checks:** D1 to D20 PASS, frame check 0, and every other sheet's text identical to Rev EM.
- **Kept, named:** D-205's C1 panel converter (15.3 kW) stays under HOLD 155 with the other panel converters.

## Maturity
One look (maturity 1). This is a desk result.
