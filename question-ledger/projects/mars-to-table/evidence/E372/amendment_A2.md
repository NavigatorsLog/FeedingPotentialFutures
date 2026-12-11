# E-372 amendment A2, written before E-196 was run on any new input

**What was found.** HOLD 154's own text names three experiments: E-185, E-187 and E-196 ("Room water, condensate and drain-down re-sized"). E-367 and E-371 re-ran E-185, E-186 and E-187, but not E-196, the power-free drain-down of the coolant loops. E-196 takes each loop's water inventory and design flow from E-195. E-366 re-sized those on the bigger plan:
- the inventory is unchanged (106 and 164 L);
- the design flows rise to 57.8, 53.3, 138.2 and 143.7 L/min.

So E-196 is part of HOLD 154 and had not been checked.

**Added before HOLD 154 is decided:**
- **Script.** E-196's e196_run.py, unchanged (hash 9b663cba246779d6, matches FROZEN_HASHES_E196).
- **Control.** On its own inputs, the script must reproduce E-196's published outputs exactly.
- **Bigger-plan leg.** inventory_L and design_flow_L_min come from E-366's results_E195_P10.json. They are rounded to whole numbers as E-196 rounded E-195's (56.2 became 56): inventory_L_per_half_loop, and fluids.W.by_module V_L_min. Nothing else changes.
- **Rule (DR-117 template).** Every boolean result must keep its outcome, the option choice must stay the same, and any fail-to-pass is reported. If a passing rule fails, HOLD 154 stays open.
