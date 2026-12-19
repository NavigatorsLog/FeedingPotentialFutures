# E-439 preregistration: T0 test plan v1 schedule check (TP-36, OI-553, DR-164)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What is checked:** that the TP-36 135-day schedule, built on the split layout, actually delivers what E-438 promised:
- 2 speed-cycled seed generations;
- 1 full-maturity wheat harvest;
- 4 lettuce harvests.

It also counts the crew touch events, so that crew time and autonomy needs are visible.

**Rules (fixed now):**
- **R1:** the schedule's counts must equal E-438's per-run counts, at both the fast and slow ends. A mismatch is a FAIL, and the plan is corrected before release.
- **R2:** list every sowing, harvest and seed-handling day. Report how many fall outside any 28-day crew window, if crew visits start on day 0 and repeat every 28 days with 28-day stays. This is a stand-in for continuous presence; the gap case is a sensitivity.
- **R3:** if the 4-week harvest variant (full seed viability) is used instead, report whether 2 generations still fit in 135 days.
- **Control:** feeding the schedule builder E-438's full-maturity generation time for the whole 1 m2 must give 1 generation, matching E-438's L1.
