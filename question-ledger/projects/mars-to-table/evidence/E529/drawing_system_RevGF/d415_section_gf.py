# ---------------- D-415 The one harvest cell on Mars, in G1, and how trays get to it (DR-53, DR-56, E-149, E-532) ----------------
R149 = json.load(open("../E149/results_E149.json")); s149 = ["E-149"]; _R5 = json.load(open("../E532/results_E532.json")); _I5 = json.load(open("../E532/inputs_E532.json")); s532 = ["E-532"]
sh = S("D-415"); sh.scale = "Not to scale"
head(sh, "Mars only (DR-53): one harvest cell, in G1 (DR-56), does the robot's work for all four rooms. G2, G3 and G4 have no robot: crew bring trays on a hand cart, four at a time (E-532). Moon and Earth use one cell per room (D-410).")
def mbox(x, y, w, h, tg, fc="#f4f6f7", lw=1.2):
    sh.ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec="k", lw=lw, zorder=4)); sh.t(x + w / 2, y + h - 0.22, tg, size=8, weight="bold", ha="center", role="tag")
_sMW, _sMH, _sX0, _sYT, _sYS, _sYB = 1.35, 2.0, 1.0, 7.30, 6.70, 4.70
_scols = [_sX0, _sX0 + 1.9, _sX0 + 3.8]
mbox(_scols[0], _sYT, _sMW, _sMH, "C1"); mbox(_scols[1], _sYT, _sMW, _sMH, "G2"); mbox(_scols[2], _sYT, _sMW, _sMH, "G4")
mbox(_scols[0], _sYB, _sMW, _sMH, "G1", fc="#fef9e7"); mbox(_scols[1], _sYB, _sMW, _sMH, "G3")
sh.ax.add_patch(Rectangle((_sX0 - 0.4, _sYS), 5.95, 0.6, fc="#eaf2f8", ec="k", lw=1.2, zorder=4)); sh.t(_sX0 - 0.3, _sYS + 0.3, "spine", size=7, weight="bold", va="center", role="ref")
for k, _c in enumerate(_scols):
    sh.t(_c + (0.5 if k == 1 else 0.05), _sYT + 0.15, f"HT-{['C1', 'G2', 'G4'][k]}-01", size=6, ha="left", va="center", role="tag")
    if k < 2: sh.t(_c + (0.5 if k == 1 else 0.05), _sYB + _sMH - 0.45, f"HT-{['G1', 'G3'][k]}-01", size=6, ha="left", va="center", role="tag")
for xh, tg in ((_sX0 + 1.62, "HT-SP-02"), (_sX0 + 3.52, "HT-SP-03")):
    sh.ax.plot([xh, xh], [_sYS, _sYS + 0.6], color="k", lw=2.0, zorder=5)[0].set_gid("section"); sh.t(xh + 0.04, _sYS + 0.3, tg, size=6, va="center", role="tag")
sh.ax.add_patch(Rectangle((_scols[0] + 0.12, _sYB + 0.55), _sMW - 0.24, 0.75, fc="#fdebd0", ec="#b9770e", lw=1.1, zorder=5))
sh.t(_scols[0] + _sMW / 2, _sYB + 0.92, "HC-S-G1", size=6.5, weight="bold", ha="center", va="center", role="tag", src=s149)
sh.t(_scols[0] + _sMW / 2, _sYB + 0.38, "the one robot", size=6, ha="center", va="center", role="ref")
arw = dict(arrowstyle="-|>,head_length=0.35,head_width=0.13", color="#b9770e", lw=1.3)
def route(pts):
    for a, b in zip(pts[:-1], pts[1:]): sh.ax.annotate("", xy=b, xytext=a, arrowprops=dict(arw, arrowstyle="-") if b != pts[-1] else arw, zorder=6)
_scx = lambda k: _scols[k] + _sMW / 2
route([(_scx(1) - 0.25, _sYT + 0.9), (_scx(1) - 0.25, _sYS + 0.48), (_scx(0) + 0.25, _sYS + 0.48), (_scx(0) + 0.25, _sYB + 1.35)])
route([(_scx(2), _sYT + 0.9), (_scx(2), _sYS + 0.12), (_scx(0) + 0.45, _sYS + 0.12), (_scx(0) + 0.45, _sYB + 1.35)])
route([(_scx(1) - 0.3, _sYB + 1.0), (_scx(1) - 0.3, _sYS - 0.1), (_scx(0) + 0.6, _sYS - 0.1), (_scx(0) + 0.6, _sYB + 1.35)])
sh.t(_sX0 - 0.4, _sYB - 0.20, "Cart routes (brown), there and back; every one crosses self-closing hatches (D-404, D-700).", size=6, role="ref", src=["D-404"])
sh.t(_sX0 - 0.4, _sYB - 0.37, "G3 may also use crossover XO-03 (shorter); times are for the spine, the longer case (E-149).", size=6, role="ref", src=s149)
# the steps, room by room
_ST = [("1", "Lift at the top shelf; its hook draws the row forward", "lift", "lift"), ("2", "Lift brings the front tray down to 0.90 m", "lift", "lift"), ("3", "Take the tray off the lift", "robot", "crew, on to the cart"), ("3b", "Lower trays: draw them out into the lane", "crew, to the shelf", "crew, on to the cart"), ("4", "Take it to the robot", "none: it is here", "crew push the cart, 4 trays"), ("5", "Weigh, harvest, wash, replant", "robot", "robot in G1"), ("6", "Bring it back", "none", "crew, on the same cart"), ("7", "Wait until the row of 8 is empty", "7 other lifts", "7 other lifts in this room")]
yl = sh.table(0.6, 4.02, ["Step", "What happens", "In G1", "In G2, G3 and G4"], _ST, [0.45, 3.15, 1.35, 1.95], src_rows=[["E-523", "E-532"]] * 8, size=6.0, rowh=0.165, title="Who does each step on Mars")
_rt, _bm, _c5, _w5 = _R5["round_trip_min"], _R5["by_room_min_a_sol"], _R5["cart"], _R5["ways"]; _T5 = _I5["trays_a_sol"]["v"]; _D5 = _I5["one_way_m"]["v"]; _H5 = _I5["hatches_one_way"]["v"]
rows = [("G1", f"{_T5['G1']:.2f}", "0.0", "0", "0.00", "0.0", "0.0")] + [(g, f"{_T5[g]:.2f}", f1(_D5[g]), str(_H5[g]), f2(_rt["cart"][g]), f1(_bm["cart"][g]), f1(_bm["by_hand"][g])) for g in ("G2", "G3", "G4")]
yt = sh.table(8.3, 9.75, ["Room", "Harvests per sol", "One way (m)", "Hatches one way", "Cart round trip (min)", "Cart (min per sol)", "In the hands (min per sol)"], rows, [0.55, 0.95, 0.85, 0.95, 1.15, 1.0, 1.4],
              src_rows=[s149 + s532] * 4, size=6.0, rowh=0.165, title="Taking trays to the shared cell and back (E-532)")
_W1, _W2, _W3, _W4 = (_w5[k] for k in _w5)
yt2 = sh.table(8.3, yt - 0.40, ["Way", "Carrying (min per sol)", "Crew (h per sol)", "Hardware (kg)"], [("Hand cart, four trays (chosen)", f"{_W2['carry_min']:.0f}", f2(_W2["crew_h"][0]), f"{_W2['kg'][0]:,} to {_W2['kg'][1]:,}"), ("One tray at a time in the hands", f"{_W1['carry_min']:.0f}", f2(_W1["crew_h"][0]), f"{_W1['kg'][0]:,} to {_W1['kg'][1]:,}"), ("No robot: by hand in each room", "0", f"{_W3['crew_h'][0]:.2f} to {_W3['crew_h'][1]:.2f}", f"{_W3['kg'][0]} to {_W3['kg'][1]}"), ("A robot in every room", "0", f2(_W4["crew_h"][0]), f"{_W4['kg'][0]:,} to {_W4['kg'][1]:,}")], [2.6, 1.45, 1.25, 1.55], src_rows=[s532] * 4, size=6.0, rowh=0.165, title="Ways compared (E-532): crew time is minding, carrying and hand work")
yt3 = sh.table(8.3, yt2 - 0.40, ["Tray cart TC-Gn, one a room", "Value"], [("Decks, long and wide (m)", f"{_I5['cart']['l']:.2f} x {_I5['cart']['w']:.2f}"), ("Deck heights (m)", f"{_I5['cart']['decks_m'][0]:.2f} and {_I5['cart']['decks_m'][1]:.3f}"), ("Trays carried", "4"), ("Loaded (kg); push on a 1 in 8 ramp, Mars, Earth (N)", f"{_c5['loaded_kg']}; {_c5['push_on_ramp_N']['mars']}, {_c5['push_on_ramp_N']['earth']}"), ("Height with plants standing (m); door 2.032 m", f"{_c5['height_loaded_m']:.2f}"), ("Corridor left free beside it (m)", f2(_c5["corridor_left_m"]))], [4.1, 2.75], src_rows=[s532] * 6, size=6.0, rowh=0.165, title="The cart (planning sizes [CL])")
yt4 = sh.table(8.3, yt3 - 0.40, ["Check (Mars)", "Result"], [
    ("Cell fits G1's work area, three 1.0 m lanes clear", f"yes, {f1(R149['R1']['G1_spare_m2'])} m2 spare"),
    ("Same cell in the commons C1 (control)", f"no, {f2(R149['R1']['control_commons_spare_m2'])} m2 spare"),
    ("Cart time against the E-132 allowance (min per sol)", f"{_W2['carry_min']:.1f} of {f1(R149['R2']['e132_allowance_min_per_day'])}"),
    ("Heaviest loaded tray at Mars gravity (kgf)", f"{20 * 3.71 / 9.81:.1f} (20 kg tray, D-414)"),
    ("Slowest escape with a tray in the way, nominal (min)", f2(max(v["nominal_min"] for v in R149["R4"]["modules"].values()))),
    ("Slowest escape with a tray in the way, conservative (min)", f2(max(v["conservative_min"] for v in R149["R4"]["modules"].values())))],
    [4.1, 2.75], src_rows=[s149] * 6, size=6.0, rowh=0.165, title="Checks (E-149, E-532)")
yn = notes(sh, 8.3, yt4 - 0.32, [
    ("The cell in G1 is the D-410 cell. G2 to G4 keep their lifts TEL-Gn and handoff shelves HS-Gn, and have a cart TC-Gn instead of a robot (E-143, E-532).", ["E-143", "E-532"]),
    ("Earlier issues of this sheet gave 33.9 min per sol by hand. That left out bringing the replanted tray back, and used 20 s a hatch; D-404 says 27 (E-532).", s532),
    (f"On an alarm, push the cart clear of the door and leave it: {_R5['clear_of_a_door_s']:.1f} s, inside the 10 s E-149 allowed. Never leave a cart in the spine or in a hatch swing.", s532),
    ("Harvesting by hand in each room weighs least if a tray takes a person under about half an hour. Nobody has timed it, so the shared robot (DR-53, DR-56) stands until someone has.", s532),
    ("Moving trays between rooms can also move plant disease. Washing in G1 is the only barrier so far (OI-251).", s532)], w=6.85, size=6.2)
sh.hold(8.3, yn - 0.12, "Timed tray carry and hatch trial for the Mars shared cell", "OI-251", ha="left")
save(sh, "D-415_Mars_shared_harvest_cell", holdpos=(0.6, 2.12), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)
