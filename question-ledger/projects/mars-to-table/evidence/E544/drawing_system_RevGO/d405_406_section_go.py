# ---------------- D-405 gravity register and D-406 Moon dust lock (E-137) ----------------
E137 = json.load(open("../E137/results_E137.json")); s137 = ["E-137"]; G = E137["R1"]["register"]; L4 = E137["R4"]
sh = S("D-405"); sh.scale = "Not to scale"; head(sh, "Moon, Mars and Earth twin: every function that relies on gravity, how strongly it scales, and what the design does about it. The design basis is Mars.")
resp = ["Mars structure stands; launch (6 g) governs",
        "Moon pipes 1.25 x Mars diameter",
        "Moon pipes 1.25 x Mars diameter",
        "Freeze valves open earlier on the Moon",
        "Spring-assisted closing on all three bodies",
        "Hydrophilic coil fins and fan-driven separator",
        "No credit for settling; filters only",
        "Longer tank residence or a degassing pass",
        "Aspirating smoke detection, no reliance on rise",
        "Slower drum or longer residence (drum test)"]
hold = ["E-127", "OI-144", "OI-144", "OI-138", "OI-100", "OI-100", "E-137", "OI-99", "TP-02", "OI-233"]
short = ["Rack, tier and floor static loads", "Power-free heater loop flow, turbulent", "Power-free heater loop flow, laminar", "Freeze drain-back through self-acting valves",
         "Backdraft dampers closing by gravity", "Condensate shedding from cooling coils", "Dust and spore settling", "Bubble rise and degassing in tanks",
         "Smoke and flame plume rise", "Tuber and pod drum tumbling"]
rows = [(short[i], G[i]["law"].replace("g^1.0", "g").replace("g^0.5", "square root of g"), f"{G[i]['moon_vs_mars']:.2f}", f"{G[i]['earth_vs_mars']:.2f}", resp[i], hold[i]) for i in range(len(G))]
sh.table(0.6, 9.7, ["Function relying on gravity", "Scales with", "Moon vs Mars", "Earth vs Mars", "Design response", "Hold or basis"], rows,
         [2.6, 1.35, 0.95, 0.95, 3.0, 0.95], src_rows=[s137 for r in rows], size=6.2, rowh=0.2, title="Gravity register (E-137)")
rows2 = [("Gravity, Moon (m/s2)", "1.62", "E-137"), ("Gravity, Mars (m/s2)", "3.71", "E-137"), ("Gravity, Earth (m/s2)", "9.81", "E-137"),
         ("Tier static load, Moon (kN)", f"{E137['R2']['tier_static_moon_kN']}", "E-137"), ("Tier static load, Mars (kN)", f"{E137['R2']['tier_static_mars_kN']}", "E-137"),
         ("Tier static load, Earth twin (kN)", f"{E137['R2']['tier_static_earth_kN']}", "E-137"), ("Tier launch load, 6 g (kN)", f"{E137['R2']['tier_launch_kN']}", "E-127"),
         ("Heater loop pipe, Moon vs Mars diameter", f"{E137['R3']['adopted']}", "E-137")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows2, [3.1, 0.9, 0.7], src_rows=[[r[2]] for r in rows2], size=6.2, title="Gravity basis")
notes(sh, 11.0, 7.95, [("On the Moon everything weighs less than half what it does on Mars, so the racks, tier, floors and saddles drawn for Mars stand unchanged; the launch case is far larger than any surface load (E-137, E-127).", s137),
  ("What gets weaker is anything gravity drives: natural circulation, draining, falling dampers, settling and rising. Each has a response in the table; none relies on gravity alone on the Moon.", s137),
  ("The Earth twin runs these functions 1.6 to 2.6 times stronger than Mars. Tests on Earth must throttle the heater loop and drains to the Mars and Moon rates, or the test will flatter the design.", s137),
  ("Plants are not in this table: crop response to partial gravity is a research question, not a hardware one.", [])], w=5.6)
sh.hold(6.0, 7.2, "Earth-twin throttling for gravity-driven tests (heater loop, drains)", "OI-242", ha="center")
sh.hold(6.0, 6.95, "Freeze-valve opening point on the Moon against drain time", "OI-242", ha="center")
save(sh, "D-405_Gravity_register", holdpos=(0.6, 6.4), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)

# D-406 Moon dust lock
sh = S("D-406"); sh.scale = "Not to scale"; head(sh, "Moon plan: a short dust lock between the habitat and the food system's spine hatch. Air always flows from the food system outward; the inner hatch opens only when the lock air is clean.")
y0 = 7.4
sh.sym("box", 1.5, y0, tag="HABITAT", tag_pos=None, w=1.6, h=2.0, allow_text_over=True, ref=True)
sh.t(1.5, y0 + 0.1, "Habitat", size=7, weight="bold", ha="center", role="ref", in_symbol=True); sh.t(1.5, y0 - 0.08, "(by others)", size=6, ha="center", role="ref", in_symbol=True); sh.t(1.5, y0 - 0.25, "own airlock and suit cleaning", size=6, ha="center", role="ref", in_symbol=True)
sh.sym("box", 4.6, y0, tag="DL-M-01", tag_pos=None, w=2.8, h=1.6, allow_text_over=True)
sh.t(3.3, y0 + 0.62, "DL-M-01 dust lock", size=7, weight="bold", role="tag", in_symbol=True); sh.t(3.3, y0 + 0.45, "1.6 m long, 2.2 m across", size=6, role="ref", in_symbol=True)
sh.sym("box", 8.2, y0, tag="SPINE", tag_pos=None, w=1.8, h=2.0, allow_text_over=True, ref=True)
sh.t(8.2, y0 + 0.1, "Spine and commons", size=7, weight="bold", ha="center", role="ref", in_symbol=True); sh.t(8.2, y0 - 0.08, "food system (D-400)", size=6, ha="center", role="ref", in_symbol=True)
for x, tg, lab in ((3.2, "HT-DL-M-01", "outer hatch"), (6.0, "HT-SP-01", "inner hatch")):
    sh.ax.add_patch(Rectangle((x - 0.06, y0 - 0.55), 0.12, 1.1, fc="#bdc3c7", ec="k", lw=0.8, zorder=6))
    sh.t(x, y0 - 1.0, tg, size=6.5, weight="bold", ha="center", role="tag"); sh.t(x, y0 - 1.16, lab, size=6, ha="center", role="ref")
sh.sym("box", 4.6, 9.3, tag="FN-DL-M-01", tag_pos=None, w=2.2, h=0.5, allow_text_over=True)
sh.t(4.6, 9.35, "FN-DL-M-01 and F-DL-M-01", size=6.5, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(4.6, 9.2, "fan with prefilter and HEPA filter", size=6, ha="center", role="ref", in_symbol=True)
sh.line("A", [(4.0, y0 + 0.8), (4.0, 9.05)], "A-DLM-01", label_pos=(3.55, 8.55), ha="right")
sh.line("A", [(5.2, 9.05), (5.2, y0 + 0.8)], "A-DLM-02", label_pos=(5.28, 8.55), ha="left")
sh.t(4.6, 8.3, "recirculation", size=6, ha="center", role="ref")
sh.line("A", [(7.3, y0 + 0.35), (6.1, y0 + 0.35)], "A-DLM-03", label_pos=(6.7, y0 + 0.42), ha="center")
sh.t(6.7, y0 + 0.62, "make-up from food system", size=6, ha="center", role="ref")
sh.line("A", [(3.1, y0 - 0.35), (2.3, y0 - 0.35)], "A-DLM-04", label_pos=(2.7, y0 - 0.28), ha="center")
sh.t(2.7, y0 + 0.12, "leak-off to habitat", size=6, ha="center", role="ref")
for x, tg, lab in ((3.9, "AT-DL-M-01", "particle counter"), (5.3, "PDT-DL-M-01", "pressure difference")):
    sh.sym("box", x, y0 - 0.25, tag=tg, tag_pos=None, w=0.95, h=0.34, allow_text_over=True)
    sh.t(x, y0 - 0.22, tg, size=6, weight="bold", ha="center", role="tag", in_symbol=True); sh.t(x, y0 - 0.58, lab, size=6, ha="center", role="ref")
sh.t(4.6, y0 + 0.15, "vacuum point, tacky mat", size=6, ha="center", role="ref", in_symbol=True)
sh.t(4.6, 5.5, "Interlock: HT-SP-01 opens only when AT-DL-M-01 reads under 0.3 mg/m3 and HT-DL-M-01 is shut", size=6.5, ha="center", role="ref")
sh.t(4.6, 5.25, "Pressure steps: food system above lock above habitat, 10 to 15 Pa each", size=6.5, ha="center", role="ref")
sh.hold(4.6, 4.9, "Dust lock structure, hatch sizes and cart fit (with OI-226)", "OI-242", ha="center")
sh.hold(4.6, 4.65, "HEPA filter change interval and dust bagging", "OI-242", ha="center")
rows = [("Lock volume (m3)", f"{L4['volume_m3']}", "E-137"), ("Recirculation through HEPA (m3/min)", f"{L4['recirc_m3_min']}", "E-137"), ("Air changes per hour", f"{L4['air_changes_per_h']:.0f}", "E-137"),
        ("Routine dust load (g)", f"{L4['routine_dust_g']}", "E-137"), ("Routine purge to 0.3 mg/m3 (min)", "5", "E-137"),
        ("Upset: one person straight in from outside (g)", "15.9", "E-137"), ("Upset purge to 0.3 mg/m3 (min)", f"{L4['upset_minutes']}", "E-137"),
        ("Outward flow with a hatch open (m3/min)", f"{L4['door_open_flow_m3_min']}", "E-137"), ("Fan power (W)", f"{L4['fan_W']:.0f}", "E-137"),
        ("Lunar dust exposure limit (mg/m3)", "0.3", "E-137")]
sh.table(11.0, 10.0, ["Item", "Value", "Source"], rows, [3.1, 0.9, 0.7], src_rows=[s137 for r in rows], size=6.2, title="Dust lock basis")
notes(sh, 11.0, 7.75, [("Lunar dust is fine, sharp and clings; NASA's limit for episodic exposure over a six-month stay is 0.3 mg/m3. The lock is the food system's own second barrier after the habitat's airlock (E-137).", s137),
  ("Sizing follows NASA's well-mixed model: dust carried in decays as the HEPA loop cleans the lock. The model reproduced NASA's own example within a minute before it was used (E-137).", s137),
  ("Nothing is credited to dust settling: at one-sixth gravity fine dust falls six times slower than on Earth (D-405).", s137),
  ("Mars uses the same lock if site dust needs it; the Earth twin keeps the hatches and interlock for test realism. The surface lock at the other end of the corridor has the same filter and the same limit (D-419).", [])], w=5.6)
save(sh, "D-406_Moon_dust_lock", holdpos=(0.6, 3.6), holdw=[0.6, 4.4, 0.7], keypos=(0.6, 4.3), keycols=1)
