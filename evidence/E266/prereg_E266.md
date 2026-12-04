# E-266 preregistration: fix BioSim's exp function and rerun the full stay (m2t_biosim v0.4.0, BioSim + exp fix)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## What development found (dev_log_E266.md; not evidence)
- **The exp bug.** BioSim's `MathUtils.exp(a)` returns `Math.abs(a)`, not e^a. It has been unchanged since 2008, and its only caller is the crops' saturated vapour pressure.
  - At 23 degC the crops therefore think air saturates at 0.93 kPa, not about 2.81 kPa.
  - The growth-room vapour reached 0.93 kPa within about 4 days, the deficit went to zero, and transpiration stopped. That matches E-265: 4.4 L in 120 days, all in days 1 to 2.
- **High CO2 (separate).** Growth-room CO2 seen by the crops was 14,000 to 26,000 umol/mol in development runs, far above the range crop models of this type (the energy-cascade family) are usually fitted to, roughly 330 to 1,300.
  - Potato wet biomass reached about 2,400 kg on about 11 m2 by day 20.
  - **Not changed here.** This experiment changes one thing only (the exp fix). CO2 is reported and is the next test.

## The change
- **The fix.** biosim_expfix.patch, one line: `return (float) Math.exp(a);`.
- **Everything else unchanged.**
  - Config v0.4.0 frozen in E-264 (99148a19), including the 16,996 L shelf allowance.
  - E-265/E-266 read-only counters, now including standing plant water, conductance, vapour pressures and CO2 seen by the plant.

## Pass rule: nominal B0, full 513.75 days, all must hold
1. **R1** All 15 crew alive at the end.
2. **R2** Grown food rises, then falls on some day (eaten).
3. **R3'** Habitat O2 16 to 23 kPa on every hour with any crew alive.
   - Changed from E-264's whole-stay R3, because O2 piles up after deaths. That change is declared here, before the run.
   - The whole-stay figure is still reported.
4. **R4** Potable water never zero.
5. **R5** Habitat CO2 at most 1.0 kPa on every hour with any crew alive.

## Mechanism test (reported separately from the verdict)
**T1 CONFIRMED** if both hold:
- days 0 to 120 transpiration is at least 440 L (100 times E-265's 4.4 L);
- the growth-room dehumidifier returns at least 50% of the transpired litres to the dirty-water store over the same days.

## Controls
- **C1:** the same counters without the exp fix must still lose a crew member before day 200 (as E-264 and E-265).
- **D2 decoy:** exp fix with crop power off. Days 0 to 120 transpiration must be under 5% of B0's.
- **K1, the new counters change nothing:** 3 full-stay runs unmodified BioSim vs 3 with the counters (no exp fix). Same tolerance as E-265: mean first-death day within 2 days; potable at days 30, 60 and 90 within the larger of 2% and the unmodified range.

## Reported either way
- Transpiration by crop.
- Standing plant water.
- Growth-room CO2 and humidity.
- Shelf water.
- Crew calories per person-day.
- Grown share of food eaten.
- First death day and cause.
