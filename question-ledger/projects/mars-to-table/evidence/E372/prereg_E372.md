# E-372 preregistration: galley timing, crew hours, power and water on the bigger crop plan's menu (HOLD 157)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher, 16:11: "I accept option B and proceed" (DR-118). The galley re-size goes next, as the frozen combined-run rule requires (E-371).

## Plain-language summary
- **What is being checked.** The galley's cooking times, crew hours, power bursts and water use (D-510 to D-512) were worked out from the earlier menu. On the bigger crop plan the menu has the same 36 dishes on the same 14-sol plan, but the portions shift (E-215). For example, more potato and bread, and less milk powder in some dishes.
- **A gap in the galley model.** It was built from each dish's nominal recipe, not from the portions the menu actually serves. On the earlier plan too, it never saw the solved portions.
- **The comparison.** I build two portion-weighted galley models the same way, one from the earlier menu's solved portions and one from the bigger plan's. Then I run the unchanged timing and totals scripts on both. Comparing like with like keeps the test fair.
- **What follows.** If nothing that passed fails, the galley's water figures carry into a repeat of the water run, and HOLD 157 resolves.

## Instrument (fixed now)
- **Scripts:**
  - E-144's e144_run.py, unchanged (hash e260889161764261, matches FROZEN_HASHES_E144 run 2), takes the model path as an argument.
  - E-148's e146_rerun_v4.py, unchanged except its model path. That is one counted replacement of "../E148/food_process_model_v4.json"; hash 3cd4a49545b15f58 is recorded now. It runs in the E-146 folder with E-146's frozen inputs.
- **Model builder.** E-148's make_food_model_e148.py (hash 8f7df4950545a3f9), unchanged for the control. For the portioned models, one counted replacement after the menu is loaded sets each recipe's ingredients to the mean grams per serving over every serving of that recipe in the menu's solved 14-sol plan (the "items" list of E-046's results). It reads:
  - rev5: E046/E046_menu_results_rev5.json, the earlier plan;
  - P10: E215/E046_menu_results_P10.json, the bigger plan.
  - Everything else in the builder is unchanged [CL].
- **Control.**
  - The unchanged builder must reproduce food_process_model_v4.json exactly.
  - e144_run.py on v4 must reproduce results_E148_model.json exactly.
  - The path-swapped e146_rerun_v4.py on v4 must reproduce sens_E146_on_v4.json exactly.
- **Fair baseline.** The rev5-portioned model, with every result compared P10-portioned against rev5-portioned. rev5-portioned against v4 nominal is reported for information, to show how much portions matter at all.

## Rules (DR-117 template, written before any run)
- **Must keep their outcome, P10 against rev5 portioned:**
  - every boolean in e144's checks and PASS;
  - every cap's feasible and R1_pass in the timing run;
  - R2_pass_one_out;
  - every burst_fits_margin in the R2 tiers;
  - controls C3.
- **Calibration, judged on the control only:** timing controls C1 and C2 and PASS_controls, which compare against E-144/E-145's fixed earlier totals.
- **Decision rule.** No passing must-keep rule may fail; any failing rule that passes is reported. If that holds, HOLD 157 resolves, and the sheets that read these results (D-510 to D-512, and D-200 if the galley feed changes) are redrawn on the P10-portioned model (DR-116).
- **Galley water carried into the water run.** The ratio W = (P10-portioned water_L_per_sol minus its dishwasher water) / (rev5-portioned water minus its dishwasher water) scales:
  - E-185's galley_kg_d;
  - E-187's galley_cook_kg_d, sink_L_d and cook_discard_L_d.
  - racks_per_sol stays, since dish and meal counts are unchanged [CL].
- **The repeat water run** is E-371's bigger-plan leg with those galley figures, under the same frozen combined-run rule and DR-118. HOLD 154 resolves if:
  - the control leg reproduces;
  - the calibration controls pass on the control leg;
  - every design rule keeps its E-371 outcome (option B's flip accepted, DR-118).

## Predictions
1. Crew hours and water per sol change by under 5%, P10 against rev5 portioned.
2. No timing rule changes outcome. The peak burst stays at about 13 kW under the 13.52 kW cap.
3. The reserve tank stays 0.70 m3 in the repeat water run.
