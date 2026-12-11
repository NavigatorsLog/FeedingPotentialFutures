# E-373 preregistration: residue loop and nutrient return on the bigger crop plan (HOLD 158)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher's "Continue" (16:54) answered "Do you want me to start the residue loop re-size (HOLD 158) next?". It is read as yes to that work only [CL]. DR-114 and DR-115 stay provisional.

## Plain-language summary
- **What is being checked.** The residue loop turns crop leftovers in the commons into CO2 and plant nutrients. Two experiments sized it on the earlier plan's 6.88 kg a day of dry residue:
  - E-193 chose the route (anaerobic digester, then a hot oxidizer);
  - E-194 sized the parts.
- **The new inputs.** On the bigger plan the residue is 7.32 kg a day (E-372) and the crops make 15.56 kg of oxygen a day (E-340). I re-run both scripts unchanged with those numbers, then check that nothing that passed now fails.
- **The sheets that follow.** D-500, D-501 and D-300's straw line get the bigger-plan values.

## Instrument (fixed now)
- **Scripts, unchanged:** e193_run.py (bb6fe9e7f5291f71) and e194_run.py (829c4072b5ca5ffb), both matching their frozen hash files.
- **Control.** Each script on its own inputs must reproduce its published results exactly.
- **E-193, bigger-plan inputs:**
  - feed_dry_kg_d = E-372 water leg, E-186 C1 total (7.3247 kg/d);
  - crop_o2_kg_d = E-340 E049_results_P10 R2 totals o2_kg_d (15.5635).
  - Everything else unchanged (composition, vessel 2.75 m3, crew O2 13.4, E-020 coverage range).
- **E-194, bigger-plan inputs:**
  - from_E193 is rebuilt from this E-193 run with the same rounding the original used:
    - feed: E-193 feed input, 2 dp;
    - C_kg_d: feed.C_kg_d, 2 dp;
    - N_g_d and K_g_d: 0 dp;
    - C_gas_frac: routes.A.design.C_to_gas_frac, 3 dp;
    - ch4_m3_d_STP design and high: 2 dp;
    - biogas_m3_h design and high: 3 dp;
    - q_ext_high: routes.A.high.q_ext_m3_h, 1 dp;
    - fresh_kg_d: feed / (1 - moisture), 1 dp;
    - ash_frac, peak_factor and N_liquor_frac: unchanged, as these are E-193 inputs.
  - nutrient.crop_N_g_d = 13.2 x (15.5635 / 14.7553) x 0.025 x 1000, rounded to 0 dp [CL]. The 13.2 kg/d crop dry biomass (E-190) is scaled by crop O2, the same CH2O-per-O2 basis E-186 uses.
- **Sheets:**
  - D-501 reads both results files.
  - D-500's schedule table reads E-340's residue-loop power (R3 zones) and mushroom power, E-372's residue and E-340's straw and bran (R5).
  - D-300's straw and bran line reads E-340's R5.

## Rules (DR-117 template, written before any run)
- **Calibration, judged on the control only:** E-193 C2.within_E020_range. It compares coverage with E-020's earlier-plan range.
- **Must keep their outcome (every other boolean in both results files):**
  - E-193: C1, C2.agree_negative, routes A, B and C rules R1 to R4 and pass;
  - E-194: C1, K66 N1 to N3, K67 T1 to T3, K68, K70, D1_N1_fails.
- **Decision rule.** No passing must-keep rule may fail; any failing rule that passes is reported. If that holds, HOLD 158 resolves, and the sheets are redrawn (DR-116):
  - D-500 and D-501 lose their earlier-plan marks;
  - D-300's straw line goes onto the bigger plan.
- **Drawing check.** The sheets that differ from Rev EW must be a subset of D-001, D-003 to D-006, D-100, D-300, D-500, D-501 and D-610. Any other differing sheet is reported as a failure of this rule. The checker must pass.

## Predictions
1. Methane and nitrogen rise about 6.5% (7.32 / 6.88).
2. Route A stays the only route passing all four rules.
3. The daily O2 shortfall changes little (more crop O2, more residue oxidation).
4. No must-keep rule changes outcome.
