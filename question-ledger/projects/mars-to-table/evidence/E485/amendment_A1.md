# E-485 amendment A1: the held-out test for the feeders as drawn (written before any A2 result was seen)
AI safety gate not yet passed; human review required (DR-25). 2026-12-28.

- **What happened:** gate_a.py stopped at E-166 because E151/asdrawn_C.json holds no run list. That file is a stand-in I rebuilt from printed values on 2026-12-28, after the workspace reset. It holds two numbers, 1,176.7 kg and the 1.87% worst drop. The preregistration wrongly treated it as the original.
- **Seen so far:** no comparison was printed before the stop. I have seen the stub's key names only.
- **E-151's held-out test is now two parts:**
  - E340/asdrawn_C_P10.json, not opened until now: the bigger plan with the unraised G1 and G2 feeders and a different main board load. Every run, the worst path and the mass must match.
  - The earlier plan, with loads from the rebuilt E-150: 1,176.7 kg and 1.87%, as printed in E-151's report and on the sheets.
- **E-166** takes its run list for the earlier plan from the rebuilt E-151, since the original list is lost. Its own stored results are the full original file.
- The rebuilt scripts are unchanged and stay frozen. Only gate_a.py changes.

**Second stub, same cause:** E180/results_DR69.json is also a stand-in from 2026-12-28 with no rows. The DR-69 rows need no test of their own: they are the larger of an E-150 feeder and an E-180 section load, and both are tested above. That line is dropped from gate_a.py. No comparison had been printed.
