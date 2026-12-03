# E-244 preregistration: audit of answers that use OI-266 as their fix

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, after blind review P096 found two answers using OI-266 for a gap it does not cover, and before any of the 54 answers was restated.

Plain-language summary: OI-266 is the occupancy-hold register (OH-01 to OH-06: each hold's evidence, test, specialist, reviewer, acceptance authority and closure record). 54 ledger answers name it as their fix. Some of those gaps are not about holds at all, so the fix is wrong even where the answer is right. This audit sorts every one by a rule written now; blind review packets then check each restated answer.

Instrument: the 54 answers whose current fix is OI-266 (release E-243), listed in audit_E244.json with the rule applied to each.

Rule (fixed now):
- KEEP OI-266 when the gap is about the holds, occupancy approval, safety approval or risk-acceptance authority, or a human acceptance that no AI result can give.
- OI-303 when the gap is the hazard register itself: critical groups without controls or mitigation, likelihood and failure rates in the hazard analysis, rechecking hazard status on the current design.
- OI-200 for the Earth facility's own hazard review.
- NEW OI-310 SAFETY CASE when the gap is a safety-basis document: its boundary, operation and population, mission duration, risk acceptance criteria set before decisions, residual risk and owner per hazard group, a verification method, record and planned test for every safety-critical safeguard, temporary controls marked, and separate permissions for construction, testing, occupancy and operation.
- NEW OI-311 FIRE AND ESCAPE SCENARIOS when the gap is fire or escape analysis or proof: fire across every compartment and in unreachable places, reignition, suppression side effects and water supply, post-fire recovery and keeping essential functions, refuge and evacuation drills (DV-162), leaving a refuge, and testing fire isolation.
- An answer's Yes, No or N/A and its basis do not change in this audit; only the fix does. A basis found wrong on the way is fixed in a separate batch and named.
Check: every restated answer goes through blind review (packets with planted wrong answers); a reviewer disagreement on the new fix is reported and traced.
Reported either way.
