# E-378 preregistration: escape-set margins on the current room's longest escape route (closing OI-517)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher, 19:17: "Proceed", answering "work through the six queued answers and then close OI-517?".

## Plain-language summary
E-071 (escape respirators and air sets) and E-073 (escape gas) measure each set's duration against the longest escape route. Both used E-068's old-room figure, 24.0 min. On the current room the route is 23.7 min (E-376). I re-run both with that one number changed, check every rule, and redraw the ratios on D-610 and D-700.

## Instrument (fixed now)
- **E-073:** e073_escape_gas.py (366e5770e8d8e794, matches its frozen hash).
  - The literal "ROUTE, RATED_FLOW, ATM = 80.0, 24.0, 40.0, 101.325" is changed only at ROUTE, by one counted replacement, to round(E-376 G longest_conservative_min_of_shortest, 1).
  - Both hashes are recorded.
- **E-071:** e071_safety.py (e7bd9a34ec739cf7), unchanged.
  - It runs in E-376's current-room sandbox (G), with sources_e071.json route_min set to the same value.
- **Controls:**
  - E-073 unchanged must reproduce e073_escape_gas_out.json exactly;
  - E-071 in E-376's G sandbox with route_min 24.0 must reproduce E-376's G output exactly.

## Rules (DR-117 template, written before any run)
- **Must keep their outcome:**
  - E-073: every meets_R_A and control_air_fails_pio2;
  - E-071: R_A PASS, R_A adopted, control_25min_below_1_5 and R_B PASS_4h.
- **Decision rule.** No passing rule may fail; any failing rule that passes is reported.
- **If that holds:**
  - D-610 and D-700's set ratios are drawn from these outputs;
  - OI-517 is closed (every old-room figure re-run);
  - drawn sheets differing from Rev FA are a subset of D-001, D-003 to D-006, D-610 and D-700.

## Predictions
1. No rule changes outcome. The 40% O2 45 min set stays below 1.5 in case B (1.43 becomes about 1.45).
2. Every ratio rises by about 1.3% (24.0 / 23.7).
