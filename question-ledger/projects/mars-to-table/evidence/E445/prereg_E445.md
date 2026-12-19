# E-445: autonomy ladder and the reserve-retirement rule (DR-168, OI-554)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

This file is fixed **before any autonomy run exists**, so the bar for dropping the Mars reserve cannot be moved once results come in.

## Reserve-retirement rule (fixed now)
A Mars crew flight may leave the collapse reserve behind only if **all** of these hold:
1. **Two independent long runs.** The farm design being flown (same rooms, crops, controls and software version) has completed at least two independent uncrewed runs of at least 289 days each [CL: maturity gate, two independent looks].
   - One run is on the Earth twin. The other is in space (Moon) or a second Earth-twin unit built separately [CL].
2. **No hands needed in either run.** Neither run had a RED day that needed hands to recover. Every AMBER was cleared remotely. Data gaps longer than 24 h outside planned blackouts are counted and reported, and none longer than 21 days is allowed.
3. **Blackout survived.** Each run includes at least one planned blackout of at least 21 days (a Mars conjunction stand-in), with the farm still GREEN when the link returns.
4. **The flight farm is healthy.** The specific Mars farm was GREEN on every day of the 14 days before crew launch (E-440).
5. **Published either way.** The results of both runs are published whichever way they land, before the decision is taken.

Until all five are met, every Mars crew flight carries the reserve. Results stay reported with and without it (DR-166).

## Autonomy ladder (steps toward 289 days)
Each rung must be passed under rules 2 and 3, scaled to the rung length, before the next is attempted [CL]. The rungs roughly double from T0's 21-day target. They are checked by run_E445.py:
- **R0:** 21 d, the T0 design target.
- **R1:** 28 d, one Moon crew gap.
- **R2:** 56 d.
- **R3:** 135 d, one T0 run length.
- **R4:** 289 d, the Mars target.

**Check (control):** the ladder must start at or below T0's target, end at or above 289 d, never more than about double from one rung to the next (at most 2.2x), and each rung of 28 d or more must cover at least one 21-day blackout.
