# ---------------- D-207 Protection, fault currents and coordination (DR-59, E-153) ----------------
_F = json.load(open("../E154/rerun_e153/results_E153_rerun.json")); _S = json.load(open("../E154/rerun_e153/settings_E153_rerun.json")); _s = ["E-153", "E-154"]
sh = S("D-207"); sh.scale = "Not to scale"
head(sh, "Bolted-fault currents at 160 V dc with the ride-through batteries behind converters (DR-60), what each breaker must break, and the relay grading that keeps a feeder fault to its own feeder (DR-59).")
_mx, _mn = _F["max"]["nodes"], _F["min"]["nodes"]
_fe = [k for k in _mx if "far end" in k]
_rows = [("MDP-01 bus", f0(_mx["MDP-01 bus"]), f0(_mn["MDP-01 bus"])), ("ESB-01 bus", f0(_mx["ESB-01 bus"]), f0(_mn["ESB-01 bus"])), ("ESB-02 bus", f0(_mx["ESB-02 bus"]), f0(_mn["ESB-02 bus"])),
         ("Far end of any module feeder", f"{f0(min(_mx[k] for k in _fe))} to {f0(max(_mx[k] for k in _fe))}", f0(min(_mn[k] for k in _fe))),
         ("Converter station alone", f0(_F["max"]["Is_A"]), f0(_F["min"]["Is_A"]))]
y1 = sh.table(0.45, 9.75, ["Fault location", "Maximum (A)", "Minimum (A)"], _rows, [2.6, 1.3, 1.1], src_rows=[_s] * 5, size=6.0, rowh=0.158, title="Fault currents (E-153)")
_r1 = [("Main and bus feeders: MasterPact NW dc, N version", "35", f1(_mx["MDP-01 bus"] / 1000), "pass"), ("Same, H version", "85", f1(_mx["MDP-01 bus"] / 1000), "pass"),
       ("Module feeders: ComPacT NSX dc", "36", f1(_mx["ESB-01 bus"] / 1000), "pass")]
y2 = sh.table(0.45, y1 - 0.4, ["Breaker", "Breaking capacity (kA)", "Maximum fault (kA)", "Result"], _r1, [2.6, 1.5, 1.1, 1.1], src_rows=[_s] * 3, size=6.0, rowh=0.158, title="Can each breaker break it")
_r2 = [("500 A and 600 A feeders, lowest magnetic version", "2,160", f0(min(_mn[k] for k in _fe)), "pass"), ("500 A and 600 A feeders, highest magnetic version", "4,320", f0(min(_mn[k] for k in _fe)), "pass"),
       ("Feeders up to 320 A", "2,304", f0(min(_mn[k] for k in _fe)), "pass")]
y3 = sh.table(0.45, y2 - 0.4, ["Feeder breakers", "Needed for a fast trip (A)", "Minimum fault (A)", "Result"], _r2, [2.6, 1.5, 1.1, 1.1], src_rows=[_s] * 3, size=6.0, rowh=0.158, title="Does it trip fast")
_E5 = json.load(open("../E155/results_E155.json")); _b = _E5["R2_R3_bond_strap"]
_r5 = [("First fault to structure", "alarm only, no trip"), ("Insulation alarm, each monitor (kOhm)", f0(_E5["R1"]["alarm_ohm"] / 1000)), ("Insulation pre-warning (kOhm)", f0(_E5["R1"]["prewarning_ohm"] / 1000)),
       ("Bonding at each hatch: two aluminium straps (mm2 each)", "120"), ("Second-fault loop, worst feeder (mOhm)", f"{f1(_b['loop_ohm'] * 1000)} of {f1(_b['budget_ohm'] * 1000)} allowed"),
       ("Touch voltage between bonded parts, worst (V)", f0(_b["touch_V_between_bonded_parts"])), ("Arc-fault trip, arcs up to 375 W (s)", f2(_E5["R4"][0]["set_s"])), ("Arc-fault trip, larger arcs, energy limit (J)", f0(_E5["R4"][-1]["energy_J_at_set"]))]
y6 = sh.table(0.45, y3 - 0.4, ["Unearthed system setting (E-155)", "Value"], _r5, [3.9, 2.2], src_rows=[["E-155"]] * len(_r5), size=6.0, rowh=0.158, title="Insulation monitoring, bonding and arc-fault settings")
R184 = json.load(open("../E184/results_E184.json")); _s184 = ["E-184"]
_rv = [("MDP-01 steady band, held by the converter station (V)", f"{R184['K1']['mdp_V'][0]:.1f} to {R184['K1']['mdp_V'][1]:.1f}"), ("Lowest panel input, worst feeder (V)", f"{R184['K1']['panel_min_V']:.1f}"),
       ("Panel converter input range (V)", "136 to 176"), ("Panel converter output (V)", "117.6 to 122.4"), ("Transfer starts: bus below 85% for (s)", "0.5"),
       ("Open transition: dead time before backup closes (s)", "0.1"), ("Transfer blocked after a bus relay trip", "yes (lockout)"), ("Retransfer after stable main power (min)", "5"), ("Main relay undervoltage permissive (V)", "112")]
y7 = sh.table(0.45, y6 - 0.4, ["Voltage bands and transfer (E-184)", "Value"], _rv, [3.9, 2.2], src_rows=[_s184] * len(_rv), size=6.0, rowh=0.158, title="Bus regulation and transfer settings")
_rr = []
for r in _S["relays"]:
    _rr.append((r["relay"].split(" (")[0], r["relay"].split(" (")[1].rstrip(")"), f0(r["long_time_pickup_A"]), f0(r["short_time_pickup_A"]) if r["short_time_pickup_A"] else "with undervoltage", f2(r["delay_s"])))
y4 = sh.table(7.0, 9.75, ["Relay", "Trips the breaker on", "Overload pick-up (A)", "Short-time pick-up (A)", "Delay (s)"], _rr, [1.1, 2.3, 1.2, 1.3, 0.7], src_rows=[_s] * len(_rr), size=6.0, rowh=0.158, title="Protection relays (DR-59)")
_g = [("1", "Feeder breaker ComPacT NSX dc, magnetic trip", "at once"), ("2", "Bus feeder and backup feeder relays", "0.10"), ("3", "Main relay, with bus undervoltage", "0.20"), ("4", "Converter station current limit, then trip", "0.40")]
y5 = sh.table(7.0, y4 - 0.4, ["Step", "Device", "Waits (s)"], _g, [0.5, 4.0, 1.1], src_rows=[_s] * 4, size=6.0, rowh=0.158, title="Time grading: the nearest device clears first")
yn = notes(sh, 7.0, y5 - 0.3, [
    ("MasterPact NW dc trip units give an instantaneous trip only: no overload function and no time delay. So relays with dc current sensors trip the main, bus and backup feeder breakers through their shunt trips, adding overload and delayed short-time protection (DR-59).", _s),
    ("Every source is current-limited: the converter station and, since DR-60, the ride-through batteries, which connect through converters. A fault anywhere draws about 5.5 to 8.5 kA, so current alone cannot tell a near fault from a far one, and the grading uses time.", _s),
    ("With one reactor unit out, a main-bus fault can be only a little above the main's peak load, so the main relay also needs the bus voltage to collapse before it trips.", _s),
    ("Set each breaker's own instantaneous trip at its highest setting, as a backup above the graded delays. With the batteries behind converters the N version of the main and bus breakers, rated 35,000 A, is enough (E-154).", _s),
    ("Bolted faults only; arcing faults are smaller and are caught by the arc-fault detectors on D-200 and D-210, set at a quarter of the photovoltaic arc-fault standard trip limit for the 34% oxygen cabin (E-155).", _s),
    ("The system is unearthed: a first fault to structure only alarms; a second fault on the other pole becomes a short circuit through the bonding and clears like a feeder fault. Settings are planning values until tested in cabin air.", ["E-155"])], w=7.0, size=6.2)
sh.hold(7.0, yn - 0.2, "Protection relay product, dc current sensors and shunt-trip wiring", "OI-98", ha="left")
sh.hold(8.3, yn - 0.2, "Breaker short-time withstand and top instantaneous setting (maker)", "OI-98", ha="left")
sh.hold(9.6, yn - 0.2, "Converter station trip delay coordinated above the main relay", "OI-98", ha="left")
sh.hold(10.9, yn - 0.2, "Arc-fault and insulation settings tested in cabin air (series and parallel arcs, aluminium joints)", "OI-98", ha="left")
save(sh, "D-207_Protection_and_coordination", holdpos=(0.45, 2.1), holdw=[0.6, 5.2, 0.7], keypos=None, keycols=1)
