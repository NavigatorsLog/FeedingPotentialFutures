# E-468 preregistration (DR-186): zero-cost first steps for the plant-care gap
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any data.

- **What E-468 produces:** two test plans, frozen with their logs and schedules before any data exist:
  - TP-39, a home galley saving trial (OI-543 option C, E-459 L1, with an optional L3 arm);
  - TP-40, a home pilot of TP-38's garden-assistant method (OI-543 option E, E-449).
- **The instruments:** the two plans, their decision rules and the logs (TP-39_log.csv, TP-40_log.csv), with schedules drawn from seed 468.
- **Desk arithmetic (run_E468.py):** the family-style share f that would close the 0.83 to 1.24 h gap on its own is gap divided by the 1.43 to 1.47 h base.
- **Control C1:** the schedules are balanced: 8 menus, each served once each way, and 10 H and 10 A days.
- **Prediction P1:** family-style alone closes the gap only if f is above 0.5. E-459 assumed 0.5 to 1.0, so the trial must land in the upper half of that range for family-style alone to be enough.
- **No data exist when this is frozen.** Results are reported whichever way they land, under each plan's own rule.
