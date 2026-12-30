# E-534 amendment A1, 2026-12-30 12:53, AFTER the first result on set A

**The frozen result stands: the forecast fails.** In W2 it passes 49 of 150 calendars (33%; lower bound 26%). It fails even in W0, where its beliefs are true: 124 of 150. The rule of thumb fails too, 72 and 124 of 150. Kept as results_E534_A_stage1.json.

Two causes were found:
1. **Lost crops (26 calendars, all on the Moon).** The rule sows crops that the next crew is to harvest. When that landing is cancelled the base stands empty and they die. None of the repairs (a) to (d) in the plan touches this, so the list was incomplete.
2. **Too little CO2 (91 calendars).** Faster crops and breath lost outside. The rule cannot see either.

**Added to the list of repairs, before any repair was tried:**
- (e) sow only what the people already there can harvest before the last of them is due to leave; later crews still count for breath.
- For the rule of thumb also: 15 or 20 m2 instead of 25, no sowing while the store is under the line, and the m2 cut by the share of breath lost outside.

Tried on set A: every combination of (a) yes or no, (b) yes or no, (c) yes or no, (d) a line at 25, 35 or 50%, and (e) yes or no for the forecast; and of 15, 20 or 25 m2, line at 0, 25 or 50%, outside work counted or not, and dimming or not, all with (e), for the rule of thumb. The choice rule is unchanged: of those that pass in W2 on set A, the one that feeds people most by the median calendar; the forecast must beat the best rule of thumb by 5%. If none passes on set A, the one with the most passes is frozen and run on set B all the same, and the report says so. Set B is still undrawn.
