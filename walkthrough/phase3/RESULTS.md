# Workforce Walkthrough, phase 3 result (E-353) (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Scored against the decision rule frozen in PROTOCOL.md section 8 (hash a037c97f) before any role-day was written. Claude's choices marked [CL].

## Plain-language summary
Twelve people's working days at the Earth twin turned up 70 needs. A blind reviewer, checking each one against the record, found 14 the record says nothing about and 51 it only half answers; 5 were already covered. No need was judged invented. But the walkthrough missed the gaps it was tested against: of 8 known open items drawn at random and sealed before writing, it found none outright and one in part. Under the rule fixed in advance, that pauses the method until Christopher decides.

## Numbers
| Measure | Result | Bar (frozen) | Pass? |
|---|---|---|---|
| Role-days written | 12 | | |
| Needs logged | 70 (29 hand-offs) | | |
| Confirmed new gaps (blind gate: not covered) | 14, or 1.17 per role-day | at least 1 per role-day | yes |
| Partly covered (gap in the missing part) | 51 | not scored by the rule | |
| Duplicates (already covered) | 5 (OI-266, OI-298, OI-310, OI-369, OI-421 and others) | | |
| Invention leaks surviving review | 0 (6 flags fixed before review) | none | yes |
| Known-gap recall | 0 of 8 matched; 1 partial (OI-266) | at least 50% | **no** |

**Decision: paused.** Christopher decides whether to change the method or stop (PROTOCOL 8).

## What the 14 confirmed gaps are
Residue feed before any crop exists; CO2 blanket supply; sample containers; who may change a filter mid-test; sample chain of custody; lab waste disposal; which bus feeds the chamber pumps; who controls chamber entry during electrical work; an electrical outage log; a tool store near the rooms with oxygen-rated tools kept apart; who collects harvest residue for TP-12; a daily cross-team hazard meeting; an incident and near-miss log that feeds design changes; an organization chart for the twin. They are working-level and interface gaps; most are the "who must be told before" kind Christopher asked about.

## Why recall failed, read both ways
- **Against the walkthrough:** the two real misses a twin worker would meet were OI-288 (stop, modify or abandon criteria for the program) and OI-392 (spares, replacement intervals, deferred maintenance). The walkthrough looked at one working day and did not look at upkeep over time or program-level stop rules.
- **Against the control [CL]:** the keyword pattern that drew the sealed list was too broad. Four of the eight (OI-236 concept-art suit errors, OI-283 source links, OI-415 website, OI-445 ledger re-reading) match words like "test" but are not things a person at the twin meets. That weakens the measure; it does not change the score. Re-drawing now, after seeing results, would be post hoc and is not done.
- Recall is not blind: Claude wrote the role-days having read the record (disclosed in PROTOCOL 8).

## What is not done
No need has been promoted to an open item. The gate allows promotion need by need, but with the method paused that waits for Christopher.

## Files
Role-days WW-D-001 to 012; needs.json; handoffs.json; gate_verdicts.json; recall_verdicts.json; known_gaps_SEALED.json (sha256 d3b418eb...).

## Correction (E-356, 2026-12-09)
The gate reviewers for this run were not given the drawing sheets. A re-check with the drawings (regate_with_drawings.json) found some gaps counted here as "not covered" are partly or fully answered. Corrected counts and the struck open items are in stage24/RESULTS_v4.md. The figures above are left as first reported.
