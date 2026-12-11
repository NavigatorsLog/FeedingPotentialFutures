# E-375 amendment A1, written before amendment A1's script was run on any new input

**What was found.** D-340's sizing table holds one hard-coded value: the Mars added mass with composite tanks, "3.0 to 3.4" t. It comes from E-069's amendment A1, e069_amend_a1.py: its copv_best_earth_gas_t to copv_average_earth_gas_t, for mars_cons_100h, at 2.96 and 3.44 t. The preregistration named only e069_heat.py and e069_explore.py, so that row would have stayed on the old room and plan.

**Added:**
- e069_amend_a1.py, unchanged (hash 24423677ef65c189), runs in the control leg and in legs G and P.
- **Control.** It must reproduce E-069's e069_amend_a1_out.json exactly.
- **D-340.** The row is drawn from leg P's A1 output, in the same way.
- **Rules.** A1 is exploratory (post hoc in E-069) and carries no pass/fail rules. Its figures are reported only.
