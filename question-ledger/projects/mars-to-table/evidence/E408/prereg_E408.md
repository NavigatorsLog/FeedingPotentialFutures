# E-408 preregistration: automate the three largest plant-care lines, and screen small changes (DR-140, OI-543)

AI safety gate not yet passed; human review required (DR-25). Date 2026-12-16.

Decision DR-140 (Christopher): automate the three biggest jobs, and look for small changes, removals and additions that may cascade, remembering a cascade can go either way.

## Instrument
E-407's frozen task model (inputs read unchanged), plus inputs_E408.json. Frozen in FROZEN_E408.txt before running.

## Rules
- C1 control: E-407 central total reproduced (84.8 h a week).
- R1 automation only: daily check to camera and telemetry review plus one physical walk a week; nutrient stock to an automatic dissolver and injector; wheat straw to a tray-station cutter; then the upkeep factor on the maintenance subtotal. PASS if the central total is at or below the 47.4 h nominal allowance.
- R2 small-change screen with the rule in inputs (ADOPT, CHECK, REJECT); report each candidate's saving and knock-ons, positive and negative.
- R3 totals: automation + ADOPT; automation + ADOPT + CHECK (best case); each with the tray washer added (a missing task). Compare with 47.4 h (nominal) and 9.0 h (conservative).
- R4 decoy: S0 must be REJECTED.
Reported whichever way it lands. Maturity 1.
