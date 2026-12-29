"""Mass register v1.8 from v1.7 and results_E489.json. Usage: python3 make_register_v1_8.py REGISTER_DIR"""
import csv, json, os, sys
D = sys.argv[1]; rows = list(csv.reader(open(os.path.join(D, "mass_register_v1_7.csv"), encoding="utf-8"))); T = json.load(open("results_E489.json"))["totals"]
f = lambda v: f"{v[0]:.2f} to {v[1]:.2f}" if v[0] != v[1] else f"{v[0]:.2f}"
rows.append(["M-20", "Restatement of the E-240 and E-241 slips, never carried into v1.7", "yes", "0.28 to 0.24", "0.30 to 0.24", "E-240, E-241, E-489", "1", "Exact", "Claude", "Costed (E-489)", "base system"])
info = {"Crop and freeze-protection water beyond NASA's root-zone allowance": ("E-400, E-486, E-490; NASA/TP-2015-218570 Rev 2 Table 4-88", "Low end takes off NASA's 36.8 kg/m2 for root zone, water and nutrients", "thermal (water, could be made on site)"),
 "Freeze-water panels and UV loop": ("E-423, E-426, DR-154", "Film bags (low) or polyethylene panels (high)", "thermal"), "Reserve water and its tank": ("E-185, D-301", "0.595 t of water, 0.138 t tank", "water"),
 "Emergency cooling loop, main part": ("E-368, E-064", "Radiator mass per m2", "thermal"), "Second connector and segment hatches": ("E-061, DR-44", "Volume charge 9.16 to 13.4 kg/m3; 0.9 t of hatches in the high end only (DR-44); counted as ours [CL]", "structure and volume"),
 "First fill of air": ("E-484, OI-588", "Two cabin pressures", "air (could be made on site)"), "Food reserve, 2.5 t instead of 1.08": ("DR-36, DR-173, E-015", "Exact difference", "food stores"), "Four more rack bays in each room": ("E-482", "Band around a guess [CL]", "crop growth hardware"),
 "Electrical hardware on today's plan": ("E-349, E-485, E-488, D-205", "Desk", "power distribution"), "Larger CO2 store": ("E-487, E-238", "Scaled from M-10", "crop growth hardware"), "Larger residue dryer": ("E-487, E-238", "Scaled from M-15", "biomass loop"),
 "Power-free heater": ("E-375, D-340", "Mars: composite tanks (low), steel (high)", "thermal"), "Shell insulation": ("E-489 A5, DR-146, E-401; NASA/TP-2015-218570 Rev 2 Table 3-9", "Low: growth rooms only. High: every shell and the second connector [CL]", "thermal"),
 "Robots as drawn": ("E-143, E-370, DR-53", "Low end assumes NASA's mechanization share covers part", "automation")}
for k, (n, (s, u, sub)) in enumerate(info.items(), 21):
    rows.append([f"M-{k}", n, "yes", f(T["moon"]["lines"][n]), f(T["mars"]["lines"][n]), s, "1", u, "Claude", "Costed as a range (E-489)", sub])
rows.append(["M-35", "Hardware on the drawings in no total yet (a part-mass is on record only for breathing sets, about 14 kg each, and refuge CO2 kits, up to 7.7 kg): escape and fire gear, instruments and controllers, safety shutoff valves, Lookout window, trace heating, Moon dust lock, soil-bag cloth, ground supports, the crane and offloading gear, floors, floor beams and rack frames, inside liner, ducts and pipes, cable trays, furniture and tools", "yes (not in the total)", "", "", "E-489; OI-598, OI-599", "", "Unknown", "Claude", "NOT COSTED", "several"])
rows.append(["M-36", "Eight diggers for the build, 66 kg each: build kit, outside the food system", "no (build kit)", "0.53", "0.53", "E-484 (SRC-368); E-489 A6", "1", "Exact for this digger", "Claude", "Listed, not in the total", "outside boundary (build kit)"])
w = csv.writer(open(os.path.join(D, "mass_register_v1_8.csv"), "w", encoding="utf-8", newline="")); w.writerows(rows)
tot = {}
for c, w_ in ((3, "moon"), (4, "mars")):
    lo = hi = 0
    for r in rows[1:]:
        if r[2] != "yes" or "." in r[0] or not r[c]: continue
        p = [float(x) for x in r[c].split(" to ")]; lo += p[0]; hi += p[-1]
    tot[w_] = [round(lo, 1), round(hi, 1)]
print(tot, {w_: T[w_]["total_t"] for w_ in T}); assert all(abs(a - b) <= 0.15 for w_ in tot for a, b in zip(tot[w_], T[w_]["total_t"]))
