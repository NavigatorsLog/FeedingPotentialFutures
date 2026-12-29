# ---------------- D-415 Mars shared harvest cell (variant S) in G1 and tray carry routes (DR-53, DR-56, E-149) ----------------
R149 = json.load(open("../E149/results_E149.json")); s149 = ["E-149"]
sh = S("D-415"); sh.scale = "Not to scale"
head(sh, "Mars only (DR-53): one shared harvest cell in G1's work area (DR-56) does the robot work for all four rooms; crew carry trays from G2, G3 and G4. Moon and Earth use one cell per room (D-410).")
def mbox(x, y, w, h, tg, fc="#f4f6f7", lw=1.2):
    sh.ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="k", lw=lw, zorder=4)); sh.t(x + w / 2, y + h - 0.22, tg, size=8, weight="bold", ha="center", role="tag")
# simplified arrangement (as D-400): top row C1, G2, G4; spine; bottom row G1, G3
_sMW, _sMH, _sX0, _sYT, _sYS, _sYB = 1.35, 2.6, 1.4, 6.55, 5.95, 3.35
_scols = [_sX0, _sX0 + 1.9, _sX0 + 3.8]
mbox(_scols[0], _sYT, _sMW, _sMH, "C1"); mbox(_scols[1], _sYT, _sMW, _sMH, "G2"); mbox(_scols[2], _sYT, _sMW, _sMH, "G4")
mbox(_scols[0], _sYB, _sMW, _sMH, "G1", fc="#fef9e7"); mbox(_scols[1], _sYB, _sMW, _sMH, "G3")
sh.ax.add_patch(Rectangle((_sX0 - 0.4, _sYS), 5.95, 0.6, fc="#eaf2f8", ec="k", lw=1.2, zorder=4)); sh.t(_sX0 - 0.3, _sYS + 0.3, "spine", size=7, weight="bold", va="center", role="ref")
for k, _c in enumerate(_scols):
    sh.t(_c + (0.5 if k == 1 else 0.05), _sYT + 0.15, f"HT-{['C1', 'G2', 'G4'][k]}-01", size=6, ha="left", va="center", role="tag")
    if k < 2: sh.t(_c + (0.5 if k == 1 else 0.05), _sYB + _sMH - 0.45, f"HT-{['G1', 'G3'][k]}-01", size=6, ha="left", va="center", role="tag")
for xh, tg in ((_sX0 + 1.62, "HT-SP-02"), (_sX0 + 3.52, "HT-SP-03")):
    sh.ax.plot([xh, xh], [_sYS, _sYS + 0.6], color="k", lw=2.0, zorder=5)[0].set_gid("section"); sh.t(xh + 0.04, _sYS + 0.3, tg, size=6, va="center", role="tag")
# shared cell in G1 work area
sh.ax.add_patch(Rectangle((_scols[0] + 0.12, _sYB + 0.95), _sMW - 0.24, 0.75, fc="#fdebd0", ec="#b9770e", lw=1.1, zorder=5))
sh.t(_scols[0] + _sMW / 2, _sYB + 1.32, "HC-S-G1", size=6.5, weight="bold", ha="center", va="center", role="tag", src=s149)
sh.t(_scols[0] + _sMW / 2, _sYB + 0.78, "shared cell", size=6, ha="center", va="center", role="ref")
# routes
arw = dict(arrowstyle="-|>,head_length=0.35,head_width=0.13", color="#b9770e", lw=1.3)
def route(pts):
    for a, b in zip(pts[:-1], pts[1:]): sh.ax.annotate("", xy=b, xytext=a, arrowprops=dict(arw, arrowstyle="-") if b != pts[-1] else arw, zorder=6)
_scx = lambda k: _scols[k] + _sMW / 2
route([(_scx(1) - 0.25, _sYT + 0.9), (_scx(1) - 0.25, _sYS + 0.48), (_scx(0) + 0.25, _sYS + 0.48), (_scx(0) + 0.25, _sYB + 1.75)])
route([(_scx(2), _sYT + 0.9), (_scx(2), _sYS + 0.12), (_scx(0) + 0.45, _sYS + 0.12), (_scx(0) + 0.45, _sYB + 1.75)])
route([(_scx(1) - 0.3, _sYB + 1.3), (_scx(1) - 0.3, _sYS - 0.1), (_scx(0) + 0.6, _sYS - 0.1), (_scx(0) + 0.6, _sYB + 1.75)])
sh.t(_sX0 - 0.4, _sYB - 0.35, "Carry routes (brown) end at the G1 work shelf; every carry crosses self-closing hatches (D-400, D-700).", size=6, role="ref", src=["D-400"])
sh.t(_sX0 - 0.4, _sYB - 0.52, "G3 may also use crossover XO-03 (shorter); E-149 timed every route through the spine, the longer case.", size=6, role="ref", src=s149)
# results table
R2 = {g: dict(r) for g, r in R149["R2"]["rooms"].items()}
for _g, _td in zip(("G1", "G2", "G3", "G4"), (2.16, 2.95, 2.80, 2.84)): R2[_g]["harvests_per_day"] = _td * 1.0275; R2[_g]["min_per_day"] = _td * 1.0275 * R2[_g]["round_trip_min"]   # E-488 (F30): trays a day of E-485, per sol
rows = [(g, f"{R2[g]['harvests_per_day']:.2f}", f1(R2[g]["one_way_m"]), str(R2[g].get("hatches_one_way", 0)), f2(R2[g]["round_trip_min"]), f1(R2[g].get("min_per_day", 0.0))) for g in ("G1", "G2", "G3", "G4")]
yt = sh.table(8.3, 9.75, ["Room", "Harvests per sol", "One-way carry (m)", "Hatches one way", "Round trip (min)", "Carrying (min per sol)"], rows, [0.6, 1.1, 1.15, 1.05, 1.05, 1.35],
              src_rows=[s149] * 4, size=6.0, rowh=0.165, title="Tray carries to the shared cell (E-149; trays from E-485)")
yt2 = sh.table(8.3, yt - 0.42, ["Check (Mars)", "Result"], [
    ("Cell fits G1's work area, three 1.0 m lanes clear", f"yes, {f1(R149['R1']['G1_spare_m2'])} m2 spare"),
    ("Same cell in the commons C1 (control)", f"no, {f2(R149['R1']['control_commons_spare_m2'])} m2 spare"),
    ("Carrying against the E-132 allowance (min per sol)", f"{f1(sum(r["min_per_day"] for r in R2.values()))} of {f1(R149['R2']['e132_allowance_min_per_day'])}"),
    ("Heaviest loaded tray at Mars gravity (kgf)", f"{20 * 3.71 / 9.81:.1f} (20 kg tray, D-414)"),  # E-298 (R-06 R06-01): E-149 used the 25 kg gantry payload (9.5 kgf)
    ("Slowest escape with a tray dropped, nominal (min)", f2(max(v["nominal_min"] for v in R149["R4"]["modules"].values()))),
    ("Slowest escape with a tray dropped, conservative (min)", f2(max(v["conservative_min"] for v in R149["R4"]["modules"].values())))],
    [3.6, 2.7], src_rows=[s149] * 6, size=6.0, rowh=0.165, title="Checks (E-149)")
yn = notes(sh, 8.3, yt2 - 0.35, [
    ("The cell in G1 is the D-410 cell (gantry GHR-G1, drum TSD-G1, wash WSH-G1, cutting table CUT-G1, picking stand PCK-G1, reseed RSD-G1) serving all four rooms; G2 to G4 keep only their tray elevators TEL-Gn and work shelves (E-143).", ["E-143"]),
    ("Carry one tray at a time in a lidded tote, one hand free for the self-closing hatches; never set a tray down in the spine or in a hatch swing (E-149 rule).", s149),
    ("On an alarm, put the tray down clear of the hatch and leave: about 10 s added; every module still meets REQ-026 (nominal at most 16 min, conservative at most 30 min).", ["REQ-026"]),
    ("Incoming trays wait on G1's work shelf; finished trays go back by the same route. Harvested food goes from G1 to the galley through the spine (D-511).", s149),
    ("Walking speeds and hatch times are planning values until a timed carry trial (HOLD below).", s149)], w=6.6, size=6.2)
sh.hold(8.3, yn - 0.2, "Timed tray carry and hatch trial for the Mars shared cell", "OI-251", ha="left")
save(sh, "D-415_Mars_shared_harvest_cell", holdpos=(0.45, 2.1), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)
