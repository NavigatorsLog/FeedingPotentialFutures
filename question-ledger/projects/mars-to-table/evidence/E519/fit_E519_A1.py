"""E-519: does one set of sizes let every tray out of its rack, through the harvest cell and back? (OI-605)
Usage: python3 fit_E519.py OUT.json      Reads E-503's frozen floor model (run_E503.py) for rack mass and floor beams.
AI safety gate not yet passed; human review required (DR-25). Rigid boxes and hand formulas; nothing built."""
import itertools, json, math, os, sys
E503 = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E503"; sys.path.insert(0, E503); import run_E503 as F
# drawn sizes, Rev GC (D-400, D-410, D-414, D-803; room.js of E-518). x across the room, z along it, y up, metres
RUN, N, WA, LINER, AXIS, LOWH, TB, TT = 4.867, 8, 2.733, 3.699, 1.275, 2.25, 2.70, 4.47; HW, BAY = WA / 2, RUN / N
LANE, RETURN, SUPPLY, SLOT = 1.0, .48, 1.854, (3.285, 3.435)          # half width of G4's return duct, inner edge of its supply duct, wall slot of E-507
ST = {"WSH-Gn": (.7, .7), "RSD-Gn": (.7, .7), "TSD-Gn": (.8, 1.2), "PCK-Gn": (.6, .6), "CUT-Gn": (.6, 1.0), "BIN-Gn": (.6, .65), "BNC-Gn": (.6, 1.15), "BIN-R-Gn": (.5, .55)}; HI = {"WSH-Gn": .95, "RSD-Gn": 1.35, "TSD-Gn": 1.25, "PCK-Gn": 1.75, "CUT-Gn": .95, "BIN-Gn": .9, "BNC-Gn": .95, "BIN-R-Gn": .85}
NOW = {"inner left": ["WSH-Gn", "RSD-Gn"], "inner right": ["TSD-Gn", "PCK-Gn"], "outer left": ["CUT-Gn", "BIN-Gn"], "outer right": ["BNC-Gn", "BIN-R-Gn"]}
SIDE, SLIDE, GAP = .005, .010, .010                                   # smallest gaps: beside a tray between posts, beside a tray sliding lengthwise, round a station or lift
ROD, MAST = .015, (.04, .12)                                          # hanger of the upper tier; lift mast across x along the room
# option: tray lower (x, z), tray upper (x, z), rack kind, post size, hangers, lift platform z if fixed, rows as drawn
OPT = {"A as drawn": dict(lo=(.55, .60), up=(.55, .60), kind="four posts", post=.042, asdrawn=True),
       "B smaller tray": dict(lo=(.483, .558), up=(.483, .558), kind="four posts", post=.042, asdrawn=True, inside=True),
       "C turned below": dict(lo=(.60, .55), up=(.55, .60), kind="four posts", post=.040),
       "D posts at the back": dict(lo=(.55, .60), up=(.55, .60), kind="back posts", post=.060),
       "E turned everywhere": dict(lo=(.60, .55), up=(.60, .55), kind="four posts", post=.040),
       "F nearly square tray": dict(lo=(.571, .578), up=(.571, .578), kind="four posts", post=.040)}
OPT["D2 posts at the back, pair 1.21"] = dict(OPT["D posts at the back"], pair=1.21)     # amendment A1
DEC = {"lanes 0.90 m": dict(OPT["D posts at the back"], lane=.90), "lift 0.45 m deep": dict(OPT["D posts at the back"], platform=.45)}
def rows(o):
    """widths across the room: inner pair W, outer row wo, and what sets W"""
    if o.get("asdrawn"): return 1.15, .575, "as drawn"
    p, ux, lx = o["post"], o["up"][0], o["lo"][0]
    if o["kind"] == "back posts": return max(1.15, 2 * max(ux, lx) + 2 * SLIDE + p, o.get("pair", 0)), lx + SLIDE + p, "two trays and the shared posts"
    lo, up = 2 * lx + SLIDE, 2 * ux + 4 * SLIDE + 3 * ROD
    return max(1.15, lo, up), max(.575, lx), "lower trays" if lo >= up else "upper trays and hangers"
def pack(items, wide, length, shelf):
    """can these stations stand one behind another in a column this wide and long? each may be turned"""
    for turn in itertools.product((0, 1), repeat=len(items)):
        d = [(ST[i][::-1] if t else ST[i]) for i, t in zip(items, turn)]
        if all(a[0] <= wide + 1e-9 for a in d):
            need = sum(a[1] for a in d) + shelf + GAP * (len(d) + (1 if shelf else 0) - 1)
            if need <= length + 1e-9: return dict(turned=[i for i, t in zip(items, turn) if t and ST[i][0] != ST[i][1]], used=round(need, 3))
    return None
def rack_mass(o, W, wo):
    """kg of rack frame for one room, by E-503's formulas; four posts reproduces its 0.717 t"""
    FY, SF, G0, EA, RHO, DRY = F.FY, F.SF, F.G0, F.EA, F.RHO, F.DRY; runs = 12 + (4 + 64) / 16; dry = .6 * DRY / runs; wet = dry + 16 * (F.TRAY_W - F.TRAY_D)
    rl = SF * max(dry * 4 * G0, wet * G0) / 3 / 2 / 4; al = SF * dry * 6 * G0 / 3 / 2; rs = next(s for s in F.POSTS if rl * 1.217 / 8 * s["c"] / s["I"] + al / s["A"] <= FY)
    ad = max(SF * dry * 6 * G0 / 2 / 2 * math.hypot(1.217, 1.05) / 1.217 / FY, 30e-6); br = 8 * math.hypot(1.217, 1.05) * ad; w = o["lo"][0] if o["kind"] == "back posts" else max(.575, o["lo"][0])
    axl = SF * dry * 6 * G0 * 1.2 / 4.867 / 2
    if o["kind"] == "four posts":
        ax = max(SF * dry * 4 * G0, SF * wet * G0) / 10 + axl; M = SF * dry * 2 * G0 / 10 * 2.25 / 8
        ps = next(s for s in F.POSTS if M * s["c"] / s["I"] + ax / s["A"] <= FY and ax <= math.pi ** 2 * EA * s["I"] / 1.05 ** 2)
        run = 1.2 * (22.5 * ps["A"] + 29.2 * rs["A"] + 27 * w * rs["A"] + br) * RHO; return dict(room_kg=round(run * runs, 1), post_mm=[1000 * ps["a"], 1000 * ps["t"]], run_kg=round(run, 1))
    # posts at the back: five posts to a run; every tray shelf on arms. One side empty is the worst case for the shared posts
    L = max(SF * dry * 4 * G0, SF * wet * G0) / 3 / 4; arm = w / 2 + SLIDE + o["post"] / 2; M1 = L * arm
    arms = next(s for s in F.POSTS if M1 * s["c"] / s["I"] <= FY and s["a"] <= .04)
    def post(span, couples, across_kg, ax):                            # pinned at floor and top tie: couples at the shelves, or 2 g sideways at launch
        ys = sorted(couples); R = sum(m for _, m in ys) / span; Mx = 0; acc = 0
        for y, m in ys: Mx = max(Mx, abs(acc - R * y), abs(acc + m - R * y)); acc += m
        Ml = SF * across_kg * 2 * G0 / 5 * span / 8
        return next(s for s in F.POSTS if s["a"] <= o["post"] + 1e-9 and max(Mx, Ml) * s["c"] / s["I"] + ax / s["A"] <= FY and ax <= math.pi ** 2 * EA * s["I"] / span ** 2), round(max(Mx, Ml))
    sh = [.12, 1.24, 2.21]; a1 = max(SF * dry * 4 * G0, SF * wet * G0) / 5
    try:
        po, mo = post(2.25, [(y, M1) for y in sh], dry, a1 + 2 * axl); pi, mi = post(2.25, [(y, M1) for y in sh], 2 * dry, 3 * a1 + 4 * axl)   # the inner line also carries the upper tier in use; it flies stowed (E-503 A3)
    except StopIteration: return dict(room_kg=None, why="no listed tube is strong enough")
    outer, inner = (4 * 5 + 4) * 2.25 * po["A"], 4 * 5 * 4.47 * pi["A"]   # per room: four outer half runs and the far bays; four inner pairs, up through the upper tier
    runs_m = runs * (29.2 * rs["A"] + 15 * w * arms["A"] + br) + outer + inner          # long rails and braces as E-503; 15 arms to a run in place of its cross rails
    return dict(room_kg=round(1.2 * runs_m * RHO, 1), outer_post_mm=[1000 * po["a"], 1000 * po["t"]], inner_post_mm=[1000 * pi["a"], 1000 * pi["t"]], arm_mm=[1000 * arms["a"], 1000 * arms["t"]], moment_Nm=[mo, mi], tip_sag_Earth_mm=round(1000 * wet * G0 / 3 / 4 * w ** 3 / 8 / EA / arms["I"], 1))
def floor_beam(rows_x, w2):
    keep = F.ROWS, F.W2; F.ROWS, F.W2 = rows_x, w2; b, p = F.ibeam(.12, .05, .003, .0015), F.tube(.06, .002)
    try: g, o = F.judge(F.ring_sec(.0045), b, p, [-1.075, 1.075], full=True)
    finally: F.ROWS, F.W2 = keep
    k = max(o, key=lambda c: o[c]["beam_MPa"]); return dict(ok=bool(g), beam_MPa=round(o[k]["beam_MPa"], 1), worst=k, post_kN=round(max(r["post_N"] for r in o.values()) / 1000, 2), sag_Mars_mm=round(max(r["sag_mm"] for c, r in o.items() if c.startswith("Mars")), 2), fails=[c + ": " + ",".join(r["fails"]) for c, r in o.items() if r["fails"]], limit_MPa=F.FY / 1e6)
def check(o):
    r, n = {}, {}; (lx, lz), (ux, uz), p = o["lo"], o["up"], o["post"]; W, wo, why = rows(o); lane = o.get("lane", LANE); xi, xo = .5 + W, .5 + W + lane; face = xo + wo; hang = 0 if o["kind"] == "back posts" else ROD
    n.update(inner_pair=[.5, round(xi, 4)], side_lane=[round(xi, 4), round(xo, 4)], outer_row=[round(xo, 4), round(face, 4)], set_by=why)
    if o["kind"] == "four posts":
        gaps = {"middle gaps": 2 * BAY - p, "end gaps": 2 * BAY - 1.5 * p, "far bays": 2 * BAY - 2 * p}; left = {k: round((v - 2 * lz) / 3, 4) for k, v in gaps.items()}; n["gap_beside_tray"] = left; r["F1"] = min(left.values()) >= SIDE - 1e-9
    else: left = {"runs": round((RUN - N * lz) / (N + 1), 4), "far bays": round((2 * BAY - 2 * lz) / 3, 4)}; n["gap_beside_tray"] = left; r["F1"] = min(left.values()) >= SIDE - 1e-9
    if o.get("asdrawn"): sl = (1.15 / 2 - 2 * .036 - ux) / 2              # hangers as drawn, 36 mm, stand inside the 0.575 m row
    elif o["kind"] == "back posts": sl = (W - p) / 2 - ux                 # the post line on one side; the other side is open to the lane
    else: sl = (W - 3 * ROD - 2 * ux) / 4
    n["slide_gap"] = round(sl, 4); r["F2"] = sl >= SLIDE - 1e-9 and min(left.values()) >= 0
    r["F3"] = lane >= LANE - 1e-9
    corner = max(math.hypot(face, AXIS), math.hypot(face, LOWH - AXIS), math.hypot(xi, TT - AXIS)); n["to_liner"] = round(LINER - corner, 4); r["F4"] = LINER - corner >= .05 - 1e-9
    n["to_ducts"] = [round(.5 - RETURN, 3), round(SUPPLY - xi, 3)]; r["F5"] = .5 - RETURN >= .02 - 1e-9 and SUPPLY - xi >= .05 - 1e-9
    plat = o.get("platform", .30 if o.get("asdrawn") and not o.get("inside") else uz + .01); mid = W - 2 * ux - 2 * (SLIDE + hang) if o["kind"] == "four posts" else p + 2 * SLIDE   # room for one mast between two lifts
    between = mid >= MAST[0] + 2 * SLIDE - 1e-9; zone = GAP + plat + GAP + (0 if between else MAST[1] + GAP); n["lift"] = dict(platform=round(plat, 3), mast="between the two lifts" if between else "toward mid room", takes=round(zone, 3)); r["F6"] = plat >= uz + .01 - 1e-9
    inner, outer = WA - 2 * zone, WA; shelf = lz + .01; pk = {}; ok = True
    for c, it in NOW.items():
        if c.startswith("inner"): q = pack(it, W, inner, 0)
        else:
            top = max(HI[i] for i in it); wide = math.sqrt((LINER - .05) ** 2 - AXIS ** 2) - xo; q = pack(it, wide, outer, 2 * shelf + GAP) or pack(it, wide, outer, shelf); q and q.update(shelves=2 if pack(it, wide, outer, 2 * shelf + GAP) else 1)
        pk[c] = q; ok &= q is not None
    if not ok:                                                         # let stations change columns
        cols = [("inner left", W, inner, 0), ("inner right", W, inner, 0), ("outer left", None, outer, shelf), ("outer right", None, outer, shelf)]; best = None; names = list(ST); wide = math.sqrt((LINER - .05) ** 2 - AXIS ** 2) - xo
        for a in itertools.product(range(4), repeat=8):
            g = [[names[i] for i in range(8) if a[i] == c] for c in range(4)]; mv = sum(names[i] not in NOW[cols[a[i]][0]] for i in range(8))
            if best and mv >= best[0]: continue
            q = [pack(g[c], cols[c][1] or wide, cols[c][2], cols[c][3]) for c in range(4)]
            if all(x is not None for x in q): best = (mv, {cols[c][0]: dict(q[c], stations=g[c]) for c in range(4)})
        if best: ok = True; pk = best[1]; n["stations_moved_column"] = best[0]
    n["stations"] = pk; n["free_between_lifts"] = round(inner, 3); r["F7"] = ok
    area = lx * lz; n["tray_m2"] = round(area, 4); fit_n = N * (lz if o["kind"] == "back posts" else BAY) <= RUN + 1e-9; n["places"] = 1036 if fit_n else None; r["F8"] = fit_n and area >= .33 - 1e-9
    zc = HW - GAP - plat / 2; arm = zc - .345; n["arm_at"] = dict(tray_centre=round(zc, 3), arm_if_it_turns=round(arm, 3), arm_if_it_cannot_turn=round(zc + .345, 3)); half = .18; r["F9"] = arm + half <= HW and 3.225 >= xo + min(wo, .60) / 2 - 1e-9; n["wrist_must_turn"] = zc + .345 + half > HW
    ms = rack_mass(o, W, wo); base = rack_mass(OPT["A as drawn"], 1.15, .575); n["racks"] = ms; r["F10"] = ms["room_kg"] is not None and ms["room_kg"] <= 1.10 * base["room_kg"]; n["added_t_base"] = None if ms["room_kg"] is None else round(4 * (ms["room_kg"] - base["room_kg"]) / 1000, 3)
    rod = F.math.pi * ROD ** 4 / 64; load = F.SF * max(369 / 2 * 4 * 9.81, 641 / 2 * 9.81) / 8; n["hanger"] = None if hang == 0 or o.get("asdrawn") else dict(load_N=round(load), buckles_N=round(math.pi ** 2 * F.EA * rod / .45 ** 2)); r["F11"] = hang == 0 or bool(o.get("asdrawn")) or load <= math.pi ** 2 * F.EA * rod / .45 ** 2
    cov = max(0, min(face, SLOT[1]) - SLOT[0]) / (SLOT[1] - SLOT[0]); n["slot_covered"] = round(cov, 3); r["F12"] = cov <= .5 + 1e-9
    if o["kind"] == "back posts": c1, c2 = .5 + W / 2, face - p / 2; rx, w2 = [-c2, -c1 - .001, -c1 + .001, c1 - .001, c1 + .001, c2], p / 2
    else: c = [.5 + W / 4, .5 + 3 * W / 4, xo + wo / 2]; rx, w2 = [-c[2], -c[1], -c[0], c[0], c[1], c[2]], max(lx, .575) / 2
    n["floor_beam"] = floor_beam(rx, w2); r["F13"] = n["floor_beam"]["ok"]
    r = {k: bool(v) for k, v in r.items()}; return dict(passes=all(r.values()), fails=[k for k, v in r.items() if not v], rules=r, numbers=n)
if __name__ == "__main__":
    ctl = dict(rack_t_room=rack_mass(OPT["A as drawn"], 1.15, .575)["room_kg"] / 1000, E503_rack_t_room=.717, floor=floor_beam(list(F.ROWS), F.W2), E503_floor=[233.8, 13.59, 3.18])
    out = dict(controls=ctl, options={k: check(o) for k, o in OPT.items()}, decoys={k: check(o) for k, o in DEC.items()}); json.dump(out, open(sys.argv[1], "w"), indent=1)
