"""E-529 (routes of E-527 with the tube sizes of amendment A2): pipe routes for a growth room, one list used by the 3D model and by sheet D-303. AI safety gate not yet passed; human review required (DR-25).
x across (+ is the side with the stock tanks), y up from the floor, z along (- is the hatch end). Metres; flows L/s; diameters mm."""
import json, math, sys
from hyd_E527 import *
HW, RUN, BAY, IN, OUT = 1.3665, 4.867, 4.867 / 8, 1.105, 3.30
ROWS = [-2.985, -1.4225, -.7875, .7875, 1.4225, 2.985]; LEV = [.24, 1.365, 2.85]          # crop level of the two lower shelves and the upper tier
XO = dict(G1=[(1, 6.)], G2=[(1, 5.), (-1, 6.)], G3=[(-1, 6.)], G4=[(1, 6.)]); FARZ, FARX = 7.221, [1.4 + BAY / 2, 1.4 + BAY * 1.5]
CH = dict(wheat=1, white_potato=1, sweet_potato=2, peanut=3, dry_bean=1, kale=1, pepper=1, lettuce=1); LPM = 1.0     # channels a tray and litres a minute a channel (E-400)
BASE = json.load(open("/home/claude/e502_walk/src/base.json"))["rooms"]
# tube sizes: name: (outside, bore) mm. Thin-wall tube, 1.65 mm wall to 2 in and 2.1 mm above [CL]
T = {"3/4": (19.05, 17.63), "1 1/8": (28.58, 27.16), "1 1/4": (31.75, 30.33), "1 3/4": (44.45, 43.03), "2": (50.8, 49.38), "2 3/8": (60.33, 58.91), "3 1/2": (88.9, 87.12), "4": (101.6, 99.82), "4 1/2": (114.3, 111.82), "5": (127.0, 124.52)}  # E-529: titanium grade 2, walls 0.71, 0.89 and 1.24 mm
gone = lambda r, x, s, i: s > 0 and abs(x) > 2.9 and any(o[0] == math.copysign(1, x) and abs(HW + BAY * (i + .5) - o[1]) < .58 + BAY / 2 for o in XO[r])          # E-531: escape doors between the ribs
def trays(r):
    """every tray place with its crop, in the order the model fills them"""
    sp, S = BASE[r], []
    for s in (-1, 1):
        for x in ROWS:
            for k in (0, 1):
                for i in range(8):
                    if not gone(r, x, s, i): S.append((x, k, s * (HW + BAY * (i + .5)), i))
    for e in (-1, 1):
        for x in FARX:
            for k in (0, 1): S.append((e * x, k, FARZ, 8))
    S.sort(key=lambda a: (a[2] > 0, a[0], a[1], a[3])); out = []; low = dict(sp["lower"])
    if low.get("pepper"):
        L0 = [a for a in S if a[1] == 0][sp["pepperFrom"]:sp["pepperFrom"] + low["pepper"]]
        for a in L0: out.append((*a, "pepper")); S.remove(a); S.remove(next(o for o in S if o[0] == a[0] and o[2] == a[2] and o[1] == 1))
    p = 0
    for c in ["lettuce", "kale", "dry_bean", "sweet_potato", "white_potato", "peanut", "wheat"]:
        for _ in range(low.get(c, 0)): out.append((*S[p], c)); p += 1
    tiers = [c for c, n in sp["tier"].items() for _ in range(n)]; b = 0
    for s in (-1, 1):
        for x in ROWS[1:5]:
            for i in range(8): out.append((x, 2, s * (HW + BAY * (i + .5)), i, tiers[b]))
            b += 1
    return out
q1 = lambda c: CH[c] * LPM / 60
clear = lambda z, d=.15: next(w for w in sorted([z + k * .01 for k in range(-30, 31)], key=lambda v: abs(v - z)) if abs(abs(w) % 1 - .5) >= d - 1e-9)      # stay clear of a floor beam or strap at every half metre
Q490 = dict(G1=4.4, G2=8.27, G3=6.61, G4=4.53)   # E-490
def routes(r, worst=False):
    """list of pipes: id, line, tube, points, flow, how full it may be, what it is"""
    P, TR = [], trays(r); K = Q490[r] / sum(q1(t[4]) for t in TR); q = lambda f: K * sum(q1(t[4]) for t in TR if f(t))   # K brings the room to E-490's flow (1.04 to 1.08)
    def add(line, tube, pts, flow, kind, what): P.append(dict(line=line, tube=tube, od=T[tube][0], bore=T[tube][1], pts=[[round(float(v), 4) for v in p] for p in pts], q=round(flow, 4), kind=kind, what=what))
    FEED, BACK, SUCK = "NS-Gn-04", "NS-Gn-02", "NS-Gn-01"; S2 = .02; YI, YO = -.490, -.430
    hin = {}; hout = {}
    for e in (-1, 1):
        for s in (-1, 1):
            near = s < 0; Z = [s * (HW + RUN / 8 * (2 * b + 1)) for b in range(4)]
            qi = q(lambda t: t[0] * e > 0 and abs(t[0]) < 2 and t[2] * s > 0 and t[3] < 8); qo = q(lambda t: t[0] * e > 2.9 and t[2] * s > 0); qf = q(lambda t: t[0] * e > 0 and t[3] == 8) if s > 0 else 0
            # ---- inner pair of rows: one riser and one downpipe a bay (two trays a side, three levels), in the 85 mm gap between the racks
            for zb in Z:
                qb = q(lambda t: t[0] * e > 0 and abs(t[0]) < 2 and abs(t[2] - zb) < BAY and t[3] < 8); zd, zr = zb + s * .42, zb - s * .42; zp = clear(zd)
                yh = YI - S2 * abs(s * 6.15 - zp); add(BACK, "2", [[e * IN, LEV[2] - .135, zd], [e * IN, .062, zd], [e * 1.165, .032, zd], [e * 1.165, -.090, zd], [e * 1.55, -.190, zp], [e * 1.55, -.452, zp], [e * 1.20, yh, zp]], qb, "down", "downpipe, inner racks")
                for y in LEV: add(BACK, "gutter", [[e * IN, y - .135, zb - s * .345], [e * IN, y - .143, zd]], q(lambda t: t[0] * e > 0 and abs(t[0]) < 2 and abs(t[2] - zb) < BAY and t[3] < 8 and abs(LEV[t[1]] - y) < .01), "gutter", "gutter between the racks")
                add(FEED, "1 1/8", [[e * 1.25, -.270, zr], [e * 1.25, -.20, zr], [e * 1.16, -.20, zr], [e * 1.16, .03, zr], [e * IN, .06, zr], [e * IN, LEV[2] + .10, zr]], qb, "feed", "riser, inner racks")
                for y in LEV: add(FEED, "3/4", [[e * IN, y + .10, zr], [e * IN, y + .10, zb + s * .304]], q(lambda t: t[0] * e > 0 and abs(t[0]) < 2 and abs(t[2] - zb) < BAY and t[3] < 8 and abs(LEV[t[1]] - y) < .01), "feed", "feed along the bay"); [add(FEED, "drip", [[e * IN, y + .10, zb + o], [e * (IN + d * .115), y + .10, zb + o], [e * (IN + d * .115), y + .072, zb + o]], q1("peanut"), "drip", "drip, one a tray") for o in (-.304, .304) for d in (-1, 1)]
            # ---- outer row: the same behind it, against the wall
            for b, zb in enumerate(Z):
                g0, g1 = gone(r, e * 2.985, s, 2 * b), gone(r, e * 2.985, s, 2 * b + 1)
                if g0 and g1: continue
                qb = q(lambda t: t[0] * e > 2.9 and abs(t[2] - zb) < BAY); zd, zr, z0 = zb + s * .42, zb - s * .42, zb - s * .345; OO = [o for o, g in ((-.304, g0), (.304, g1)) if not g]
                if g1: zd = zb - .07                        # E-531: the next bay is an escape door, so both pipes stay on this side of the end post
                if g0: zr, z0 = zb + .07, zb + .05
                add(BACK, "2", [[e * 3.36, LEV[1] - .135, zd], [e * 3.36, -.088, zd], [e * 2.80, -.122, zd], [e * 2.80, YO - S2 * abs(s * (6.8 if s > 0 else 6.1) - zd), zd]], qb, "down", "downpipe, wall racks")
                for y in LEV[:2]: add(BACK, "gutter", [[e * 3.307, y - .135, z0], [e * 3.307, y - .143, zd]], qb / 2, "gutter", "gutter behind the wall rack")
                add(FEED, "3/4", [[e * 2.95, -.20, zr], [e * 2.95, -.118, zr], [e * 3.36, -.108, zr], [e * 3.36, LEV[1] + .10, zr]], qb, "feed", "riser, wall racks")
                for y in LEV[:2]: add(FEED, "3/4", [[e * 3.36, y + .10, zr], [e * 3.36, y + .10, zb + s * (.304 if not g1 else -.304)]], qb / 2, "feed", "feed along the bay"); [add(FEED, "drip", [[e * 3.36, y + .10, zb + o], [e * 3.20, y + .10, zb + o], [e * 3.20, y + .072, zb + o]], q1("peanut"), "drip", "drip, one a tray") for o in OO]
            # ---- mains under the floor, above the water panels
            zt = .92; add(FEED, "2 3/8", [[e * 1.25, -.270, zt], [e * 1.25, -.270, s * (HW + BAY * 7 - .42)]], qi, "feed", "main, inner racks"); add(FEED, "1 1/4", [[e * 2.95, -.20, zt], [e * 2.95, -.20, s * (HW + BAY * 7 - .42)]], qo + qf, "feed", "main, wall racks")
            hin[e, s] = qi; hout[e, s] = qo + qf
        # ---- four trays across the far end: posts at the back, pipes behind them
        qf = q(lambda t: t[0] * e > 0 and t[3] == 8); xm = 1.4 + BAY
        add(BACK, "1 3/4", [[e * xm, LEV[1] - .135, 7.63], [e * xm, -.36, 7.63], [e * 2.80, -.385, 7.30], [e * 2.80, YO - .004, 6.80]], qf, "down", "downpipe, far end")
        for y in LEV[:2]:
            for x in FARX: add(BACK, "gutter", [[e * (x + (-.2 if x < xm else .2)), y - .135, 7.545], [e * (x + (.21 if x < xm else -.21)), y - .143, 7.545], [e * (xm - (.03 if x < xm else -.03)), y - .146, 7.62]], qf / 4, "gutter", "gutter, far end")
        add(FEED, "3/4", [[e * 2.95, -.20, HW + BAY * 7 - .42], [e * 2.95, -.20, 6.75], [e * 2.60, -.20, 7.30], [e * (xm + .11), -.20, 7.70], [e * (xm + .11), LEV[1] + .10, 7.70]], qf, "feed", "riser, far end")
        for y in LEV[:2]:
            for x in FARX: add(FEED, "3/4", [[e * (xm + .11), y + .10, 7.70], [e * x, y + .10, 7.70]], qf / 4, "feed", "feed, far end"); add(FEED, "drip", [[e * x, y + .10, 7.70], [e * x, y + .10, 7.436], [e * x, y + .072, 7.436]], q1("peanut"), "drip", "drip, one a tray")
    # ---- collectors below the water panels, 2% fall; the wall racks' line joins the inner one just before the tank
    yi = lambda s, z: YI - S2 * abs(s * 6.15 - z); yo = lambda s, z: YO - S2 * abs(s * (6.8 if s > 0 else 6.1) - z)
    for e, s, zj, end in [(1, -1, 1.15, [[-.30, 1.15], [-.30, 1.50]]), (1, 1, 2.30, [[-.24, 2.30]]), (-1, -1, 1.72, [[-.90, 1.72]]), (-1, 1, 2.08, [[-.90, 2.08]])]:
        zo = dict(zip([(1, -1), (1, 1), (-1, -1), (-1, 1)], [1.02, 2.44, 1.20, 2.44]))[e, s]
        yj = yi(s, zo); ye = yi(s, zj); L = abs(end[0][0] - e * 1.2); a = [[e * 1.20, ye - S2 * 0, zj], [end[0][0], ye - S2 * L, end[0][1]]] + ([[end[1][0], ye - S2 * (L + .35), end[1][1]]] if len(end) > 1 else [])
        add(BACK, "4 1/2", [[e * 1.20, yi(s, s * 6.15), s * 6.15], [e * 1.20, yj, zo]], hin[e, s], "collector", "collector, inner racks")
        add(BACK, "3 1/2", [[e * 2.80, yo(s, s * (6.8 if s > 0 else 6.1)), s * (6.8 if s > 0 else 6.1)], [e * 2.80, yo(s, zo), zo], [e * 1.20, max(yo(s, zo) - S2 * 1.6, yj + .01), zo]], hout[e, s], "collector", "collector, wall racks")
        add(BACK, "5", [[e * 1.20, yj, zo]] + a, hin[e, s] + hout[e, s], "collector", "last stretch to the tank")
    # ---- pumps
    Qr = q(lambda t: True)
    add(SUCK, "4", [[-.5, -1.52, 1.45], [-.5, -1.52, 1.18], [-.85, -1.30, 1.14], [-.85, -1.30, .97]], Qr, "feed", "suction"); add(SUCK, "4", [[-.52, -1.50, 1.20], [-.45, -1.30, 1.12], [-.45, -1.30, .97]], Qr, "feed", "suction")
    add(FEED, "4", [[-.45, -1.12, .92], [-.45, -.98, .92], [-.85, -.98, .92]], Qr, "feed", "pump outlet"); add(FEED, "4", [[-.85, -1.12, .92], [-.85, -.98, .92], [-2.25, -.98, .92], [-2.25, -.228, .92], [-1.90, -.228, .92]], Qr, "feed", "trunk, with filter F-NS-Gn")
    Qp = sum(hin[1, s] + hout[1, s] for s in (-1, 1)); Qm = Qr - Qp; add(FEED, "4", [[-1.90, -.228, .92], [-1.25, -.240, .92]], Qp + hin[-1, -1] + hin[-1, 1], "feed", "main across the room"); add(FEED, "3 1/2", [[-1.25, -.240, .92], [1.25, -.240, .92]], Qp, "feed", "main across the room"); add(FEED, "2", [[1.25, -.225, .92], [1.8, -.188, .92], [2.95, -.188, .92], [2.95, -.20, .92]], hout[1, 1] + hout[1, -1], "feed", "to the wall racks"); add(FEED, "2", [[-2.25, -.222, .92], [-2.95, -.20, .92]], hout[-1, 1] + hout[-1, -1], "feed", "to the wall racks")
    return P
def fill(p):
    """share of what the pipe can carry half full on the Moon, piece by piece: sloping pieces as open streams, upright pieces as a film round the wall"""
    w = 0
    for a, b in zip(p["pts"], p["pts"][1:]):
        L = math.dist(a, b); S = (a[1] - b[1]) / L; d = p["bore"] / 1000
        if S <= 0: return 9
        cap = 1000 * math.pi * d * d / 8 * vel(d / (8 if S > .9 else 4), S, 1.62, 1.5e-4); w = max(w, p["q"] / cap)
    return w
def judge(r):
    P = routes(r); f = lambda L: [(k, max(v for n, v in L if n == k)) for k in dict.fromkeys(n for n, _ in L)]
    P1 = f([(p["what"], round(p["q"] / 1000 / (math.pi * (p["bore"] / 1000) ** 2 / 4), 2)) for p in P if p["kind"] == "feed"]); D1 = f([(p["what"], round(fill(p), 2)) for p in P if p["kind"] in ("down", "collector")])
    G = max(p["q"] for p in P if p["kind"] == "gutter"); D1.append(("gutter 74 wide, 35 deep: depth over half", round(1000 * depth(G, .074, .01, 1.62) / 17.5, 2)))
    return P, P1, D1
T["gutter"] = (80, 74); T["drip"] = (8, 6)
def export(path):
    """the list the 3D model draws: millimetres, one entry a pipe, with the rooms it is in"""
    K, L = {}, []
    for r in BASE:
        for p in routes(r): K.setdefault((p["line"], p["tube"], p["kind"], p["what"], json.dumps([[round(1000 * v) for v in q] for q in p["pts"]])), []).append(r[1])
    for (line, tube, kind, what, pts), rooms in K.items(): L.append([line, round(T[tube][0] / 2, 1), kind, "".join(rooms), json.loads(pts)])
    open(path, "w").write("[\n" + ",\n".join(json.dumps(x, separators=(",", ":")) for x in L) + "\n]\n"); return len(L)
if __name__ == "__main__":
    if len(sys.argv) > 1: print("written", export(sys.argv[1]), "routes")
    for r in BASE:
        P, P1, D1 = judge(r); print(r, len(P), "pipes | P1", "PASS" if max(v for _, v in P1) <= 1.2 else "FAIL", sorted(P1, key=lambda a: -a[1])[:4], "| D1", "PASS" if max(v for _, v in D1) <= 1 else "FAIL", D1)
