# ---------------- D-205 Feeder, breaker and main bus schedule (aluminium at 160 V dc, DR-57; layout DR-58; E-150, E-151) ----------------
R151 = json.load(open("../E485/tables/E151.json")); C151 = R151["options"]["C_as_drawn"]; I151 = json.load(open("../E485/tables/E151_in.json"))   # E-344: G1, G2 essential feeders at the E-180 freeze case   # E-340 bigger crop plan; E-342 main load re-totalled
F150 = json.load(open("../E485/tables/E150.json")); s150 = ["E-150", "E-485"]; s151 = ["E-151", "E-485"]
sh = S("D-205"); sh.scale = "Not to scale"
head(sh, "Feeder cables, breakers, the main bus and panel converters for the 160 V dc distribution (D-200, D-210), sized for the 56.5 kPa cabin. Aluminium feeders (DR-57); routes from the D-206 layout (DR-58).")
def kc(s): return f"{s} kcmil" if s.isdigit() and int(s) >= 250 else f"{s} AWG"
SEC = {"01": "normal", "02": "essential A", "03": "essential B"}
ORDER = [("E-HAB-01", "main PWR-HAB to MDP-01", "PWR-HAB", "MDP-01"), ("E-ATS-01", "MDP-01 to ATS-01", "MDP-01", "ATS-01"), ("E-ATS-02", "MDP-01 to ATS-02", "MDP-01", "ATS-02"),
         ("E-BKP-01", "BKP-HAB to ATS-01", "BKP-HAB", "ATS-01"), ("E-BKP-02", "BKP-HAB to ATS-02", "BKP-HAB", "ATS-02")]
for g in ("G1", "G2", "G3", "G4"):
    for k, src in (("01", "MDP-01"), ("02", "ESB-01"), ("03", "ESB-02")):
        ORDER.append((f"E-{g}-{k}", f"E-{g}-{k}", src, f"PNL-{g} {SEC[k]}"))
ORDER.append(("E-C1-01", "E-C1-01", "MDP-01", "PNL-C1"))
rows = []
for tg, key, fr, to in ORDER:
    r = C151["runs"][key]; amp = I151["amp75_al"][r["size"]] * r["sets"] * I151["k_cable"]
    rows.append((tg, fr, to, f1(r["kW"]), str(r["A"]), str(r["breaker_A"]), f"{r['sets']} x {kc(r['size'])}", f0(amp), f1(r["L_m"]), f2(r["vd_pct"]), f1(r["kg"])))
R177 = json.load(open("../E340/results_E177_P10.json"))["R2"]
for _k, _fr in (("E-C1-01", "MDP-01"), ("E-C1-02", "ESB-01"), ("E-C1-03", "ESB-02")):
    _r = R177[_k]; _amp = I151["amp75_al"][_r["size"]] * _r["sets"] * I151["k_cable"]
    _row = (_k, _fr, "PNL-C1" + ("" if _k == "E-C1-01" else (" essential A" if _k == "E-C1-02" else " essential B")), f1(_r["kW"]), str(_r["A"]), str(_r["breaker_A"]), f"{_r['sets']} x {kc(_r['size'])}", f0(_amp), f1(_r["L_m"]), f2(_r["vd_pct"]), f1(_r["kg"]))
    if _k == "E-C1-01": rows[[r[0] for r in rows].index("E-C1-01")] = _row
    else: rows.append(_row)
D69 = json.load(open("../E180/results_DR69.json")); _R344 = json.load(open("../E485/tables/DR69.json")); D69 = dict(D69, rows=_R344["rows_P10"], feeders=_R344["feeders_P10"]);    D70 = json.load(open("../E181/results_DR70.json")); X182 = json.load(open("../E182/results_impl_E182.json")); E349 = json.load(open("../E349/results_E349.json"))   # E-349: electrical mass on the bigger plan
for _k, _r in D69["feeders"].items():
    _i = [r[0] for r in rows].index(_k); _amp = I151["amp75_al"][_r["size"]] * _r["sets"] * I151["k_cable"]
    rows[_i] = (_k, rows[_i][1], rows[_i][2], f1(_r["kW"]), str(_r["A"]), str(_r["breaker_A"]), f"{_r['sets']} x {kc(_r['size'])}", f0(_amp), f1(_r["L_m"]), f2(_r["vd_pct"]), f1(_r["kg"]))
_g4 = R488["g4"]["each_feeder"]; _i4 = [r[0] for r in rows].index("E-G4-01"); _o4 = rows[_i4]; _kg4 = float(_o4[-1]) * 600 / 1500; _vd4 = float(_o4[9]) * 0.5 * 1500 / 600   # E-488 (F5): 3 x 500 kcmil becomes two feeders of 2 x 300, half the current each
rows[_i4:_i4 + 1] = [(t, _o4[1], f"PNL-G4 normal, {p}", f1(_g4["kW"]), str(_g4["amps"]), str(_g4["breaker"]), "2 x 300 kcmil", f0(_g4["rating"]), _o4[8], f2(_vd4), f1(_kg4)) for t, p in (("E-G4-01", "half 1"), ("E-G4-04", "half 2"))]
for _k, (_lo, _ln) in json.load(open("../E558/inputs_E558.json"))["cables_m"]["v"].items():   # E-558: six routes as they lie in the 3D model
    _i = [r[0] for r in rows].index(_k); _o = rows[_i]; rows[_i] = (*_o[:8], f1(_ln), f2(float(_o[9]) * _ln / _lo), f1(float(_o[10]) * _ln / _lo))
AL_KG = sum(float(r[-1]) for r in rows)
_f8 = json.load(open("../E538/results_E538_A1.json"))["power"]["freezers"]; _c3 = [r for r in rows if r[0] == "E-C1-03"][0]; _ampS = _c3[7]; rows.append(("E-CI-01", "MDP-01", "CO2 freezers (Mars)", "1.8", f"{_f8['peak_A']:.0f}", str(_f8["breaker_A"]), "1 x 4 AWG", _ampS, "15.0", f2(json.load(open("../E539/results_E539_A1.json"))["R7"]["drop_pct"]["15.0"]), f1(float(_c3[10]) * 15 / 29.5)))   # E-539: Mars only, beside the habitat end [CL]
yt = sh.table(0.45, 9.8, ["Line", "From", "To", "Peak load (kW)", "Current (A)", "Breaker (A)", "Aluminium conductor, each pole", "Rating in cabin (A)", "Route (m)", "Voltage drop (%)", "Mass (kg)"], rows,
              [0.75, 0.75, 1.3, 0.85, 0.72, 0.72, 1.7, 1.0, 0.65, 0.9, 0.65], src_rows=[(s151 + ["E-180", "DR-69"]) if r[0] in D69["feeders"] else s151 for r in rows[:-3]] + [s151 + ["E-177"]] * 3, size=6.0, rowh=0.152, title="Main, bus and module feeders (E-150 rules, E-151 layout, DR-57, DR-58)")
M = _ROOMT("E342"); wp = C151["R1"]["worst_path"]   # E-342 (OI-439): E-150 total with the E-177 commons feeder
yt2 = sh.table(0.45, yt - 0.4, ["Item", "Value"], [
    ("MDP-01 main bus peak load (kW)", f1(M["kW"])), ("The same with every load of E-561 and E-567 (kW / A)", (lambda q: f"{q['main_kW']:.1f} / {q['main_A']:.0f}")(E61["R7"])), ("MDP-01 peak current (A)", str(M["A"])), ("MDP-01 main breaker frame (A)", str(M["main_breaker_A"])),
    ("Each essential bus, whole non-lighting load (kW)", f1(I151["bus_kW"])), ("Each essential bus breaker (A)", str(C151["runs"]["MDP-01 to ATS-01"]["breaker_A"])),
    ("Worst path, entry to panel, voltage drop, at most (%)", f2(json.load(open("../E558/judged_final.json"))["report"]["worst voltage drop"])), ("Aluminium, all lines above, with insulation (kg)", f1(AL_KG))],
    [3.6, 1.2], src_rows=[s150 + ["E-177", "E-342"], ["E-539"]] + [s150 + ["E-177", "E-342"]] * 2 + [s151, s151, s151, s151], size=6.0, rowh=0.158, title="Buses and totals (MDP-01 with the E-177 commons feeder, E-342)")
D68 = json.load(open("../E179/results_DR68.json")); s179 = ["E-179", "DR-68"]
yt3 = sh.table(5.6, yt - 0.4, ["Panel", "Normal (kW)", "Section A (kW)", "Section B (kW)", "Diode OR (A)"], [(f"PNL-{g}", f1(r["normal_kW"]), f1(r["A_kW"]), f1(r["B_kW"]), f"{r['dor_A']}") for g, r in D69["rows"].items()], [0.62, 0.72, 0.8, 0.8, 0.72], src_rows=[s179 + ["E-485"]] * 5, size=6.0, rowh=0.158, title="Panel converters, one per section (DR-68, DR-69, E-485)")
yn = notes(sh, 9.6, yt - 0.3, [
    ("Loads are on the refitted crop plan (DR-87, E-482, E-485). The G1 and G2 essential feeders and section converters carry the E-180 freeze case (DR-69).", ["E-482", "E-485", "DR-69"]),
    ("Current = peak load / 152 V (160 V less 5%). Breaker = next standard rating (NEC 240.6) at or above 125% of the current, raised for the thin air (0.3% per 100 m above 1,000 m: factor 0.886).", s150),
    ("Conductor rating = NEC Table 310.16 aluminium 75 degC column x 0.85 for 56.5 kPa (cabin pressure is like 4,800 m altitude; a published cable table gives 90% at 4,000 m). It must reach the breaker rating.", s150),
    ("Essential feeders A and B are each sized for the whole non-lighting load of their module, and each essential bus with its transfer switch and both its supplies for the whole non-lighting load of all four rooms, so either bus can carry it alone (DR-16).", s151),
    ("Routes follow D-206 (DR-58): MDP-01 and ESB-01 in spine segment 1, ESB-02 in segment 3, E-BKP-02 through the far-end connector; 5 m inside each module, 2 m risers between cabinets, 20% slack. Six routes are measured on the 3D model since Rev GR (E-558). Every path from entry to panel stays under 3% (NEC 215.2 note). Cables behind the growth room panels: D-424.", s151 + ["E-558", "E-561"]),
    (f"E-HAB-01 carries {M['A']} A: as cable that is sixteen 500 kcmil conductors per pole. A bus duct was assessed and not taken: no aluminium duct reaches the rating in thin air, and it would be about twice the mass (E-164). The 64 aluminium lug joints are in the HOLD 126 tests. Lengths outside the spine (habitat connector) are not counted.", s151 + ["E-164"]),
    ("Aluminium joints: compression lugs rated for aluminium, oxide-inhibiting compound, torque marks checked at each maintenance visit; no aluminium below 4 AWG (DR-57).", ["DR-57"]),
    ("Arc-fault detection and insulation monitoring stay as D-200; at 160 V dc the switches stay within today's flight-rated range (E-136).", ["E-136"]),
    ("Mass and cost tables: the power factor in the cost model covers the reactor units only, so everything from their terminals to the loads is added, with its losses. Switchboards are a component build: catalog breakers, aluminium bus and a thin aluminium enclosure, plus 30% growth (E-158). Battery packs use the ISS battery packaging factor; converters stay at a commercial 1.8 kg per kW, the middle of three looks (E-159). Electrical lines are on the bigger crop plan (E-349); heat-rejection losses and the other ESM lines are still the earlier plan; the whole-base lines add what had been left out; gear not weighed up yet is not in them (E-489, OI-599).", ["E-156", "E-158", "E-159", "E-349"])], w=6.8, size=6.2)
sh.hold(9.6, yn - 0.2, "Aluminium termination qualification for the thin oxygen-rich cabin (lugs, creep, joint arcing)", "OI-98", ha="left")
R156 = json.load(open("../E156/results_E156.json")); IT = R156["items_kg"]; MB = R156["moon|B2"]; s156 = ["E-156"]
R158 = json.load(open("../E158/results_E158.json")); sw = R158["R5"]["final_kg"]; R159 = json.load(open("../E159/results_E159.json")); D63 = json.load(open("../E348/results_DR106.json")); bat = 2 * D63["pack_kg_each"]; R160 = json.load(open("../E348/results_E160_n10.json")); bays = 2 * R160["R4"]["kg_each"]["moon"]
def kg(k): return f"{IT[k]['kg']:,.0f}"
hw = MB["hardware_kg"] - IT["switchgear"]["kg"] + sw - IT["ride_through_batteries"]["kg"] + bat + bays + E349["converters_added_kg_P10"] + (AL_KG - IT["habitat_cable"]["kg"]) + D70["enclosure_added_kg"] + X182["added_kg"]
yt4 = sh.table(0.45, yt2 - 0.4, ["Electrical hardware, Moon base", "Mass (kg)", "Source"], [
    ("Ride-through battery packs (2, ten strings, DR-106; ISS packaging)", f"{bat:,.0f}", "DR-106"), ("Battery bays EB-01, EB-02, shell and insulation", f"{bays:,.0f}", "E-160"), ("Ride-through converters (2)", kg("ride_through_converters"), "E-156"),
    ("Panel converters, one per section, 15 units (DR-68, DR-69)", f"{E349['panel_converters_kg_P10']:,.0f}", "E-349"), ("Feeder cable, aluminium (lines above)", f"{AL_KG:,.0f}", "E-151"),
    ("Switchboards MDP-01, ESB-01, ESB-02, five panels (30% growth; DR-70)", f"{sw + D70['enclosure_added_kg'] + X182['added_kg']:,.0f}", "E-158"),
    ("Bonding straps, 7 hatches", kg("bond_straps"), "E-155"), ("Transmission cable, four units", kg("transmission_cable"), "E-136"),
    ("Base converter station (stand-in)", kg("base_station"), "E-156"), ("Total hardware", f"{hw:,.0f}", "E-349")],
    [3.9, 0.75, 0.6], src_rows=[["E-159", "E-348"], ["E-160", "E-348"], s156, ["E-179", "E-344", "E-349"], ["E-151"], ["E-158"], ["E-155"], ["E-136"], s156, ["E-160"]], size=6.0, rowh=0.158, title="Electrical mass (E-156 to E-160)")
R167 = json.load(open("../E167/results_E167.json")); R168 = json.load(open("../E168/results_E168.json")); R169 = json.load(open("../E169/results_E169.json")); R172 = json.load(open("../E172/results_E172.json")); R173 = json.load(open("../E368/results_E173_P10.json")); R175 = json.load(open("../E175/results_E175.json")); L = MB["losses"]; D61 = json.load(open("../E156/results_DR61.json"))
resolved_new(sh, "Feeders, breakers and panels re-sized (E-150, E-151)", "(E-340, E-344, E-348, E-349): see D-205, D-210")
yt5 = sh.table(5.95, yt3 - 0.4, ["Cost in equivalent system mass", "t"], [
    ("Total before (E-128)", "158.8"), ("Electrical hardware (table at left)", f"{hw / 1000:.1f}"), ("Losses: heat rejection", f"{L['thermal_t']:.1f}"),
    ("Reactor fleet, four units (DR-61)", f"{D61['fleet_t']:.1f}"), ("Per-kW power share it replaces", f"{D61['power_share_removed_t']:.1f}"),
    ("Spine fan coils, as first sized (E-168, E-169)", f"{R168['R3']['moon']['row_t'] + R169['R6']['moon']['delta_t']:.1f}"), ("Emergency loop outside half, radiator growth (E-172, E-173)", f"{R172['R4']['worst_t'] + R173['R3']['added_t']:.1f}"), ("Sum of these lines, Moon / Mars", f"{E349['moon_total_t']:.1f} / {E349['mars_total_t']:.1f}"), ("Whole base, all weighed lines, Moon (register v1.30)", "{:.0f} to {:.0f}".format(*json.load(open("../E568/register_total.json"))["moon_t"])), ("Whole base, all weighed lines, Mars (register v1.30)", "{:.0f} to {:.0f}".format(*json.load(open("../E568/register_total.json"))["mars_t"]))],
    [2.6, 0.9], src_rows=[["E-128"], ["DR-63"], s156, ["DR-61"], ["DR-61"], ["E-168", "E-169"], ["E-172", "E-173"], ["E-173", "E-175", "E-349"], ["E-489"], ["E-489"]], size=6.0, rowh=0.158, title="Electrical and reactor cost (ESM, E-156 to E-175)")
sh.hold(9.6, yn - 0.45, "Space-qualified converters at this power; maker check of the switchboard build (mass)", "OI-252", ha="left")
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); sh.t(11.75, 10.47, "per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
rows5 = [(k, f"{v['kW']:g}", f"{v['A']:g}", str(v["breaker"]), v["wire"], f"{v.get('drop_pct', 0):.2f}" if "drop_pct" in v else "") for k, v in R490["feeders"].items()]
sh.table(10.75, 9.8, ["Safety feeders (E-490; board loads HOLD 22)", "kW", "A", "Breaker (A)", "Conductor", "Drop (%)"], [(r[0].replace("CB-ESB-17 feed (E-SYSA-02, E-SYSB-02)", "E-SYSA-02, E-SYSB-02 (CB-ESB-17)"),) + r[1:] for r in rows5], [2.45, 0.45, 0.5, 0.7, 1.15, 0.6], src_rows=[["E-490"]] * len(rows5), size=6.0, rowh=0.158, title=None)
save(sh, "D-205_Feeder_and_breaker_schedule", holdpos=(0.45, 2.1), holdw=[0.6, 5.2, 0.7], keypos=None, keycols=1)
