# E-445 amendment A1 (after the check)
AI safety gate not yet passed; human review required (DR-25).

**What happened:** the ladder as frozen FAILED its own check. The step from 56 d to 135 d is 2.41 times, over the 2.2x limit. That original result is kept in results_E445_original_FAIL.json.

**Change [CL]:** insert a rung at 112 d (twice 56). Nothing else changes: the reserve-retirement rule, the limit and the target are all untouched. The check is run again, unchanged, on the new ladder.
