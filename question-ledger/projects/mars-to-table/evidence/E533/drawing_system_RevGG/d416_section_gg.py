# ---------------- D-416 (E-530): planting that follows the crew ----------------
_r0 = json.load(open("../E530/results_E530.json")); _r1 = json.load(open("../E530/results_E530_A1.json")); _g0 = ["E-530"]
sh = S("D-416"); sh.scale = "Not to scale"; head(sh, "Sow for the people who are there, not for fifteen (Christopher, 2026-12-30). Once a week a forecast of the CO2 store says whether the next batch may be sown (E-530) [CL]. Both sites.")
_z = lambda v: v.replace(" to ", " to ") if v.split(" to ")[0] != v.split(" to ")[-1] else v.split(" to ")[0]
def _panel(x0, y0, w, h, log, key, top, title, unit, ticks):
    T = log[-1][0]; X = lambda t: x0 + w * t / T; Y = lambda v: y0 + h * v / top
    sh.ax.add_patch(Rectangle((x0, y0), w, h, fc="white", ec="k", lw=0.7, zorder=3))
    for v in ticks:
        sh.ax.plot([x0, x0 + w], [Y(v)] * 2, color="#c9ced3", lw=0.5, zorder=3.5)[0].set_gid("grid"); sh.t(x0 - 0.05, Y(v), str(v), size=6, ha="right", va="center", role="ref", src=_g0)
    pts = [(l[0], l[key]) for l in log]
    xs, ys = [], []
    for (t, v), nx in zip(pts, pts[1:] + [(T, pts[-1][1])]): xs += [X(t), X(nx[0])]; ys += [Y(v), Y(v)]
    sh.ax.fill_between(xs, [y0] * len(xs), ys, color="#dfe9e2" if key == 4 else "#e3e6ea", zorder=3.6, lw=0); sh.ax.plot(xs, ys, color="#1e6b3a" if key == 4 else "#2f3b46", lw=1.2, zorder=4)[0].set_gid("curve")
    sh.t(x0, y0 + h + 0.07, f"{title} ({unit})", size=6.5, weight="bold", role="ref"); return X
for _i, (_c, _n) in enumerate((("Mars A: 4, then 8, then 15", "Mars: 4 people, then 8, then 15, one flight window apart"), ("Moon C: a landing every 43 d, up to 15", "Moon: a landing of four every 43 days, up to 15"))):
    _lg = _r1["logs"][_c]; _x = 0.85 + 7.55 * _i; sh.t(_x, 9.55, _n, size=7.5, weight="bold", role="ref", src=_g0)
    _panel(_x, 8.35, 6.6, 0.85, _lg, 1, 16, "People at the base", "number", [0, 4, 8, 15]); _f = _panel(_x, 6.45, 6.6, 1.45, _lg, 4, 380, "Lit crop area growing", "m2", [0, 100, 200, 355])
    _T = _lg[-1][0]; _st = 500 if _T > 1000 else 200
    for _d in range(0, _T + 1, _st): sh.t(_f(_d), 6.33, str(_d), size=6, ha="center", role="ref", src=_g0)
    sh.t(_x + 6.6, 6.18, "days after the first landing", size=6, ha="right", role="ref")
_P0, _P1 = _r0["planned"], _r1["base"]["planned"]; _rn = lambda f: (lambda v: _z(f"{min(v):,} to {max(v):,}"))([f(c) for c in _P0]); _pc = lambda f: (lambda v: _z(f"{100 * min(v):.0f} to {100 * max(v):.0f}"))([f(c) for c in _P0])
_rw = []
for _w, _t in (("All", "All four rooms full from the start, as for fifteen"), ("Rooms", "Room by room: two, three, four"), ("Present", "Sow for the people there now"), ("Plan", "Sow for the people on the calendar")):
    _rw.append((_t, _rn(lambda c: _P0[c][_w]["brought_kg"]), _pc(lambda c: _P0[c][_w]["lost_share"]), _pc(lambda c: _P0[c][_w]["food_share"]), "{:,}".format(max(v[_w]["brought_kg"] for v in _r0["upsets"].values())), "no"))
for _w, _t in (("Forecast, calendar", "Weekly forecast, calendar and people there (chosen)"), ("Forecast, here", "Weekly forecast, only people there")):
    _rw.append((_t, _rn(lambda c: _P1[c][_w]["brought_kg"]), _pc(lambda c: _P1[c][_w]["lost_share"]), _pc(lambda c: _P1[c][_w]["food_share"]), "{:,}".format(max(v[_w]["brought_kg"] for v in _r1["base"]["upsets"].values())), "yes, tried after the first result"))
y = sh.table(0.45, 5.80, ["Way to sow (five crew calendars)", "CO2 to bring (kg)", "Area lost (%)", "Food need met (%)", "Worst upset: CO2 (kg)", "Passes"], _rw, [3.35, 1.15, 0.95, 1.2, 1.35, 1.85], src_rows=[_g0] * 6, size=6.2, rowh=0.17, title="1  Six ways compared")
_A = {}
for _c, _ns in (("Mars A: 4, then 8, then 15", (4, 8, 15)), ("Mars B: 6, then 12, then 15", (6, 12))):
    for _l in _r1["logs"][_c]:
        if _l[1] in _ns: _A.setdefault(_l[1], []).append(_l[4])
y = sh.table(0.45, y - 0.40, ["People there", "Rooms open", "Lit area growing: mean (m2)", "Most (m2)"], [(str(n), {4: "G1, G2", 6: "G1, G2", 8: "G1, G2, G3", 12: "all four", 15: "all four"}[n], f"{sum(v) / len(v):.0f}", f"{max(v):.0f}") for n, v in sorted(_A.items())], [1.2, 1.35, 2.0, 1.2], src_rows=[_g0] * len(_A), size=6.2, rowh=0.17, title="2  How much grows for how many (Mars, one stay each)")
y = sh.table(10.65, 5.80, ["", "Once a week, before sowing a batch"], [("1", "Write down who is at the base and who the calendar still promises."), ("2", "Start from the CO2 store as it reads today."), ("3", "Add up day by day: breath in, crops out, burned straw in."), ("4", "Go on until this batch's straw has been burned."), ("5", "Sow only if the store stays above a quarter all the way."), ("6", "Never sow what cannot be picked before the base stands empty."), ("7", "A landing that does not happen comes off the calendar that day.")], [0.3, 5.2], src_rows=[_g0] * 7, size=6.2, rowh=0.17, title="3  The sowing rule")
y = notes(sh, 10.65, y - 0.33, [
  (f"Four people breathe out too little for two full rooms: {_r0['toilet']['gap']:.2f} kg of CO2 a day short. Burning toilet solids and kitchen scraps would close {100 * _r0['toilet']['share']:.0f}% of it (E-530).", _g0),
  ("The four simple ways were set down before the run and all failed. The forecast was designed after that, so it still needs a fresh test (OI-629).", _g0),
  ("NASA's published pace is one crew of four about every six months, which never adds up to fifteen on 171-day stays (project note, 2026-12-30).", ["E-530"]),
  ("Each room brings its own full CO2 store when it opens: 114 kg for G1 and G2, 370 kg in all (E-526).", ["E-526"])], w=5.5, size=6.2)
sh.hold(10.65, y - 0.12, "Sowing by a weekly CO2 forecast: one model only, designed after the first result (E-530)", "OI-629")
save(sh, "D-416_Planting_that_follows_the_crew", holdpos=(0.45, 2.15), holdw=[0.65, 6.4, 0.7])
