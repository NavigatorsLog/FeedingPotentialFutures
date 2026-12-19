# E-453 amendment A1 (disclosed, after the first run)
AI safety gate not yet passed; human review required (DR-25).

The first run (results kept as results_E453_original_run.json) FAILED three checks. All three were faults in how I coded the checks, not in the model:
- **C1:** the shortfall series ran for 600 days, so the one-unit-out case (892 days in E-220) could never run out inside it and returned "never". Fix: the C1 check alone uses a 1,000-day series. No R result uses more than 544 days.
- **C2 and D1:** I tested a floating-point sum for exactly zero; it came to 1.1e-12 kg. Fix: pass if under 1e-6 kg.

No input, rule, threshold or R calculation is changed. The original FAIL stays on record.
