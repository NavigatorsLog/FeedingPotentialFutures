# ---------------- D-416 (E-530, E-534, E-535): planting that follows the crew ----------------
_B = json.load(open("../E534/table_E534_B.json"))["table"]; _A4 = json.load(open("../E534/table_E534_A.json")); _R5 = json.load(open("../E535/table_E535.json")); _X5 = json.load(open("../E535/extra_E535.json")); _L5 = json.load(open("../E535/logs_E535.json")); _g4, _g5 = ["E-534"], ["E-535"]
sh = S("D-416"); sh.scale = "Not to scale"; head(sh, "Sow for the people who are there, not for fifteen (Christopher, 2026-12-30). A weekly forecast of the CO2 store, tested on new crew calendars (E-534) [CL]. On Mars, CO2 from the outside air (E-535) [CL].")
def _panel(x0, y0, w, h, logs, key, top, title, unit, ticks):
    T = logs[0][0][-1][0]; X = lambda t: x0 + w * t / T; Y = lambda v: y0 + h * v / top
    sh.ax.add_patch(Rectangle((x0, y0), w, h, fc="white", ec="k", lw=0.7, zorder=3))
    for v in ticks:
        sh.ax.plot([x0, x0 + w], [Y(v)] * 2, color="#c9ced3", lw=0.5, zorder=3.5)[0].set_gid("grid"); sh.t(x0 - 0.05, Y(v), str(v), size=6, ha="right", va="center", role="ref", src=_g4)
    for log, col, fill, ls in logs:
        pts = [(l[0], l[key]) for l in log]; xs, ys = [], []
        for (t, v), nx in zip(pts, pts[1:] + [(T, pts[-1][1])]): xs += [X(t), X(nx[0])]; ys += [Y(v), Y(v)]
        if fill: sh.ax.fill_between(xs, [y0] * len(xs), ys, color=fill, zorder=3.6, lw=0)
        sh.ax.plot(xs, ys, color=col, lw=1.2, ls=ls, zorder=4)[0].set_gid("curve")
    sh.t(x0, y0 + h + 0.07, f"{title} ({unit})", size=6.5, weight="bold", role="ref"); return X
for _i, (_c, _n) in enumerate((("Mars A: 4, then 8, then 15", "Mars: 4 people, then 8, then 15, one flight window apart"), ("Moon C: a landing every 43 d, up to 15", "Moon: a landing of four every 43 days, up to 15"))):
    _f1 = _L5["logs"][_c + " | F*"]; _s1 = _L5["logs"].get(_c + " | S"); _x = 0.85 + 7.55 * _i; sh.t(_x, 9.55, _n, size=7.5, weight="bold", role="ref", src=_g5)
    _panel(_x, 8.35, 6.6, 0.85, [(_f1, "#2f3b46", "#e3e6ea", "-")], 1, 16, "People at the base", "number", [0, 4, 8, 15]); _f = _panel(_x, 6.45, 6.6, 1.45, ([(_s1, "#b3541e", None, "--")] if _s1 else []) + [(_f1, "#1e6b3a", "#dfe9e2", "-")], 4, 380, "Lit crop area growing" + (": solid by the forecast alone, dashed with CO2 from outside" if _s1 else ""), "m2", [0, 100, 200, 355])
    _T = _f1[-1][0]; _st = 500 if _T > 1000 else 200
    for _d in range(0, _T + 1, _st): sh.t(_f(_d), 6.33, str(_d), size=6, ha="center", role="ref", src=_g5)
    sh.t(_x + 6.6, 6.18, "days after the first landing", size=6, ha="right", role="ref")
_mC, _mD = _R5["mars"], _R5["moon"]; _n6 = f"S, {_R5['units']} units"; _p = lambda v: f"{100 * v:.0f}"; _q = lambda t: (f"{t['passed']} of {t['n']}", f"{t['lower']:.3f}")
_rw = [("Forecast as first found (E-530)", "both", *_q(_B["old forecast W2"]), _p(_B["old forecast W2"]["food_median"]), "no"), ("Rule of thumb, 25 m2 a person", "both", *_q(_B["T* W2"]), _p(_B["T* W2"]["food_median"]), "no, by a little"), ("Repaired forecast (chosen)", "both", *_q(_B["F* W2"]), _p(_B["F* W2"]["food_median"]), "yes, by a little"),
       ("Repaired forecast", "Moon", *_q(_mD["F*"]), _p(_mD["F*"]["food"]), "no: crews that left early"), ("Repaired forecast", "Mars", *_q(_mC["F*"]), _p(_mC["F*"]["food"]), "yes"), ("Sow all that can be picked, no CO2 from outside", "Mars", *_q(_mC["S, none"]), _p(_mC["S, none"]["food"]), "no"), (f"The same, {_R5['units']} freezers on the outside air (chosen)", "Mars", *_q(_mC[_n6]), _p(_mC[_n6]["food"]), "yes")]
y = sh.table(0.45, 5.80, ["Way to sow, tried on new crew calendars", "Site", "Hold up", "Lower bound", "Food need met (%)", "Passes 0.90"], _rw, [3.45, 0.6, 1.05, 1.05, 1.35, 1.9], src_rows=[_g4] * 3 + [_g5] * 4, size=6.2, rowh=0.17, title="1  Which rule holds up when crews are late, fewer, or leave early")
_ar = _L5["area"]; _v = lambda k: f"{_ar[k][0]} ({_ar[k][1]})" if k in _ar else "-"
y = sh.table(0.45, y - 0.40, ["People there", "Moon, forecast (m2)", "Mars, forecast (m2)", "Mars, with freezers (m2)", "Rooms open"], [(str(n), _v(f"Moon {n} F*"), _v(f"Mars {n} F*"), _v(f"Mars {n} S"), {4: "G1, G2", 6: "G1, G2", 8: "G1, G2, G3", 12: "all four", 15: "all four"}[n]) for n in (4, 6, 8, 12, 15)], [1.1, 1.6, 1.6, 1.9, 1.2], src_rows=[_g5] * 5, size=6.2, rowh=0.17, title="2  Lit area growing: middle week (and one week in ten above)")
y = sh.table(10.65, 5.80, ["", "Once a week, before sowing a batch"], [("1", "Write down who is there and who the calendar still promises."), ("2", "Take planned outside work off their breath: 0.087 kg of CO2 an hour."), ("3", "Start from the CO2 store as it reads today."), ("4", "Add up day by day until this batch's straw has been burned."), ("5", "Sow only if the store stays above half all the way."), ("6", "Sow only what the people there now can pick before they leave."), ("7", "If the store falls under a quarter, dim the lights, never under 54%.")], [0.3, 5.2], src_rows=[_g4] * 7, size=6.2, rowh=0.17, title="3  The sowing rule (Moon; Mars until the intake runs)")
# the intake, as blocks
_yb = y - 0.62; sh.t(10.65, _yb + 0.36, "4  Mars: CO2 from the outside air (the intake on D-403)", size=7.5, weight="bold", role="ref"); _bx = 10.65
for _k, (_a, _b) in enumerate((("Dust", "filter"), (f"{_R5['units']} freezers", "+ 1 spare"), ("Flush, then", "warm up"), ("Carbon mon-", "oxide check"), ("CO2 store", "SK-CO2-HAB"))):
    sh.ax.add_patch(Rectangle((_bx, _yb - 0.24), 0.94, 0.46, fc="#eef2f5", ec="k", lw=0.9, zorder=5)); sh.t(_bx + 0.47, _yb + 0.08, _a, size=6, ha="center", va="center", role="ref"); sh.t(_bx + 0.47, _yb - 0.10, _b, size=6, ha="center", va="center", role="ref")
    if _k < 4: sh.ax.annotate("", (_bx + 1.13, _yb), (_bx + 0.94, _yb), arrowprops=dict(arrowstyle="-|>", lw=1.0), zorder=5)
    _bx += 1.13
_fr = _R5["air"]["freezer"]["CO_mg_m3"]; _co = _R5["air"]["compressor"]["CO_mg_m3"]
y = notes(sh, 10.65, _yb - 0.44, [
  (f"Each freezer catches about 1.3 kg of CO2 a day at best (NASA Kennedy tests); all six take {_R5['power_kW']:.1f} kW. Weight with a spare {_R5['units_kg'][0]} to {_R5['units_kg'][1]} kg, a guess (E-535).", _g5),
  (f"No plain pump: Mars air holds carbon monoxide. Over a stay a pump would bring the air to {_co:.0f} mg/m3, a freezer to {_fr:.1f}; the limit is 17 (E-535).", _g5),
  ("The suits planned for outside work vent their CO2. At 24 h a week outside a person loses 27% of their breath for the plants (E-534, OI-630).", _g4),
  ("Moon: do not carry extra CO2. It would weigh more than the food it saves (E-535). With hand times, large gardens take more than two specialists' hours.", _g5)], w=5.5, size=6.2)
sh.hold(10.65, y - 0.10, "Sowing by a weekly CO2 forecast: holds up on new calendars in models only, narrowly (E-534)", "OI-629")
sh.hold(10.65, y - 0.34, "Mars CO2 intake: six freezers on paper; filter, dust purge, place and test open (E-535)", "OI-239")
save(sh, "D-416_Planting_that_follows_the_crew", holdpos=(0.45, 2.15), holdw=[0.65, 6.4, 0.7])
