# Workforce Walkthrough, phase 3 rerun under protocol v2 (E-354) (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Scored against PROTOCOL_v2.md (hash 67a90048), frozen before the control list was drawn and before any new text. Control list sealed before writing (hash 91ff068f). Claude's choices marked [CL].

## Plain-language summary
The four new pieces (a month of upkeep, the first year, a decision after a failed test, and a power cut on a hot day) found 22 needs. The blind reviewer confirmed 18 as things the record says nothing about, and none as made up. But the walkthrough still missed most of the known gaps it was tested against: 1 found, 5 found in part, 4 missed, out of 10 drawn fairly this time. Under the bar fixed in advance, that fails again, so the method pauses a second time for Christopher.

## Numbers
| Measure | Result | Bar (unchanged) | Pass? |
|---|---|---|---|
| New pieces | 4 | | |
| New needs | 22 (7 hand-offs) | | |
| Confirmed new gaps | 18, or 4.5 per piece | at least 1 per piece | yes |
| Already covered | 4 (OI-286 twice, OI-273, OI-288) | | |
| Invention leaks surviving review | 0 (1 citation and 1 out-of-record remark fixed before review) | none | yes |
| Known-gap recall (all 92 phase 3 needs) | 1 of 10 matched (OI-83); 5 partial | at least 50% | **no** |

**Decision: paused again** (PROTOCOL_v2: a second failure on the same phase is a reason to consider stopping).

## How sensitive is the recall score to counting partials? [CL, reported, not used to decide]
Matches only: 10%. Partials as half: 35%. Partials as full: 60%. The rule as applied in E-353 counted matches only; the same is done here. How partials count was not written into the protocol, which is a gap in the protocol itself.

## What the misses have in common
The four misses and the missing halves of the partials are engineering analysis: chamber structure (OI-203), hatch details (OI-113), fluid sizing (OI-290), electrical transients and battery derating (OI-302), installation sequence (OI-305), the trace-gas balance (OI-312). The walkthrough finds the working face of a gap (who does it, who is told, what is logged), not the calculation behind it. One drawn item (OI-331, working without Earth communication) does not apply at an Earth twin; the screener let it through.

## What it found that the record lacks (18 confirmed)
A maintenance plan; when grow lights are replaced and whether that changes a test; spares with stock levels; whether pump service is allowed mid-test; generator exercise runs; who orders spares; a deferred-maintenance list; a maintenance log; staff cover and scorer replacement; funding; whether a running test restarts when the design revision changes; whether other tests pause after a failure; whether a marginal pass needs a second run; which interruptions void a sealed window; whether the TP-12 fume hood is on backup power; an incident lead and call list; an alarm that reaches every room; a load-shedding order.

## Disclosed bias
The writer knew from E-353 that upkeep and program decisions had been missed; the C1 horizon pieces were designed around that. OI-288 and OI-392 were excluded from the new pool; the program-decision piece re-found OI-288 (now scored as "covered", not as recall).

## Not done
The 18 new gaps stay in quarantine; with the method paused, promotion waits for Christopher.

## Correction (E-356, 2026-12-09)
The gate reviewers for this run were not given the drawing sheets. A re-check with the drawings (regate_with_drawings.json) found some gaps counted here as "not covered" are partly or fully answered. Corrected counts and the struck open items are in stage24/RESULTS_v4.md. The figures above are left as first reported.
