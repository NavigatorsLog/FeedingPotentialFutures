# E-472 preregistration (OI-563): does the rebuilt BioSim life-support simulator give the recorded results?
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any run.

- **Why:** the Java builds of BioSim used from E-265 on were lost in the workspace reset. E-470 found that experiments needing them cannot be rerun.
- **Rebuild:** public BioSim source at the recorded commit 9a45d55, plus this project's own patches from the evidence folders, in the recorded order. For E-287 the combined patch replaces the E-284 change in three crop files, as its log says. Built with Maven, tests skipped.
- **Known difference:** a rebuilt jar cannot match the old jar's fingerprint, because build dates are stored inside it. The runner's fingerprint check is skipped for the jar only.
- **Test case [CL]:** E-289, the last full comparison of the patched simulator: arm D2 (132 days of planting before the crew) and arm D1 (planting on arrival), three runs each, same script and settings.
- **Why not exact:** BioSim includes random crew behavior, so three recorded runs of the same case already differ from each other.
- **Matching rule (fixed now) [CL]:** for each arm, five outcomes: whole-mission grown share by calories, calories eaten per person-day, lowest drinking water, harvest by mission day 200, grown food in store at arrival. The mean of the three reruns must lie inside the recorded lowest to highest, widened on both sides by that spread or by 2% of the mean, whichever is larger.
- **Pass:** arm D2's verdict is the same as recorded (PASS), and at least 9 of the 10 outcomes match.
- **Reported without a rule:** arm D1's verdict. It turned on one crew death in one of three recorded runs, so it can fall either way.
- **Decoy:** one D2 run with the food setting at 1.0 instead of the recorded value must fail the calorie outcome.
- **Prediction:** pass.
- **Reported whichever way it lands.**
