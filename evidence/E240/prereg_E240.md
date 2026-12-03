# E-240 preregistration: mass restatement fixing the OI-308 bookkeeping slips

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 before e240_run.py was run.

Plain-language summary: E-235 and E-237 found six small bookkeeping slips in the mass chain (OI-308). OI-308 said to fix them at the next mass restatement. This is that restatement. Known errors are corrected whatever their size; the 0.5 t threshold used for new estimates does not apply to fixing mistakes.

Disclosure: while scoping I estimated the net correction at roughly +0.4 to +0.5 t. The rules below fix what is applied, not the size.

Corrections (fixed now), with values from the records:
1. DR-44 removed an 11.635 t volume charge (1,270.19 m3, E-071) where the base held 11.226 t (1,225.52 m3, E-046): add back 0.409 t on both bodies.
2. DR-61 removed the power-factor charge on 272.70 kW (E-156) where the base power line held 267.78 kW; the extra 4.92 kW is commons load. The galley's 3.27 kW is charged inside the kitchen line, so removing it is right; the other 1.65 kW may or may not be charged elsewhere in the base (automation or biomass loop lines carry their own embedded power). Add back 0 to 1.65 kW x 76 / 87 kg/kWe (a range, because the record cannot tell).
3. E-167 and E-169 charged fan power at the power factor after DR-61: remove 0.051 t (Moon), 0.058 t (Mars) (E-235 independent analyst's values).
4. E-233 charged per-kW power for the ethylene filters and the mill purge (M-09) and the dryer (M-15): remove them (Moon 0.008 to 0.140 t, Mars 0.009 to 0.160 t, from E-237 part A).
5. E-231's P10 power-share removal scaled E-156's 272.70 kW charge; the commons part does not grow with the crops: add back (20.725 - 20.351) x (k - 1) for Moon and the Mars equivalent, k = 283.443 / 267.781.
6. Rename E-231's "habitat and thermal losses" line to "heat rejection on losses" (no mass change).

Decision rules:
- R1 the restated range = E-231 base (204.76 / 213.45 t) + M-07 (0.0196 t) + corrections 1 to 5 + the post-E-181 lines at E-238 and E-239 working values. It replaces the published range (OI-308 schedules the fix for this restatement).
- C1 control: with all corrections set to zero, the script must reproduce E-239's working range (Moon 206.73 to 208.37 t, Mars 215.42 to 217.08 t) within 0.01 t.
- C2 decoy: correction 1 applied with the wrong sign must move the range down by about 0.82 t from the restated one (more than 0.8 t), showing the script is sensitive to it.
If a control fails, the run is VOID. Reported either way.
