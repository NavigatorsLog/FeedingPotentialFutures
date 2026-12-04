# E-272 preregistration: a CO2 controller that holds the growth-room band, with replicate runs

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Proceed".

## Basis
- **E-269:** the hourly controller refilled only the start-of-hour shortfall below 1,200 umol/mol. Growth-room CO2 was in the 1,000 to 1,400 band only 33% of hours (as low as 574).
- **E-271:** same-build single runs differ by up to about two months in first death. Survival-day claims therefore need replicates.

## The change (one): controller v2 [CL]
- **The setting:** each hour, injector rate = shortfall below 1,200 umol/mol + last hour's net CO2 uptake (if positive), limited to 0 to 19.2 mol/h.
- **The measurement:** last hour's net uptake = CO2 at the start of last hour + CO2 injected last hour − CO2 now.
- **Everything else as E-271:** BioSim with all three fixes (fix3 jar), plus the dehumidifier setpoint; config v0.5.0 (655d5abe).

## Arms and replicates
- **A (control): controller v1** (E-269/E-271), 3 runs.
- **B: controller v2,** 3 runs.
- **Why three runs:** BioSim varies run to run (E-265 K1, E-271).
- **Setup:** runs go two at a time on separate local BioSim servers (127.0.0.1, computation only).

## Pass rule (verdict), on every B run
- R1 all 15 alive.
- R2 grown food rises, then falls.
- R3' O2 16 to 23 kPa while crew alive.
- R4 potable never zero.
- R5 CO2 at most 1.0 kPa while crew alive.

## Mechanism test T6 (reported separately)
- **CONFIRMED if,** in every B run, growth-room CO2 seen by the crops is within 1,000 to 1,400 umol/mol in at least 90% of hours, days 0 to 120.
- **Control:** every A run must be in band in under 50% of hours, reproducing E-269.

## Survival and food
- **Reported as mean and range per arm:** first death day, cause, grown share eaten.
- **A difference between arms is claimed only if the ranges do not overlap** [CL].
