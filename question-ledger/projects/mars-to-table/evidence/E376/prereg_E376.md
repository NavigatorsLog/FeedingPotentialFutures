# E-376 preregistration: older models moved from the pre-DR-46 room to the current room (OI-517)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher, 18:47: "Proceed with recommendations. Moon heater - options are nice." (DR-119). Recommendation 1 was OI-517.

## Plain-language summary
- **The problem.** Six older scripts still read sizing_e059, the early room (radius 4.2 m, 15.5 m long, about 1,013 m3). The current room is 3.85 m by 13.67 m, about 743 m3 (DR-88). E-375 showed this can matter: the heater needed a fifth less gas on the real room.
- **What this run does.** I re-run each script unchanged with only the room geometry file swapped for the current one, check every rule, and report every drawn value that moves. Then I redraw whatever changes (DR-116).
- **What is excluded.** E-105 is the derivation of the DR-46 room from the old one, so it reads the old file on purpose; it is out of scope.

## Instrument (fixed now)
- **Scripts, unchanged:**
  - E060/e060_checks.py (58f938d5491890a3);
  - E061/e061_options.py (40bcc31321338375);
  - E062/e062_calc.py (c3eb31f78e657b1e);
  - E068/e068_egress.py (2cc65c5c5619e086);
  - E068/e068_freeze.py (a3a87cf074506fc9);
  - E071/e071_safety.py (e7bd9a34ec739cf7).
- **Sandbox.** The same relative folders hold only the files the scripts read. Every copy of sizing_e059.json is replaced by E071/sizing_dr88.json; its keys are a superset of the old file's, checked for every section. Nothing else changes: the plan inputs (E-048, E-049, E-057, E-058, E-064, sources files) stay as each script used them, so this leg isolates the geometry. E-068 egress reads this leg's own E-061 output, as it read E-061's.
- **Control.** The same sandbox with the original geometry must reproduce each published output exactly: e060_out, e061_out, e062_out, e068_egress_out, e068_freeze_out and e071_safety_out.
- **Runs** use the same arguments as published, which the control establishes.

## Rules (DR-117 template, written before any run)
- **Calibration, judged on the control only:**
  - E-068 egress matches_E061 (compares with E-061's old-room routes);
  - E-068 freeze controls.K3_ok (reproduces E-064's tray-water bridge for the old room).
- **Excluded as records, not rules:** the predictions.* booleans, which score each experiment's original predictions, and E-061's "control" flag, which reports the run mode.
- **Must keep their outcome:** every other boolean. That covers:
  - E-060 power checks;
  - E-061 options passes and routes;
  - E-062 partA and partB rules;
  - E-068 egress route limits;
  - E-068 freeze PASS, achievable and K2_fails;
  - E-071 R_A PASS, control_25min_below_1_5 and R_B PASS_4h.
  - Also every chosen option: E-061 cheapest_passing and E-071 R_A adopted.
- **Decision rule.** No passing must-keep rule may fail; any failing rule that passes is reported. If that holds, OI-517's re-run is done. Drawn values that change are then redrawn: the D-700 egress table (E-068 egress), and any sheet text that carries an old-room figure from these runs, traced and listed in the report.
- **If a passing rule fails,** it is reported, and the affected sheet is marked rather than silently redrawn.

## Predictions
1. No must-keep rule changes outcome.
2. Egress paths shorten a little (shorter rooms) and the times change by under 2%.
3. Freeze hold times rise (less shell per unit of water and air).
4. E-062's rules are unchanged; only its air-change rates rise (smaller volume).
