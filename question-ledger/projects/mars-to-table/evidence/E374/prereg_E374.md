# E-374 preregistration: growth room air, humidity and fan coils on the bigger crop plan (HOLD 152)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher's "Continue" (17:18) answered "Do you want me to start the room air re-size (HOLD 152) next?". It is read as yes to that work only [CL]. DR-114 and DR-115 stay provisional.

## Plain-language summary
- **What is being checked.** Two experiments sized each growth room's air system on the earlier plan:
  - E-166: how room air is exchanged with the spine, and whether rooms need their own fan coils;
  - E-188: airflow across the crops, humidity, coil duty, reheat, filters, CO2 supply and fan power.
  - A follow-on check on E-188 (the "knock-on") ran the room fans through the electrical checks of E-178.
- **The bigger plan changes the inputs:** more heat and light, more water transpired, more crop O2, more lit area, and E-344's re-sized room equipment. I re-run the three scripts unchanged with those numbers.
- **Nothing that passed may fail.** If that holds, D-311 is redrawn and HOLD 152 resolves.

## Instrument (fixed now)
- **Scripts, unchanged, hashes match their frozen files:**
  - e166_run.py (e39f0a3c3afd46ab);
  - e188_run.py (dc5d0b6b03e468df, run 2);
  - knockon_e178_with_e188_fans.py (1ab9ed45e20fe876).
- **Control.** Each script on its own inputs must reproduce its published results exactly.
- **E-188 bigger-plan inputs, each mapped as checked against the originals before this freeze:**
  - heat_peak_kW = round(E-340 e062_out_P10 partA peak_design, 1);
  - heat_avg_kW = round(partA design_kW, 1);
  - allowance_kW = partA nonlight_design (unrounded, as before);
  - latent_avg_kW = round(transp x 2450 / 86400, 1);
  - light_peak_kW = round(E-340 peaks_P10_e058fmt peak_light, 1);
  - lit_area_m2, transp_kg_d (2 dp) and o2_kg_d (3 dp) from E-340 E049_results_P10 R2 modules;
  - planned_fan_kW = E-344 results_E178_P10 equipment motors FN-Gn-A;
  - planned_running_kW = E-344 results_E178_P10 K1 running_kW;
  - room_free_m3 = E-340 R6 growth_modules_m3 / 4.
  - Unchanged: room_section_m2 (cross-section only), set points, fan, duct and filter assumptions.
- **E-166 bigger-plan inputs:**
  - o2_kg_d (3 dp) and lit_m2 (2 dp) from E-340 E049_results_P10;
  - route model ../E151/asdrawn_C.json replaced in the sandbox by E-344's asdrawn_C_P10_E344.json, the latest bigger-plan as-drawn routes [CL].
- **Knock-on:** ../E178/inputs_frozen.json is replaced in the sandbox by E-344's inputs_E178_P10.json, and results_E188.json is this leg's own.

## Rules (DR-117 template, written before any run)
- **Calibration, judged on the control only:** E-166 C1, the O2 sum against the earlier plan's 14.76 kg/d.
- **Must keep their outcome:** every other boolean in the three results files. That covers:
  - E-166 R1 at both O2 offsets and R2 fan_coils_needed;
  - E-188 C1, C2_pass, D1, K5 per room and every option A, B, C rule;
  - knock-on C1, K1 to K4, the K3 decoy and the summary.
- **E-188's recommended option** must stay the same; a change is a failure.
- **Decision rule.** No passing must-keep rule may fail; any failing rule that passes is reported. If that holds, HOLD 152 resolves, and D-311 is redrawn on these results (DR-116). Its earlier-plan line comes off.
- **Drawing check.** The sheets that differ from Rev EX must be a subset of D-001, D-003 to D-006, D-100, D-310 and D-311. Any other differing sheet is reported as a failure of this rule. The checker must pass.

## Predictions
1. Coil duties and airflow rise 2 to 9% with the heat.
2. The recommended option stays.
3. Fan power stays within each room's allowance.
4. No must-keep rule changes outcome.
