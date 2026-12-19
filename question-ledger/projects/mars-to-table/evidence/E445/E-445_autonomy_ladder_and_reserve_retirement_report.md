# E-445: autonomy ladder and the reserve-retirement rule

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-168. Christopher, 2026-12-18 19:54: "Do both: carry the reserve on the first missions, and grow the farm's autonomy toward B over time. This is the most responsible choice."

**Instrument:** prereg_E445.md, inputs_E445.json and run_E445.py, frozen in FROZEN_E445.txt before the check. Amendment A1 is disclosed. DR-136 inputs rule: PASS.

## Plain-language summary
- **The bar for leaving the reserve behind is now fixed before any test runs,** so results can't move it. A Mars crew flies without the 0.50 t reserve only if all five hold:
  1. the exact farm design has run uncrewed for 289 days or more, twice and independently (one run on the Earth twin, the other in space or on a second, separately built twin);
  2. neither run needed hands to recover from a failure;
  3. each run rode out a 21-day blackout and was still GREEN afterwards;
  4. the flight farm itself was GREEN for the 14 days before launch;
  5. both runs were published whichever way they turned out.
- **Until then, every Mars crew carries the reserve.**
- **The path to 289 days is a ladder of runs,** each no more than about double the last: 21, 28, 56, 112, 135 and 289 days. Each run must pass before the next is tried.
- **My first ladder failed its own check.** It jumped from 56 to 135 days, 2.4 times. I added a 112-day rung, ran the check again and it passed. The failed version is kept on record.

## Ladder
| Rung | Length | Where it comes from |
|---|---|---|
| R0 | 21 d | T0's design target without Earth contact |
| R1 | 28 d | one Moon crew gap |
| R2 | 56 d | double |
| R2b | 112 d | double (amendment A1) |
| R3 | 135 d | one T0 run (APH length) |
| R4 | 289 d | Mars: 275 d transit plus 14 d GREEN |

**Check:**
- **Original ladder:** FAIL, because 56 to 135 d is 2.41x.
- **After A1:** PASS. Every step is at most 2.14x, the ladder starts at T0's target and ends at 289 d, and every rung of 28 d or more can hold a 21-day blackout.

## Limits
- The rule's thresholds are Claude's choice [CL]: two runs, no hands, 21-day blackout, and a second twin allowed in place of a space run. They are fixed now.
- No run is funded or approved.
- The 289 d target rests on E-444's transit taken from NASA's example mission. If our own trajectory differs, the target is recomputed under a new DR, never loosened quietly.
- Maturity 1.
