# E-342 preregistration: re-total MDP-01 with the E-177 commons feeder (OI-439)

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before any re-total is computed.

## Plain-language summary
D-205 prints a main board load (MDP-01) that counts the commons feeder at its old value (about 15.3 kW), above a commons feeder row at the E-177 value (17.6 kW), so the sheet disagrees with itself by about 2.3 kW. E-342 re-totals MDP-01 with the E-177 value and checks the main breaker. It also reruns the as-drawn main cable, which is sized from that total. Nothing else changes.

## Instrument (fixed now)
- Rule [CL]: MDP-01 load = E-150's total minus E-150's commons term c1, plus E-177's E-C1-01 load. E-C1-01 is the normal feed that carries every commons load, the same convention E-150 uses for the rooms. Current = load x 1000 / V_min. Breaker by E-150's own brk() function.
- Inputs: E340/results_E150_P10_al.json and E340/results_E177_P10.json (bigger plan), and E150/sens_al160.json with E177/results_E177.json (earlier plan, for the record only).
- Main cable: E-151 layout C (asdrawn/e151_run.py, unchanged) with main_kW set to the re-total and every other input as in E340/e151_inputs_P10.json.

## Controls and decoy
- C1 identity: the rule with E-177's load replaced by E-150's own c1 must reproduce E-150's MDP-01 exactly (kW, A, breaker).
- C2: E-151 with main_kW = 354.7 must reproduce E340/asdrawn_C_P10.json exactly.
- D1 decoy: adding 400 kW to the commons feeder must change the breaker answer (the check must be able to fail).

## Decision rule
- If the re-totalled current still fits the 4,000 A main breaker by E-150's rule, D-205 prints the re-total, its current and the needed rating, and OI-439 is fixed for the main bus.
- If it does not fit, the breaker is held, not resized by hand.
- The main cable takes E-151's answer at the new load. If its size or breaker changes, D-205 shows the new size; if any run fails its rule, it is held.
- D-205's C1 panel converter (15.3 kW) is a HOLD 155 item and stays as printed, named in the report.
- Any other sheet printing MDP-01's load is found by search and updated the same way.
