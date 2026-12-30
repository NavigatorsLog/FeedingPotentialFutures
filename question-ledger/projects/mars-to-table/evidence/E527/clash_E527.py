"""E-527 D2: does any pipe run through anything? Distances from points every 10 mm along each pipe to every solid and every other pipe. AI safety gate not yet passed; human review required (DR-25)."""
import math, sys, json, numpy as np
from routes_E527 import *
from other_E527 import C as OTHER
GAP = .003; RB = .002          # least air between a pipe and a solid
def boxes(r):
    B = []; b = lambda n, x, y, z, w, h, d: B.append((n, np.array([x, y, z]), np.array([w, h, d]) / 2)); zs = [s * (k + .5) for k in range(7) for s in (-1, 1)]
    for z in zs:
        b("floor beam", 0, -.09, z, 6.82, .12, .05); b("panel strap plate", 0, -.417, z, 4.34, .012, .22)
        for x in (-1.55, -.31, .31, 1.55): b("panel strap", x, -.28, z, .02, .28, .02)
        for s in (-1, 1): b("floor post", s * 1.075, -1.2, z, .06, 2.1, .06)
    for k in range(-6, 7):
        for j in range(-3, 4): b("water panel", j * .62, -.36, k, .56, .10, .86)
    for x in (-OUT, -IN, IN, OUT): b("track", x, -.04, 0, .05, .02, 12.47)
    P4 = [-2.4035, -1.20175, 0, 1.20175, 2.4035]
    for s in (-1, 1):
        for e in (-1, 1):
            for d in P4: b("rack post", e * IN, 2.23, s * 3.80 + d, .06, 4.46, .06); b("rack post", e * OUT, 1.12, s * 3.80 + d, .06, 2.24, .06)
            for x in (.7875, 1.4225, 2.985):
                for y in LEV[:2]: b("shelf", e * x, y - .125, s * 3.80, .536, .035, RUN)
                if x < 2:
                    b("upper deck", e * x, 2.68, s * 3.80, .536, .04, RUN); b("upper lamps", e * x, 4.055, s * 3.80, .50, .05, RUN)
                b("rack top", e * x, 2.244, s * 3.80, .536, .012, RUN)
                for y in (1.09, 2.205): b("lamps", e * x, y, s * 3.80, .50, .05, RUN)
    for (x, k, z, i, c) in trays(r): b("tray", x, LEV[k] - .055, z, *((.55, .11, .60) if i < 8 else (.60, .11, .55)))
    for e in (-1, 1):
        for d in (-.578, 0, .578): b("rack post", e * 2.008, 1.12, 7.536, .06, 2.24, .06) if not d else b("rack post", e * 2.008 + d, 1.12, 7.536, .06, 2.24, .06)
        for y in LEV[:2]: b("shelf", e * 2.008, y - .125, 7.221, 1.217, .035, .536)
    b("coil unit", 0, 1.15, 7.283, 2.4, 1.6, .5)
    for x in (1.25, 1.55): b("plate exchanger", x, -1.39, .85, .15, .50, .25)
    for x, z in ((-.85, .75), (-.45, .75), (1.0, -.2), (1.4, -.2)): b("pump", x, -1.35, z + .03, .22, .36, .44)
    for s in (-1, 1): b("supply duct", s * 2.5, 3.2, -.15, .96, .8, 12.5)
    b("filter", -2.25, -.66, .92, .26, .42, .26)
    b("condensate lamp", -.12, -.87, 2.78, .11, .34, .11)
    return B
CYL = lambda r: [("nutrient tank", -.5, 1.9, .4815, -1.65, -.55), ("condensate tank", -.65, 2.75, .25, -1.35, -.73)] + [("stock tank", 1.45 + i * .52, 1.9, math.cbrt(v / 1000 / (math.pi * 2.4)), -1.158, -1.158 + 2.4 * math.cbrt(v / 1000 / (math.pi * 2.4))) for i, v in enumerate(BASE[r]["stock_L"])]
def samp(p, n=.01):
    o = []
    for a, b in zip(p, p[1:]): k = max(1, int(math.dist(a, b) / n)); o += [[a[i] + (b[i] - a[i]) * j / k for i in range(3)] for j in range(k)]
    return np.array(o + [p[-1]])
def check(r, move=None):
    P = [dict(p) for p in routes(r)]; bad = {}
    if move: P[move[0]]["pts"] = [[q[i] + move[1][i] for i in range(3)] for q in P[move[0]]["pts"]]
    L = [p for p in P if p["kind"] != "drip"]; B, Y = boxes(r), CYL(r); note = lambda a, b, at, d: bad.setdefault((a, b), []).append((round(float(d) * 1000), [round(float(v), 2) for v in at]))
    S = [samp(p["pts"]) for p in L]
    for p, s in zip(L, S):
        if p["kind"] == "gutter": hw = np.array([.045, .0175, .0]); R = .0
        else: hw = np.zeros(3); R = p["od"] / 2000
        if p["kind"] == "gutter" and "far" in p["what"]: hw = np.array([0, .0175, .045])
        for n, c, h in B:
            d = np.linalg.norm(np.maximum(np.abs(s - c) - h - hw, 0), axis=1) - R; i = int(d.argmin())
            lim = 0 if n in ("tray", "shelf", "upper deck") and p["kind"] == "gutter" else GAP
            if (n == "pump" or n == "filter") and p["what"] in ("suction", "pump outlet", "trunk, with filter F-NS-Gn"): continue          # these end at the pump
            if d[i] < lim: note(p["what"], n, s[i], d[i])
        for n, x, z, rr, y0, y1 in Y:
            into = n == "nutrient tank" and p["what"] in ("last stretch to the tank", "suction")
            rad = np.hypot(s[:, 0] - x, s[:, 2] - z) - rr; hy = np.maximum(np.maximum(y0 - s[:, 1], s[:, 1] - y1), 0); d = np.hypot(np.maximum(rad, 0), hy) - R; i = int(d.argmin())
            if d[i] < GAP and not into: note(p["what"], n, s[i], d[i])
        # shell liner above the floor, skirt and shell below it
        zz = np.maximum(np.abs(s[:, 2]) - 6.8335, 0) / 1.825; rlim = 3.699 * np.sqrt(np.maximum(1 - zz ** 2, 0)); d = rlim - np.hypot(s[:, 0], s[:, 1] - 1.275) - R; i = int(d.argmin())
        if d[i] < GAP: note(p["what"], "shell liner", s[i], d[i])
        k = (s[:, 1] < -.17) & (np.abs(s[:, 2]) < 6.83); 
        if k.any(): d = 3.57 - np.hypot(s[k, 0], s[k, 1] - 1.275) - R; i = int(d.argmin()); (d[i] < GAP) and note(p["what"], "skirt", s[k][i], d[i])
    # pipe against pipe: lines that join are allowed to touch within 150 mm of the joint
    A = [(p, s, p["od"] / 2000 if p["kind"] != "gutter" else .02) for p, s in zip(L, S)] + [(dict(what="other: " + o["line"], pts=o["pts"], kind="other", line=o["line"]), samp(o["pts"]), o["od"] / 2000) for o in OTHER]
    lo = np.array([s.min(0) - R for _, s, R in A]); hi = np.array([s.max(0) + R for _, s, R in A])
    for i in range(len(L)):
        for j in range(i + 1, len(A)):
            if (lo[i] - GAP > hi[j]).any() or (lo[j] - GAP > hi[i]).any(): continue
            p, s, R = A[i]; o, t, Q = A[j]; D = np.sqrt(((s[:, None] - t[None]) ** 2).sum(2)); 
            if p["line"] == o.get("line"):
                for e in (p["pts"][0], p["pts"][-1]):
                    if np.sqrt(((t - np.array(e)) ** 2).sum(1)).min() < Q + .06: D[np.linalg.norm(s - np.array(e), axis=1) < .15 + Q] = 9
                for e in (o["pts"][0], o["pts"][-1]):
                    if np.sqrt(((s - np.array(e)) ** 2).sum(1)).min() < R + .06: D[:, np.linalg.norm(t - np.array(e), axis=1) < .15 + R] = 9
            m = D.min()
            if m < R + Q + GAP: k = np.unravel_index(D.argmin(), D.shape); note(p["what"] + " (" + p["line"] + ")", o["what"] + " (" + o["line"] + ")", s[k[0]], m - R - Q)
    return bad, len(L)
def joined(r):
    """every pipe must begin and end on something: the water's next pipe, the tank, the pump, or a tray (added after the model's pipe-end check found two downpipes a room that ended in the air)"""
    P = routes(r); S = [samp(p["pts"]) for p in P]; R = [.045 if p["kind"] == "gutter" else p["od"] / 2000 for p in P]; tank = np.array([-.5, 1.9]); bad = []
    for i, p in enumerate(P):
        for w, e in (("start", p["pts"][0]), ("end", p["pts"][-1])):
            e = np.array(e); near = min(np.sqrt(((S[j] - e) ** 2).sum(1)).min() - R[j] - R[i] for j in range(len(P)) if j != i and P[j]["line"][:5] == p["line"][:5])
            if near <= .005 or math.hypot(*(e[[0, 2]] - tank)) < .4815 + .03 or (abs(e[2] - .945) < .05 and e[1] < -1): continue       # another pipe; the tank; a pump
            if w == "end" and p["kind"] == "drip" or w == "start" and p["kind"] in ("gutter", "collector"): continue                            # ends over a tray; closed upper ends
            if w == "end" and p["kind"] == "feed" and p["what"].startswith(("riser", "main", "feed")): continue                                  # closed ends past the last branch
            bad.append((p["what"], w, [round(float(v), 2) for v in e], round(1000 * near)))
    return bad
def lifted(r, up=.05):
    """trays on their way out: lifted 50 mm and moved into the lane (lower shelves), or drawn along the row (upper tier)"""
    P = routes(r); S = np.concatenate([np.c_[samp(p["pts"]), np.full(len(samp(p["pts"])), (17.5 if p["kind"] == "gutter" else p["od"] / 2) / 1000)] for p in P]); w = 9
    for (x, k, z, i, c) in trays(r):
        e = math.copysign(1, x); hx, hz = (.275, .30) if i < 8 else (.30, .275)
        if i == 8: lo, hi = (x - hx, z - 1.0), (x + hx, z + hz)
        elif k == 2: lo, hi = (x - hx, 0 if z > 0 else z - 9), (x + hx, z + 9 if z > 0 else 0); lo, hi = (x - hx, min(z - hz, 0)), (x + hx, max(z + hz, 0))
        else: t = e * (0 if abs(x) < 1 else 2.21); lo, hi = (min(x, t) - hx, z - hz), (max(x, t) + hx, z + hz)
        u = up if k < 2 else 0; ylo, yhi = LEV[k] - .11, LEV[k] + u
        d = np.sqrt(np.maximum(np.maximum(lo[0] - S[:, 0], S[:, 0] - hi[0]), 0) ** 2 + np.maximum(np.maximum(ylo - S[:, 1], S[:, 1] - yhi), 0) ** 2 + np.maximum(np.maximum(lo[1] - S[:, 2], S[:, 2] - hi[1]), 0) ** 2) - S[:, 3]; w = min(w, d.min())
    return w
if __name__ == "__main__":
    for r in BASE:
        bad, n = check(r); print(r, n, "pipes and gutters,", len(bad), "kinds of clash")
        for k, v in sorted(bad.items(), key=lambda a: a[1][0][0])[:14]: print("   ", k, len(v), "worst", min(v))
        print("    ends on nothing:", joined(r))
        print("    least air round a tray on its way out: %.0f mm" % (1000 * lifted(r)))
    P = routes("G2"); i = next(k for k, p in enumerate(P) if p["what"] == "collector, inner racks"); print("decoy, a collector 60 mm nearer the middle:", list(check("G2", (i, (-math.copysign(.06, P[i]["pts"][0][0]), 0, 0)))[0])[:3])
    i = next(k for k, p in enumerate(P) if p["what"] == "downpipe, inner racks"); print("decoy, a downpipe 80 mm along the room:", list(check("G2", (i, (0, 0, .08)))[0])[:4])
