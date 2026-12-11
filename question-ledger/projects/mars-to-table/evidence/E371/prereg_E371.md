# E-371 preregistration: combined water and harvest run on the bigger crop plan (HOLD 154), under the rule frozen for it (DR-116)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher's "Continue" (15:58) answered "Do you want me to start the combined water and harvest run (HOLD 154) next?". It is read as yes to that run only [CL]. DR-114 and DR-115 stay provisional.

## Plain-language summary
- **What this run does.** E-367 re-ran the water sizing on the bigger crop plan, but it still used earlier-plan harvest figures. The harvest is now re-sized (E-369, E-370), so this run feeds those figures in:
  - how often each room harvests;
  - how much each harvest weighs;
  - the water that leaves in food.
- **How it is judged.** By the rule frozen this morning (evidence/E367/rule_for_combined_run.md, hash 878557620abb236a):
  - checks that reproduce an earlier published total are judged on the earlier inputs only;
  - every design rule must come out as before.
- **The galley.** Its water figures stay on the earlier plan (HOLD 157) only if a 1.5 times stress run changes no design rule and no drawn size.

## Governing rule
The frozen combined-run rule governs. It is unchanged here and stricter than the DR-117 template: every non-calibration rule must keep its earlier outcome. A rule that moves from fail to pass is reported under both. Under the frozen rule it keeps HOLD 154 open, and it goes to Christopher [CL].

## Instrument (fixed now)
- **Scripts, unchanged** (hashes checked against each experiment's frozen hash file): e185_run.py, posthoc_e185.py, e186_run.py, posthoc_e186.py and e187_run.py.
- **Control leg.** Each script on its original inputs must reproduce its original result files exactly.
- **Bigger-plan leg.** The inputs start from E-367's run_P10 files (transpiration, crop areas and crop O2 from E-340; menu energy from E-213 O1). These are added:
  - E-185 room_output_kg_d = E-369's E-141 lumps, [kg per event, days of room output], per room and crop, exactly as E-185 took them from E-141.
  - E-185 food_water_total_kg_d = 13.0 x S_new / S_old [CL]. Here S = sum over rooms and crops of (kg / days x moisture), with the frozen moisture table, from the E-141 lumps (new: E-369; old: E-141). This is the same weighting E-185 already uses to split the 13 kg/d between rooms, so the total moves with the harvested water. The derivation is recorded.
  - E-186 plant_every_d and blocks = E-369's E-141 T2_T5, per room, the crops E-186 already lists.
  - E-187 cond_kg_d, growth_makeup_plan_kg_d, growth_makeup_bound_kg_d, reserve_m3 and e185_reported_autonomy_d come from this leg's E-185 and its post hoc, mapped exactly as E-367 did.
- **Galley stress leg.** As the bigger-plan leg, plus:
  - E-185 galley_kg_d x 1.5;
  - E-187 galley_cook_kg_d, racks_per_sol, sink_L_d and cook_discard_L_d each x 1.5.

## Rule classification (from reading the scripts; written before any new run)
- **Calibration controls, judged on the control leg only:**
  - E-185 C1 (C-253's 2,337, 2,290 and 60 kg/d);
  - E-186 C1 (C-253's 6.88 kg/d);
  - E-187 C1 (dishwasher 84 L/d).
  - Aggregates that include one: E-185 controls_pass, E-186 all_pass and E-187 all_pass. On the other legs these are not judged; their design parts are judged one by one.
- **Design rules: every other boolean in the five result files**, compared leaf by leaf with the earlier results. This covers:
  - E-185 C2, C3, K4, K6, K7, K8, K9, per-option feasibility and decoys, common_pass, recommend and the post hoc K7 selection;
  - E-186 C2, K1 to K6 (K1 and K5 failed as frozen, then settled by the post hoc), D1 and recipes_feasible;
  - E-187 K1 to K5, D1 and UV.
- **Drawn sizes,** for the galley stress test. Every non-boolean value whose key path contains tube, select, size, bore, _mm, m3, volume, _L_s, pump, sump or recommend, compared at two decimal places.

## Decision rule
- **HOLD 154 resolves** only if:
  - the control leg reproduces exactly;
  - every calibration control passes on the control leg;
  - every design rule keeps its earlier outcome on the bigger-plan leg;
  - the galley stress leg changes no design rule and no drawn size relative to the bigger-plan leg.
- **Otherwise:**
  - a design rule change keeps HOLD 154 open and goes to Christopher;
  - a galley change means the galley is re-sized first (HOLD 157), as the frozen rule says.
- **If HOLD 154 resolves,** D-300, D-301, D-302 and any other sheet the results reach are redrawn (DR-116). Each sheet's earlier-plan line comes off only when all its values are on the bigger plan.

## Predictions
1. The food water total rises a few percent (harvest intervals are shorter in G1, G3 and G4).
2. The reserve tank stays 0.70 m3.
3. No design rule changes outcome.
4. The galley stress leg changes no design rule. It may change the E-187 sump volume, which is a drawn size; if so the galley goes first.
