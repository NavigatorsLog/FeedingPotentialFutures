"""E-561: every piece of tray, cable and hanger in a growth room, in millimetres. python3 layout561.py LAYOUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
W = json.load(open("ways3.json")); W.pop("harvest panel to the right tray"); W["RO"]["way"][0] = [.81, 1.90, -7.5]; W["LO"]["way"][0][1] = 1.90; W["RO"]["way"].insert(1, [.81, 4.33, -7.5]); W["RO"]["way"][2] = [.75, 4.33, -7.38]
for k in ("right", "left"): W[f"end lamps {k}, top"]["way"] = [[(1 if k == "right" else -1) * x, y, 7.0] for x, y in ((2.645, 1.16), (2.645, 2.18))]
W["end lamps right"]["way"][-1][0] = 2.645
W["RU"]["way"][-1] = [1.92, -.94, .74]; W["LU"]["way"][-1] = [-1.62, -1.27, 2.74]   # A7: the trays reach their last branch
W["smoke detector at the lamp drivers"]["way"] = [[-.75, 4.34, 3.30], [-1.11, 4.34, 3.30], [-1.11, 4.25, 3.30]]; W["X"]["way"] = [[.70, 4.25, -6.95], [-.725, 4.25, -6.95]]; W["harvest panel"]["way"][-1][1] = 1.785; W["harvest panel"]["way"][-2][1] = 1.785 if abs(W["harvest panel"]["way"][-2][1] - 1.85) < .02 else W["harvest panel"]["way"][-2][1]; W["air valves right"]["way"] = [[.75, 4.34, -7.36], [1.04, 4.34, -7.36], [1.04, 2.54, -7.36], [1.04, 2.54, -7.95], [.96, 2.54, -7.95]]
for k in W:
    if k.startswith("curtain") and "2.61" not in k: z = 3.51 if "far" in k else -3.51; W[k]["way"] = [[.75, 4.34, z], [1.718, 4.34, z], [1.718, 2.33, z], [.39, 2.33, z], [.39, 2.18, z], [.39, 2.18, z * 1.0171]] if "0.40" in k else [[-.75, 4.34, z], [-1.718, 4.34, z], [-1.718, 2.18, z], [-1.718, 2.18, z * 1.0171], [-1.80, 2.18, z * 1.0171]]
    if k.endswith("middle near"): W[k]["way"] = [[p[0], p[1], -6.13] for p in W[k]["way"]]
W["end lamps left"]["way"][-1][0] = -2.645;  O = np.load("occ0.npy"); LO = np.array([-3.75, -1.75, -8.1]); C = .03; B = []; T = []; Y0 = 1.28
WIDE = {"RO": .15, "LO": .10, "X": .15, "RW": .10, "LW": .05, "RU": .05, "LU": .05}
def bx(c, h, role, id, ax=None, touch=()): B.append({"id": id, "c": [float(q) for q in c], "h": [float(q) for q in h], "ax": None if ax is None else [[float(u) for u in q] for q in ax], "role": role, "touch": list(touch)})
def seg(id, a, b, w, up=(0, 1, 0), rungs=True, cables=("dark", "blue")):
    """one straight length of ladder tray from a to b: two rails 40 mm high, rungs every 0.3 m, a divider, power on one side and signals on the other"""
    a, b = np.array(a, float), np.array(b, float); z = b - a; l = np.linalg.norm(z); z /= l; u = np.array(up, float); u -= z * (u @ z); u /= np.linalg.norm(u); x = np.cross(u, z); ax = [x, u, z]; m = (a + b) / 2; t = ("PNL-Gn", "SHL-Gn") if max(a[1], b[1]) == -.02 else ("PNL-Gn",) if min(a[1], b[1]) == 1.90 else ()
    for s in (-1, 1): bx(m + x * s * (w / 2 - .002), (.002, .020, l / 2), "tray", id, ax, t)
    if w > .06: bx(m + x * w * .18, (.001, .017, l / 2), "tray", id, ax, t)
    n = max(1, int(round(l / .3)));
    if rungs:
        for i in range(n): bx(a + z * l * (i + .5) / n - u * .016, (w / 2 - .004, .004, .010), "tray", id, ax, t)
    k = .18 * w if w > .06 else .1 * w; bx(m - x * (w / 2 - .006 + -k) / 2 - u * .003, ((w / 2 - .006 + k) / 2 - .002, .009, l / 2), "power", id, ax, t); bx(m + x * (w / 2 - .006 + k) / 2 - u * .006, ((w / 2 - .006 - k) / 2 - .002, .006, l / 2), "signal", id, ax, t)
for k, w in WIDE.items():
    q = W[k]["way"]
    for i, (a, b) in enumerate(zip(q, q[1:])):
        a, b = np.array(a), np.array(b); z = (b - a) / np.linalg.norm(b - a); up = (0, 1, 0) if abs(z[1]) < .5 else (0, 0, 1)
        if k in ("RW", "LW"): r = np.array([a[0], a[1] - Y0, 0.]); up = (-np.sign(a[0]), 0, 0) if abs(z[2]) > .9 and abs(a[1] - 1.93) < .01 else -((a + b) / 2 - np.array([0, Y0, (a + b)[2] / 2])) * np.array([1, 1, 0])
        if k in ("RW", "LW") and i == 0: up = (0, 1, 0)
        seg(k, a + (z * .0), b, .30 if k == "RO" and i == 0 else w, up)
# hangers
def solid(x, y, z): i = np.rint((np.array([x, y, z]) - LO) / C).astype(int); return bool(O[tuple(i)])
for s, k, w in ((1, "RO", .15), (-1, "LO", .10)):
    for z in (-6.2, -5.0, -3.8, -2.6, -1.4, 1.4, 2.6, 3.8, 5.0, 6.2): a, b = .75 - w / 2, 1.076; bx((s * (a + b) / 2, 4.298, z), ((b - a) / 2, .004, .015), "hold", k, None, ("RK-Gn",)); bx((s * 1.073, 4.27, z), (.003, .032, .015), "hold", k, None, ("RK-Gn",))
    for e in (-1, 1): x = .75 + e * (w / 2 + .006); top = Y0 + (3.642 ** 2 - x * x) ** .5; bx((s * x, (4.298 + top) / 2, .10), (.004, (top - 4.298) / 2, .004), "hold", k, None, ("SHL-Gn",))
    bx((s * .75, 4.298, .10), (w / 2 + .01, .004, .012), "hold", k)
for s, k in ((1, "RW"), (-1, "LW")):
    for z in (-6.45, -5.3, -4.1, -2.9, -1.75, -.55 - .32 * (s > 0), .75, 2.0, 3.2, 4.3, 5.55, 6.75): a, b = 3.494, (3.642 ** 2 - (1.93 - Y0) ** 2) ** .5; bx((s * (a + b) / 2, 1.93, z), ((b - a) / 2, .012, .012), "hold", k, None, ("SHL-Gn",))
    for g in (52, 38, 24): c, n = np.cos(np.radians(g)), np.sin(np.radians(g)); r = (3.545 + 3.642) / 2; x = np.array([s * c, n, 0.]); bx((s * r * c, Y0 + r * n, -6.82), ((3.642 - 3.545) / 2, .012, .012), "hold", k, [x, np.array([-n * s, c, 0.]) * s, np.array([0, 0, 1.])], ("SHL-Gn",))
def rods(k, x, y, zs):   # from the cross bars that carry the water panels, one at every metre (y -0.43)
    for z in zs:
        bx((x, y - .024, z), (.045, .003, .012), "hold", k)
        for e in (-1, 1): bx((x + e * .035, (y - .024 - .415) / 2, z), (.004, (-.415 - y + .024) / 2, .004), "hold", k, None, ("TK-TM-Gn", "FLR"))
rods("RU", 1.92, -.94, (-6.5, -5.5, -4.5, -3.5, -2.5, -1.5, -.5, .5)); rods("LU", -1.62, -1.27, (-6.5, -5.5, -4.5, -3.5, -2.5, -1.5, -.5, .5, 1.5))
for x in (1.92, -1.29):   # frame with a fire seal where the trays go through the floor under the cabinets
    for e in (-1, 1): bx((x + e * .038, -.06, -7.5), (.006, .012, .045), "hold", "floor frame", None, ("SHL-Gn", "PNL-Gn")); bx((x, -.06, -7.5 + e * .039), (.032, .012, .006), "hold", "floor frame", None, ("SHL-Gn", "PNL-Gn"))
# the harvest cell's own panel, on the wall above the cutting table
bx((3.548, 1.53, -.57), (.058, .25, .20), "panel", "PNL-HV-Gn", None, ("SHL-Gn",))
for y in (1.34, 1.72):
    for z in (-.73, -.41): a = 3.604; b = (3.642 ** 2 - (y - Y0) ** 2) ** .5; bx(((a + b) / 2, y, z), ((b - a) / 2, .012, .012), "hold", "PNL-HV-Gn", None, ("SHL-Gn",))
for x in (.69, -.715):   # the bridge hangs on the two trays that it joins
    for e in (-1, 1): bx((x, 4.281, -6.95 + e * .06), (.004, .034, .010), "hold", "X")
# the two feeds of the diode ORs, each in a pipe of its own across the hatch
T.append({"id": "section A to the left diode OR", "P": [[1.35, 1.895, -7.55], [1.35, 3.80, -7.55], [-1.30, 3.80, -7.55], [-1.30, 1.895, -7.55]], "r": .012, "role": "power", "end_r": .03, "touch": ["PNL-Gn"]}); T.append({"id": "section B to the right diode OR", "P": [[-1.23, 1.895, -7.60], [-1.23, 3.45, -7.60], [1.22, 3.45, -7.60], [1.22, 1.895, -7.60]], "r": .020, "role": "power", "end_r": .03, "touch": ["PNL-Gn"]})
# the ends
SIG = ("sensor", "detector", "curtain", "scanner", "stops", "valve"); END = {"fan A and heater": .14, "fan B": .14}
for k, w in W.items():
    if w.get("tray"): continue
    s = any(q in k for q in SIG); T.append({"id": k, "P": w["way"], "r": {True: .006, False: max(.007, min(.018, w["R"] * .8))}[s], "role": "signal" if s else "power", "end_r": END.get(k, .15)})
json.dump({"_about": "E-561. AI safety gate not yet passed; human review required (DR-25).", "boxes": B, "tubes": T}, open(sys.argv[1], "w")); print(len(B), "boxes", len(T), "tubes", round(sum(W[k]["m"] for k in WIDE), 1), "m of tray")
