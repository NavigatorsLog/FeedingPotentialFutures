# E-439: T0 test plan schedule check (TP-36)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-164. Christopher, 2026-12-18 18:03: "Split"

**Instrument:** prereg_E439.md, inputs_E439.json and run_E439.py, frozen in FROZEN_E439.txt before running. DR-136 inputs rule: PASS.

## Results
- **R1 PASS:** at both the fast and slow ends, the split-layout schedule gives 2 speed-cycled generations, 1 full-maturity harvest and 4 lettuce harvests. That matches E-438.
- **R2:** there are 11 crew touch days (0, 28, 46, 48, 56, 79, 84, 92, 96, 99, 112). Under alternating 28-day stays and 28-day gaps, 7 fall in gaps (28, 46, 48, 84, 92, 96, 99).
  - Day 28 sits on the boundary.
  - The prereg's wording "repeat every 28 days with 28-day stays" was read as alternating stay and gap. This reading is disclosed.
- **R3:** with the 4-week harvest variant, 2 generations still fit.
- **Control:** the full-maturity timing alone gives 1 generation, matching E-438 L1. PASS.

## Meaning
The split plan delivers what it promises inside a 135-day run. Most crew actions, though, fall outside a part-time crew's stay. T0 needs either continuous presence (NASA Phase 3) or automated sowing and harvest. Maturity is 1.
