# ---------------- Earth twin sheets (E-138): D-407 chamber, D-408 crew lock, D-409 cooling ----------------
E138 = json.load(open("../E138/results_E138.json")); s138 = ["E-138"]; C1 = json.load(open("../E331/results_E331.json"))["R1"]; s331 = ["E-331"]; C2 = E138["R2"]; C3 = E138["R3"]  # Rev EH: chamber R1 from E-331 (HOLD 160)
# D-407 chamber elevation and section
sh = S("D-407"); sh.scale = "Not to scale"; head(sh, "Earth twin only: the vacuum-rated steel chamber VC-E-01 that holds the one true-pressure growth room. Elevation (left) and cross-section (right). Not to scale.")
x0, x1, yc = 1.6, 7.8, 7.6
sh.ax.add_patch(Rectangle((x0, yc - 0.9), x1 - x0, 1.8, fc="#f4f6f7", ec="k", lw=1.2, zorder=4))
from matplotlib.patches import Ellipse, Circle
sh.ax.add_patch(Ellipse((x0, yc), 0.7, 1.8, fc="#f4f6f7", ec="k", lw=1.2, zorder=3)); sh.ax.add_patch(Ellipse((x1, yc), 0.7, 1.8, fc="#f4f6f7", ec="k", lw=1.2, zorder=3))
for i in range(14):
    xx = x0 + 0.25 + i * (x1 - x0 - 0.5) / 13; sh.ax.plot([xx, xx], [yc + 0.9, yc + 1.02], color="#566573", lw=1.4, zorder=5); sh.ax.plot([xx, xx], [yc - 1.02, yc - 0.9], color="#566573", lw=1.4, zorder=5)
sh.t(4.7, yc + 0.25, "VC-E-01", size=7, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(4.7, yc + 0.07, "steel shell, T rings outside every 1.0 m", size=6, ha="center", role="ref", in_symbol=True)
sh.t(4.7, yc - 0.1, "growth room inside, as a flight room (D-400)", size=6, ha="center", role="ref", in_symbol=True)
for xs, tg in ((2.9, "SD-E-01"), (6.5, "SD-E-02")):
    sh.ax.add_patch(Rectangle((xs - 0.45, yc - 1.45), 0.9, 0.5, fc="#d5dbdb", ec="k", lw=0.8, zorder=5))
    sh.t(xs, yc - 1.62, tg, size=6.5, weight="bold", ha="center", role="tag"); sh.t(xs, yc - 1.78, "saddle, anchored", size=6, ha="center", role="ref")
sh.ax.plot([0.6, 8.6], [yc - 1.45, yc - 1.45], color="k", lw=1.0, zorder=3)
resolved_new(sh, "Earth chamber VC-E-01 length for the longer growth room (DR-88)", "(E-331): lengthened to hold the room, see D-407"); sh.dim(x0, yc + 1.25, x1, yc + 1.25, f"{C1['length_m']} m cylinder for the {C1['room_cyl_m']} m room (DR-88, E-331)", src=s331) if hasattr(sh, "dim") else sh.t(3.6, yc + 1.25, f"{C1['length_m']} m cylinder for the {C1['room_cyl_m']} m room (DR-88, E-331)", size=6, role="ref", src=s331)
sh.sym("box", x0 - 0.75, yc - 0.2, tag="AL-E-01", tag_pos=None, w=0.75, h=0.6, allow_text_over=True, ref=True); sh.t(x0 - 0.75, yc - 0.17, "AL-E-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(x0 - 0.75, yc - 0.65, "crew lock (D-408)", size=6, ha="center", role="ref")
for xx in (3.6, 5.8): sh.ax.add_patch(Circle((xx, yc + 0.55), 0.12, fc="#d6eaf8", ec="k", lw=0.8, zorder=6))
sh.t(4.7, yc + 0.55, "0.6 m viewports", size=6, ha="center", va="center", role="ref", in_symbol=True)
sh.t(x1 - 0.3, yc + 1.32, "RV-E-01", size=6.5, weight="bold", role="tag"); sh.t(x1 - 0.3, yc + 1.17, "150 mm emergency repress valve", size=6, role="ref")
cx, cy, r = 9.9, 7.6, 0.95
sh.ax.add_patch(Circle((cx, cy), r, fc="#f4f6f7", ec="k", lw=1.3, zorder=4)); sh.ax.add_patch(Circle((cx, cy), r + 0.08, fill=False, ec="#566573", lw=1.0, ls=(0, (2, 2)), zorder=4))
sh.ax.plot([cx - 0.82, cx + 0.82], [cy - 0.45, cy - 0.45], color="k", lw=1.0, zorder=5); sh.t(cx, cy - 0.38, "floor", size=6, ha="center", role="ref", in_symbol=True)
sh.t(cx, cy + 0.12, "section", size=6.5, weight="bold", ha="center", role="ref", in_symbol=True); sh.t(cx, cy - 1.25, "7.64 m inside; liner on frames", size=6, ha="center", role="ref")
sh.hold(4.7, 9.35, "Chamber design to the pressure-vessel code: rings, heads, openings, welds", "OI-203", ha="center")
sh.hold(4.7, 5.3, "Saddle and anchor design, geotechnical check of bearing", "OI-243", ha="center")
rows = [("Inside diameter (m)", "7.64", "E-118"), ("Steel shell, full vacuum (mm)", "10.3", "E-118"), ("Outside over rings (m)", "8.00", "E-118"),
        ("Cylinder length (m)", f"{C1['length_m']}", "E-331"), ("Ring tee, web x flange (mm)", "160 x 8, 100 x 12", "E-118"), ("Ring spacing (m)", "1.0", "E-098"),
        ("Weight with interior (t)", f"{C1['W_t']}", "E-331"), ("Gas volume (m3)", f"{C1['gas_m3']:.0f}", "E-331"), ("Bearing on two 6 m2 saddles (kPa)", f"{C1['bearing_kPa']}", "E-331"),
        ("Presumptive bearing limit (kPa)", "72", "E-098"), ("Seismic lateral force, design (kN)", f"{C1['lateral_kN']:.0f}", "E-331"),
        ("Outside pressure on the shell, operating (kPa)", "43.6", "E-094"), ("Viewport, flat acrylic (mm)", "37", "E-098"), ("Hatch, 1.0 m flat steel (mm)", "15", "E-098")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Chamber basis")
notes(sh, 11.0, 7.0, [(f"The chamber holds a whole growth room, racks, work area and tier (E-138). DR-88 lengthened the room to {C1['room_cyl_m']} m, so the chamber is now {C1['length_m']} m by E-138's rule (room rounded up to 0.1 m), {C1['added_vs_13_6_t']} t heavier, ground load {C1['bearing_kPa']} kPa against a 72 kPa limit (E-331, E-098).", s331 + ["E-098"]),
  ("Outside air crushes this shell, so it is ring-stiffened steel; flight rooms hold the same air from inside with thin aluminium (E-094).", ["E-094"]),
  ("Every hatch opens toward its higher-pressure side, so pressure seats it (E-098).", ["E-098"]),
  ("Concept sizes only: a licensed engineer designs and stamps the chamber and saddles.", [])], w=5.6)
save(sh, "D-407_Earth_chamber_and_saddles", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)

# D-408 crew lock and breathing system
sh = S("D-408"); sh.scale = "Not to scale"; head(sh, "Earth twin only: crew lock AL-E-01 between the building and the true-pressure room. Oxygen by mask (DR-35); mask exhaust goes overboard.")
y0 = 7.4
sh.sym("box", 1.4, y0, tag="BLD-E-01", tag_pos=None, w=1.6, h=1.8, allow_text_over=True, ref=True); sh.t(1.4, y0 + 0.05, "Building", size=7, weight="bold", ha="center", role="ref", in_symbol=True); sh.t(1.4, y0 - 0.12, "normal air, 100.1 kPa", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 4.5, y0, tag="AL-E-01", tag_pos=None, w=2.8, h=1.6, allow_text_over=True); sh.t(3.2, y0 + 0.62, "AL-E-01 crew lock", size=7, weight="bold", role="tag", in_symbol=True); sh.t(3.2, y0 + 0.46, "7.9 m3, two people", size=6, role="ref", in_symbol=True)
sh.sym("box", 8.2, y0, tag="VC-E-01", tag_pos=None, w=1.8, h=1.8, allow_text_over=True, ref=True); sh.t(8.2, y0 + 0.05, "VC-E-01 true room", size=7, weight="bold", ha="center", role="ref", in_symbol=True); sh.t(8.2, y0 - 0.12, "56.5 kPa, 34% oxygen", size=6, ha="center", role="ref", in_symbol=True)
for x, tg, lab in ((3.1, "HT-E-01", "outer hatch"), (5.9, "HT-E-02", "inner hatch")):
    sh.ax.add_patch(Rectangle((x - 0.06, y0 - 0.55), 0.12, 1.1, fc="#bdc3c7", ec="k", lw=0.8, zorder=6))
    sh.t(x, y0 - 1.0, tg, size=6.5, weight="bold", ha="center", role="tag"); sh.t(x, y0 - 1.16, lab, size=6, ha="center", role="ref")
sh.sym("box", 4.5, 9.4, tag="O2-E-01", tag_pos=None, w=2.0, h=0.45, allow_text_over=True); sh.t(4.5, 9.44, "O2-E-01 oxygen supply", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(4.5, 9.29, "cylinders and regulator, outside", size=6, ha="center", role="ref", in_symbol=True)
sh.line("O2", [(4.5, 9.17), (4.5, y0 + 0.39)], "O2-AL-01", label_pos=(4.43, 8.6), ha="right")
sh.sym("box", 4.5, y0 + 0.21, tag="MSK-E-01", tag_pos=None, w=1.4, h=0.34, allow_text_over=True); sh.t(4.5, y0 + 0.24, "MSK-E-01 mask manifold", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(4.85, y0 + 0.5, "two masks and a spare", size=6, ha="left", role="ref", in_symbol=True)
sh.sym("box", 4.5, 5.3, tag="VP-E-01", tag_pos=None, w=1.8, h=0.45, allow_text_over=True); sh.t(4.5, 5.34, "VP-E-01 vacuum pump", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(4.5, 5.19, "100 m3/h, to outside", size=6, ha="center", role="ref", in_symbol=True)
sh.line("A", [(4.0, y0 - 0.8), (4.0, 5.53)], "A-AL-01", label_pos=(3.93, 6.2), ha="right")
sh.t(3.93, 6.02, "pump-down", size=6, ha="right", role="ref")
sh.line("A", [(5.0, y0 + 0.04), (5.0, 5.53)], "A-AL-02", label_pos=(5.07, 6.2), ha="left")
sh.t(5.07, 6.02, "mask exhaust overboard", size=6, ha="left", role="ref")
sh.t(5.07, 5.88, "through a back-pressure regulator", size=6, ha="left", role="ref")
sh.sym("box", 3.75, y0 - 0.25, tag="AT-O2-E-01", tag_pos=None, w=0.95, h=0.34, allow_text_over=True); sh.t(3.75, y0 - 0.22, "AT-O2-E-01", size=6, weight="bold", ha="center", role="tag", in_symbol=True)
sh.t(3.75, y0 - 0.58, "oxygen analyzer", size=6, ha="center", role="ref")
sh.line("A", [(7.3, y0 + 0.35), (6.0, y0 + 0.35)], "A-AL-03", label_pos=(6.65, y0 + 0.42), ha="center"); sh.t(6.65, y0 + 0.62, "equalizing valve", size=6, ha="center", role="ref")
sh.t(4.6, 4.6, "Interlocks: inner hatch opens only with the lock at room pressure and masks on; alarm and pump stop above 23.5% oxygen in the lock", size=6.5, ha="center", role="ref")
sh.hold(4.6, 4.3, "Decompression procedure, prebreathe and pump-down rate (physician)", "OI-204", ha="center")
sh.hold(4.6, 4.05, "Mask type, oxygen flow and cylinder sizing", "OI-243", ha="center")
rows = [("Lock volume (m3)", "7.9", "E-098"), ("Pump-down, 100.1 to 56.5 kPa (min)", "2.7", "E-138"), ("Oxygen in the lock air at 56.5 kPa (kPa)", "11.9", "E-098"),
        ("Oxygen at sea level (kPa)", "21.3", "E-098"), ("Exploratory prebreathe (min)", "60", "E-098"), ("Lock oxygen after 60 min if masks exhaust into it (%)", f"{C3['lock_O2_fraction'] * 100:.1f}", "E-138"),
        ("Oxygen-enriched limit (%)", "23.5", "E-138"), ("Emergency repress, 150 mm valve (min)", "2.7", "E-118")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Crew lock basis")
notes(sh, 11.0, 8.15, [("Ordinary air at the room's pressure carries too little oxygen to breathe, so people wear oxygen masks from before pump-down until they are inside the 34% room (DR-35).", ["DR-35"]),
  ("Breathing pure oxygen in a closed 7.9 m3 lock would raise its oxygen to about 29% in an hour, above the 23.5% fire threshold, so the masks exhale overboard into the vacuum line, as hyperbaric chambers do (E-138).", s138),
  ("Overboard here means toward lower pressure: the vacuum pump suction, not the building, because the lock sits below outside pressure.", s138),
  ("The prebreathe time is exploratory, not a protocol; a hyperbaric or aerospace physician sets it.", ["E-098"])], w=5.6)
save(sh, "D-408_Earth_crew_lock", holdpos=(0.6, 3.4), holdw=[0.6, 4.4, 0.7], keypos=(6.7, 3.9), keycols=1)

# D-409 cooling
sh = S("D-409"); sh.scale = "Not to scale"; head(sh, "Earth twin only: chilled water for the base loop. Air-cooled chillers on warm days, the dry cooler bank pre-cools in cold weather; no water drawn (DR-34).")
for k, x in enumerate((2.0, 4.2, 6.4)):
    tg = f"CH-E-0{k + 1}"; sh.sym("box", x, 8.6, tag=tg, tag_pos=None, w=1.7, h=0.7, allow_text_over=True)
    sh.t(x, 8.7, tg, size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(x, 8.53, "air-cooled chiller, 50%", size=6, ha="center", role="ref", in_symbol=True)
    sh.line("CW", [(x, 8.25), (x, 7.12)], f"CW-CH-0{k + 1}", label_pos=(x + 0.06, 7.7), ha="left")
sh.t(4.2, 9.2, "one of the three is the spare", size=6, ha="center", role="ref")
sh.t(2.0, 9.34, "CH-E-01: standby chiller (DR-128)", size=6, ha="center", role="ref"); sh.t(2.0, 9.2, "soft start, fed from PNL-E-SB (D-202)", size=6, ha="center", role="ref")
sh.ax.plot([1.2, 9.2], [7.0, 7.0], color="#2e86c1", lw=3.0, zorder=4); sh.t(1.2, 6.8, "chilled water header, 4 degC supply", size=6.5, weight="bold", role="ref"); sh.t(5.0, 6.8, "return header runs alongside (not shown)", size=6, role="ref")
sh.sym("box", 8.6, 8.6, tag="DCB-E-01", tag_pos=None, w=1.7, h=0.7, allow_text_over=True); sh.t(8.6, 8.7, "DCB-E-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(8.6, 8.53, "dry cooler bank", size=6, ha="center", role="ref", in_symbol=True)
sh.line("CW", [(8.6, 8.25), (8.6, 7.12)], "CW-DC-01", label_pos=(8.66, 7.7), ha="left")
sh.t(8.6, 9.2, "pre-cools only; alone below -1 degC", size=6, ha="center", role="ref")
sh.line("CW", [(4.2, 6.88), (4.2, 5.62)], "CW-E-01", label_pos=(4.27, 6.1), ha="left")
sh.offsheet(4.5, 5.35, "D-320", "base coolant loop", direction="right", text=None); sh.t(4.2, 5.1, "to the base coolant loop (D-320), as TCS-HAB does on Mars", size=6, ha="center", va="top", role="ref")
sh.hold(7.0, 6.3, "Chiller selection, refrigerant and free-cooling changeover", "OI-243", ha="center")
resolved_hold(sh, "Coolant supply temperature set by the coil design (OI-101)", "OI-243", "(E-488): 4 degC, the supply the room and commons coils are sized on")
resolved_new(sh, "Earth twin loads and cooling re-sized for the bigger crop plan (DR-87)", "(E-339); re-sized for the bigger crop plan, see D-202 and D-409")   # E-339
rows = [("Heat to reject, design with harvest (kW)", r1(P10E["heat_kW"]), "E-488"), ("Coolant supply needed, as TCS-HAB (degC)", "4", "E-195, E-488"), ("Design day dry bulb (degC)", "40", "E-094"),
        ("Best a dry cooler can supply that day (degC)", f"{C2['dry_cooler_supply_on_design_day_C']:.0f}", "E-138"), ("Free cooling works below (degC)", "-1", "E-488"),
        ("Chiller efficiency at rating, 35 degC air (kW per kW)", f"{R488['twin']['cop35']}", "E-488"), ("Chiller efficiency at 40 degC air (kW per kW)", f"{R488['twin']['cop40']}", "E-488"),
        ("Chiller power, design day (kW)", r1(P10E["chiller_kW"]), "E-488"), ("Heat out of the condensers (kW)", r1(P10E["condenser_heat_kW"]), "E-488"),
        ("Each chiller (kW of cooling)", r1(P10E["unit_capacity_kW"]), "E-488"), ("Site load, design day (kW)", r1(P10E["design_day_kW"]), "E-488")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows], size=6.2, title="Earth cooling basis")
notes(sh, 11.0, 7.3, [("A dry cooler can only bring water down to a few degrees above the outside air, about 45 degC on a 40 degC day; the dehumidifying coils need water at 4 degC, as on the Moon and Mars (E-195). So the twin needs chillers; the dry coolers only pre-cool. They could carry it alone below -1 degC, colder than Fresno's design cold of -0.3 degC (E-138, E-488).", s138),
  ("The chillers are air-cooled, so DR-34 holds: no cooling tower and no water drawn from the valley.", ["DR-34"]),
  ("On a design day, with the bigger crop plan (DR-87), the chillers add about " + f"{P10E['chiller_kW']:.0f}" + " kW, making the site load about " + f"{P10E['design_day_kW']:.0f}" + " kW against " + f"{P10['connected_kW']:.0f}" + " kW for the food system alone (D-202): food system " + r1(P10["connected_kW"]) + " + harvest 7.7 + chillers " + r1(P10E["chiller_kW"]) + " + fans " + r1(P10E["fans_kW"]) + " = " + r1(P10E["design_day_kW"]) + " kW (E-138 method, E-488).", ["E-138", "E-488"]),
  ("Mars and the Moon do not need chillers: their radiators see a cold sky.", ["E-064"])], w=5.6)
save(sh, "D-409_Earth_cooling", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.3), keycols=1)
