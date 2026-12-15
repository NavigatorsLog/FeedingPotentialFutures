# E-405 preregistration: how many crew can work in a growth room in the dark (OI-539)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Christopher's reply "Yes" (15:06) to running the dark-period oxygen check that sets the growth-room crew limit. Recorded as DR-137.

## Question
At night, the crops in a growth room breathe in oxygen too. With N crew working through the whole 8 h dark period, does the inspired oxygen stay at or above NASA's 127 mmHg floor? The largest N that does, capped at the shelter's 6, becomes the limit.

## What we measure with (fixed before running)
- **The model:** E-301's well-mixed room model, unchanged: room oxygen falls with the crops' and crew's oxygen use and recovers with exchange air at the habitat's oxygen fraction.
- **Every input with its source:** inputs_E405.json (DR-136). Room volume from the current geometry (E-376); exchange air as doubled by DR-75; crop dark breathing by E-204's formula, scaled to today's lit areas; crew oxygen as in E-301 times 1.5 for work [CL].
- **Design case:** start at the habitat's lowest oxygen (33.8%), every crop dark at once, 8 h worked.
- **Files:** this preregistration, inputs_E405.json and run_E405.py, hashed in FROZEN_E405.txt before the run.

## Decision rule
- The limit is the smallest N_max over the four rooms in the design case, capped at 6.
- If even an empty room falls below 127 mmHg in the design case, there is no safe headcount on this basis; that is reported as a finding and an open item, not hidden.
- Sensitivities are reported but do not set the limit: dark breathing fraction 0.1 to 0.3, crop oxygen plus or minus 30%, work factor 1.0 to 2.0, the half exchange air from before DR-75, and the nominal start (34.0%).

## Controls
- **C1:** the model reproduces E-301's commons design case (10 people, 137 min, 300 m3/h): 126.68 mmHg within 0.02.
- **C2 (decoy direction):** halving the exchange air must never raise the allowed headcount.

The outcome is reported whichever way it lands.
