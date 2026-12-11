# E-375 preregistration: power-free heater gas for the current growth rooms and the bigger crop plan (HOLD 159)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any run. Claude's choices marked [CL].

Christopher's "Continue" (18:15) answered "Do you want me to start the heater gas re-size (HOLD 159) next?". It is read as yes to that work only [CL]. DR-114 and DR-115 stay provisional.

## Plain-language summary
- **What is being checked.** E-069 sized the power-free heater (burning stored methane in stored oxygen to keep a room above 10 °C with no electricity, DR-18) on numbers that are now out of date in two ways:
  - **The room shape.** It used sizing_e059, an early room 4.2 m in radius and 15.5 m long. The rooms became 3.85 m and 13.5 m at DR-46 and 13.67 m at DR-88. A smaller shell loses less heat.
  - **The crop plan.** It used the earlier plan's lit areas, which set how much tray water stores heat. The bigger plan has more.
- **How the run is split.** Two legs, so the two causes are not mixed up:
  - leg G changes the room shape only;
  - leg P changes both the shape and the crop plan.
  - The drawn sheet follows leg P.
- **E-069's own result on Mars.** Under its frozen rule, no power-free option fit within 5 t on Mars in the conservative case. The heater was then chosen in exploratory work (sourced tank masses, amendment A1). Here every outcome is reported, whichever way it moves.

## Instrument (fixed now)
- **Scripts, unchanged:** e069_heat.py (32278bb213a51644, matches FROZEN_HASHES_E069) and e069_explore.py (c43bec8f8192432b). Each runs in a sandbox with the same relative layout.
- **Control.** On its own inputs, each script must reproduce the published e069_heat_out.json and e069_explore_out.json exactly.
- **Leg G.** sizing_e059.json is replaced by a file whose "growth" entry is E071/sizing_dr88.json's "growth" (the current room, DR-88). The keys E-069 reads (R, cyl_len, head_depth, vol) are present in both. E-049 stays the earlier plan.
- **Leg P.** As leg G, plus ../E049/E049_results.json replaced by E-340's E049_results_P10.json (same structure).
- **D-340** is redrawn from leg P's outputs.

## Rules (DR-117 template, written before any run)
- **Calibration, judged on the control only:** K3_ok, which reproduces E-068's q_max for the old room. That figure depends on the room's shell and heat capacity.
- **Must keep their outcome:**
  - every option's feasible flags, at every site, case, window and thickness;
  - every choice and lightest_power_free;
  - decision;
  - PASS;
  - K2 and K4 (the insulation-only decoy must stay infeasible on Mars).
- **Decision rule.** No passing must-keep rule may fail; any failing rule that passes is reported. A change in decision or choice is reported and goes to Christopher, even if it is favourable. Under the DR-117 template only a passing rule that fails keeps the hold open.
- **If that holds,** HOLD 159 resolves and D-340 is redrawn (DR-116).
- **Drawing check.** The sheets that differ from Rev EY must be a subset of D-001, D-003 to D-006, D-100, D-200, D-340, D-400 and D-610. Any other differing sheet is reported as a failure of this rule. The checker must pass.

## Predictions
1. Leg G: heat lost falls by about a quarter (shell area about 561.7 m2 down to roughly 430 m2), so gas mass falls.
2. Leg P moves the result much less than leg G does (lit area +3 to 9%).
3. The heat source stays combustion wherever one is chosen.
4. Mars may now fit within 5 t in the conservative case. That would be a favourable flip, reported as such.
5. The K4 decoy stays infeasible.
