"""Inputs of E-539 (power totals) and E-540 (a second way to stop smoke). Written before anything is run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices."""
import json
A = {
 "_about": "E-539: every electrical load once, what it does to light with reactors out, to the heat that must leave, to the reserve food and to the Earth twin (OI-633).",
 "tier": {"lighting_kW": 127.10782449318506, "nonlight_kW": 156.334877122451, "residual_kW": 44.48890988820641, "grown_share": 0.5448675496688742, "crew": 15, "food_kg_pd": 1.8, "cap": 0.95, "commons_then_kW": 4.92, "commons_now_kW": 5.0, "one_unit_to_loads_kW": 88.6267, "net_one_unit_kW": 91.63, "src": "E-216 (results P10); one unit to the loads worked back from E-216's printed tiers, 274.9 / 3 kW net times 96.7% inside the base (E-156)"},
 "then_always_kW": {"moon": {"battery bay heaters": 0.036, "corridor fan coils and emergency loop": 0.820, "commons light, fan, controller": 1.63}, "mars": {"battery bay heaters": 0.562, "corridor fan coils and emergency loop": 0.581, "commons light, fan, controller": 1.63}, "src": "E-162, E-173 as rerun in E-368, E-177; the loads E-216 counted"},
 "then_shed_kW": {"grain mill and its dust fan": 0.71, "src": "E-177, DR-67"},
 "harvest_kW": {"low": 2.6, "high": 7.7, "peak": 10.0, "src": "E-134, D-200"},
 "new_always_kW": {
   "dryer DC-C1": [0.39, 0.39, "E-538"], "root store RS-C1": [0.05, 0.05, "E-538"], "cellar fan, lights, detectors, magnet": [0.10, 0.10, "E-538"],
   "commons fan coil FCU-C1, fan": [0.25, 1.0, "about 1 kW at the cooking peak (OI-594, E-487); a quarter as the day's low end [CL]"],
   "system boards PNL-SYS-A and -B": [0.5, 1.0, "E-386 [CL] bracket: safety layer, alarms, corridor controller, detectors"],
   "corridor lights": [0.07, 0.37, "0.61 kW over 86.1 m2 of commons floor (E-177, C-255) on 26.1 by 2 m of corridor (D-400); low end lit a fifth of the time [CL]"],
   "Lookout room LK-C1-01, light and air": [0.02, 0.05, "[CL]"],
   "digester press, nitrifier air": [0.0, 0.05, "E-194 gives no power figure; [CL]"]},
 "moon_only_always_kW": {"dust lock fan": [0.0, 0.045, "D-406: 45 W while it runs"]},
 "new_shed_kW": {"thresher and its fan": 0.02, "mill and lathe": 0.02, "src": "E-538, averages"},
 "freezers": {"n": 6, "kW_each": 0.3, "wait_d": 14, "route_m": [15.0, 29.5], "volt": 152, "ohm_per_m": 0.00136, "breaker_A": 20, "src": "E-535, E-538; 4 AWG aluminium about 0.415 ohm per 1,000 ft (NEC chapter 9 table 8, dc, 75 degC): 1.36 mohm a metre; 15 m from MDP-01 to the habitat end [CL]"},
 "hour_kW": [303.2, 303.2, 250.9, 250.9, 250.9, 250.9, 315.2, 315.2, 315.2, 315.2, 315.2, 315.2, 311.1, 311.1, 244.9, 244.9, 244.9, 244.9, 303.4, 303.4, 303.4, 303.4, 303.2, 303.2],
 "hour_src": "E-485 rerun of E-205, light schedule DR-82; holds rooms and 5.0 kW of commons",
 "burst_over_share_kW": 9.8, "burst_src": "largest cooking burst 13.0 to 13.1 kW less the 3.27 kW share (D-512, DR-54)",
 "new_peak_kW": {"always": 1.10, "shed": 1.80, "src": "E-538 peaks; they share the cooking limit, so they never add to a burst"},
 "heat": {"printed_peak_kW": 315.2, "radiator_m2_at_316_7": [817, 1480], "loss_inside_base": 0.0339, "station_loss_per_bus_kW": 0.0466, "t_per_kW": {"moon": 0.102, "mars": 0.146}, "src": "E-060; loss inside the base 1 / 0.9672 - 1 (E-156); converter station 4.27 kW per 91.6 kW delivered, cooled by the base loop (D-204); equivalent mass of heat E-156 (Moon 102 kg a kW) and BVAD (Mars 146)"},
 "earth": {"cop": 2.52, "fan_share": 0.0198, "printed": {"heat": 296.1, "chiller": 117.6, "condenser": 413.7, "each": 148.0, "site": 421.9}, "src": "E-488 method (D-202, D-409); fan share 8.2 / 413.7"},
 "main": {"printed_kW": 357.0, "volt": 152, "factor": 1.25, "thin_air": 0.886, "breaker_A": 4000, "src": "D-205"},
 "food": {"reserve_kg": {"moon": 2000, "mars": 2000, "mars_collapse_extra": 500}, "stay_d": 514, "gap_d": 171.2, "margin_d": 30, "src": "DR-36, DR-173, E-453, E-200"},
 "printed": {"one_out_robots": [80.8, 82.9], "one_out_paused": 84.0, "two_out": 48.8, "one_left": 13.5, "src": "D-201 Rev GK, E-216"}}
B = {
 "_about": "E-540: is there a second way to stop smoke in every duct, and does it do harm? (ledger question Q-2185)",
 "ducts": [
  ["growth room supply A-Gn-04", 4, "DMP-Gn-02", "XV-Gn-32"], ["growth room return A-Gn-03", 4, "DMP-Gn-01", "XV-Gn-31"],
  ["commons supply A-C1-09", 1, "", "XV-C1-31"], ["commons return A-C1-10", 1, "", "XV-C1-32"], ["commons exhaust A-C1-01", 1, "DMP-C1-01", "XV-C1-33"],
  ["corridor supply A-SP-01, each piece", 3, "DMP-SP-01 to -03", "XV-SP-11 to -13"], ["corridor return A-SP-02, each piece", 3, "", "XV-SP-14 to -16"], ["corridor return to the habitat", 1, "DMP-SP-04", ""]],
 "ducts_src": "D-310, D-500, D-501, D-700 Rev GK. First name: shuts on smoke. Second: pressure-tight, shut by a spring, told to shut only on loss of pressure (SF-14, SF-35). DMP-C1-03 on A-C1-09 is a flow damper with no smoke order. XV-SP-11 to -13 sit on the supply line and -14 to -16 on the return line by their positions on D-700",
 "flow_m3_h": {"room": 180, "commons": 670, "src": "D-310 (DR-209), D-100 (DR-94)"},
 "act_s": {"detect": 30, "valve": 5, "crew_by_hand": 300, "src": "[CL]; no maker or test"},
 "leak": {"m3_s_m2_at_1kPa": 0.0406, "duct_d_m": 0.25, "src": "SRC-456: class I smoke damper, 8 cfm a square foot at 4 in of water (1 kPa); duct about 0.25 m [CL]"},
 "room": {"m3": {"growth room": 743, "commons": 697}, "free": 0.7, "P_kPa": 56.5, "src": "E-475, D-400"},
 "fire_kW": [1, 5, 20], "fire_src": "[CL]: smouldering cable, wastebasket corner, a rack of trays", "gamma": 1.4,
 "hatch": {"lever_ok_kPa": 17.0, "after_valve_kPa": 0.93, "relief_kPa": 16.5, "src": "E-480, E-518: the air valve beside the hatch still opens by its lever at 17 kPa; relief lifts at 73.0 (D-620) over 56.5"},
 "leave_s": 300, "leave_src": "longer than the slow time to leave one room in E-475 (about 3 minutes)",
 "crew": {"n": 15, "co2_kg_h_each": 0.0433, "limit_kPa": 0.4, "src": "1.04 kg a day each (BVAD); 0.4 kPa is 3 mmHg, NASA's 1 hour average (E-189 list)"},
 "parts_kg": {"switch and wire per duct pair": 0.4, "src": "[CL]"}}
json.dump(A, open("inputs_E539.json", "w"), indent=1, ensure_ascii=False); json.dump(B, open("inputs_E540.json", "w"), indent=1, ensure_ascii=False)
