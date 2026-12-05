# E-287 development log

AI safety gate not passed; human review required (DR-25).

1. Design crop conditions: DV-009 (sweet potato 28 mol/m2/d at 12 h), DV-010 (peanut 27 at 12 h, dry bean 24 at 18 h); P10 cycles sweet potato 85 d, peanut 104 d, dry bean 85 d, white potato 132 d, wheat 90 d.
2. BioSim daily light = PPF x photoperiod: sweet potato 432.1 x 12 h = 18.7 mol (design 28); dry bean 555.55 x 18 = 36.0 (design 24); peanut 625 x 12 = 27.0 (match); white potato 648.15 x 12 = 28.0 (match). BioSim timings already match the design cycles for these crops.
3. Peanut BCF 0.60 in BioSim, with 0.50 commented out above it; BVAD 0.50.
4. Patch: the first scripted edit applied the two PPF changes but missed the peanut BCF (pattern did not allow the commented line); caught by the assert, fixed, jar rebuilt as fix8. crop_light_bcf_E287_lines.txt lists the three E-287 lines; crop_cumulative.patch is the full diff against upstream for these files (includes E-284 XFRT).
5. Runner built from E-286 (same run() and summarize code); per-crop yield function as E-283/E-284. No dev run (parameter-only change; build verified).
6. Preregistration frozen; six runs launched.
