# E-514: does BioSim's water-cut scenario switch off the crew's thirst, and what does a real supply cut do?
Written 2026-12-29, before any run. AI safety gate not yet passed; human review required (DR-25). Choices marked [CL] are Claude's.

**Why:** an outside AI review (R-12) says that `biosim_runner.py` models a water interruption by setting the crew's drinking-water flow to zero, "removes that demand from the model", and so could pass falsely; and that the crops' grey-water flow stays on.

**Instrument:** the rebuilt BioSim (E-472, fix10) with E-289's configuration and runner, arm D2 (bigger crop plan, 132 days of planting before arrival, Earth food in calories). One change: a cut can be applied at a set hour. Stay shortened to 120 days [CL]. Cuts start on day 20 of the stay [CL].

| Arm | What is cut | Length |
|---|---|---|
| N | nothing (control) | |
| A | as the scenario runner writes it: crew and growth-room drinking-water flows set to zero | 7 days |
| B | the supply itself: the make-up water injector set to zero; crew and crops keep asking | 90 days |
| C | B, plus the crops' grey water set to zero | 7 days |

Two runs an arm [CL]; BioSim's deaths are partly random.

**Decision rules**
- D1 The review's reading ("the crew no longer need water, so the test can pass falsely") is RIGHT if all 15 are alive at the end of arm A's cut in both runs. It is WRONG if anyone dies of thirst in arm A in both runs.
- D2 The scenario still does not do what its name says ("no make-up or galley water") if arm A and arm B give different crew survival. Then the runner is corrected to cut the supply, whatever D1 says.
- D3 Arm B is reported as days of water in store and the lowest level; "holds 90 days" only if the store stays above zero in both runs.
- D4 The review's second point (grey water stays on) is RIGHT if the crops still draw grey water during arm A's cut.
- Control: arm N must keep all 15 alive, or nothing is concluded.
**Prediction:** D1 wrong (people have a 5.3 L reserve in the code and die in days); D2 yes; D3 holds; D4 right.
**Limits known now:** one simulator, two runs an arm; the store sizes are allowances, not the design's tanks, so arm B shows the model's behaviour and not how long the real base lasts.
