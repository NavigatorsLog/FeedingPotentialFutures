# E-367 preregistration: room water, condensate and nutrient stocks re-sized on the bigger crop plan (HOLD 154: D-300, D-301, D-302)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any re-run. Claude's choices marked [CL].

Christopher's "Continue" (11:14) answered a question about decisions DR-114 and DR-115. I read it as "keep working" only: those decisions stay provisional, and nothing here rests on them [CL]. Water is the next step in the re-sizing sequence offered at 10:15 (coolant first, then water).

## Plain-language summary
Three experiments sized each growth room's water side:
- E-185: condensate recovery, make-up water, the reserve tank and the drains;
- E-186: nutrient stocks and dosing;
- E-187: condensate treatment and the galley wastewater.

All three used the earlier crop plan. I re-run each script unchanged, replacing only the inputs the bigger plan changes, then check that every rule comes out the way it did before.

## Instrument (fixed now)
- **Scripts:** e185_run.py, posthoc_e185.py, e186_run.py, posthoc_e186.py and e187_run.py, all unchanged; each hash must match its experiment's frozen hash file.
- **Inputs replaced (bigger plan, from the record):**
  - E-185: transp_kg_d per room, from E-340 E049_results_P10.json.
  - E-186: modules (crops_floor_m2, lit_area_m2, floor_m2 = growth_floor_m2, o2_kg_d), from E-340 E049_results_P10.json.
  - E-186: grown_kcal 1645.5 and full_kcal 3020, from E-213 option O1, adopted by DR-87 [CL mapping]. These are used only in the K4 consistency cross-check. The earlier run used 1517.5 of 2500 on E-034's basis.
  - E-187: cond_kg_d per room, growth_makeup_plan_kg_d and growth_makeup_bound_kg_d, reserve_m3 and e185_reported_autonomy_d, all from this experiment's own E-185 bigger-plan outputs, mapped exactly as E-187 took them from E-185.
- **Inputs left on the earlier plan, disclosed:**
  - harvest events and room output (E-141; harvest cells, HOLD 156);
  - water leaving in food (C-253, 13 kg/d) and its split by room;
  - galley and dishwasher water (E-147 menu; galley timing, HOLD 157);
  - E-186's c253_inedible check value.
- **Controls:** each script run on its own original inputs must reproduce its original results file exactly, or that leg is void.
- **Sensitivity:** E-185 is also re-run with the food water at 1.5 times (13 to 19.5 kg/d), to show whether the earlier-plan food input could change any rule.

## Decision rule
- HOLD 154 is resolved only if every rule keeps the outcome it had before, with the recorded post hoc steps included:
  - E-185: K1 to K9, with K7 passing at the post hoc 1-1/2 in drain;
  - E-186: C1, C2, K3, K4 and K6 pass, while K1 and K5 failed as frozen and were settled by posthoc_e186;
  - E-187: C1 and K1 to K4.
- Any rule that changes outcome is reported, and HOLD 154 stays open.
- If the sensitivity run changes any rule, HOLD 154 stays open until the harvest re-size (HOLD 156) lands.

## Predictions (frozen, scored whichever way they land)
1. Condensate and make-up rise about 7.5% (transpiration 2,337 to 2,512 kg/d).
2. The reserve tank stays at 0.70 m3.
3. The 1-1/2 in condensate drain still passes K7 on the Moon.
4. Nutrient stock use rises with crop O2, about 5.5%.
5. No rule changes outcome.

## Drawing revision (only if HOLD 154 resolves)
- Rev EU redraws D-300, D-301 and D-302 from the new results, removes their earlier-plan lines and shows HOLD 154 resolved on D-005.
- Usual checks: a Rev ET rebuild reproduces the published sheets; D1 to D20; changed answers blind-reviewed; deep sheet check, runbook v4.
