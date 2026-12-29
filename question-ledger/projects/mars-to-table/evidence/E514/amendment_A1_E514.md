# E-514 amendment A1 (2026-12-29, after arms N, A, B and C had run, before arm P)
The review (R-12, A-008) also noted 267.78 kW in the BioSim settings against 283.4 kW in the design. Checked: `params_p10.json` holds the bigger crop plan's crops and lights but kept the earlier plan's design power (E-340: 267.78 kW earlier, 283.44 kW now). In BioSim this sets the power supply, so the simulated base has been given 15.7 kW less than the design.
**Arm P:** arm N with `design_kW` 283.44, two runs.
**Rule:** the wrong value "matters" if the crew's survival, the harvest to day 120 or the lowest drinking water differ from arm N by more than arm N's own two-run spread widened by 2% of its mean [CL]. Reported either way. The settings file is corrected for future runs; past runs stand with a note.
**Prediction:** no difference that matters, because lights and machines in BioSim draw less than either supply.
