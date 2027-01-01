"""E-562: every line of a growth room as the live model draws it, with what it is, its tube and its foam. Cables are not in it (E-561). AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np
I = json.load(open("/home/claude/e562w/inputs_E562.json")); I.update({k: x for k, x in json.load(open("/home/claude/e562w/inputs_A2.json")).items() if k[0] != "_"}); v = lambda k: I[k]["v"]; DL = "/tmp/dl_562"
ROUTES = json.load(open("/home/claude/e502_walk/src/pipes.json")); SERV = json.load(open("/home/claude/e502_walk/src/services.json"))
def near(a, b): return math.dist(a, b)
class L:
    """pts in metres; r as drawn; od, t of the tube in mm; temp names the case temperature; drain: must keep its fall"""
    def __init__(s, part, mat, r, pts, name):
        P = np.array(pts, float); P = P[np.r_[True, np.linalg.norm(np.diff(P, axis=0), axis=1) > 1e-6]]; s.part, s.mat, s.r, s.P, s.name = part, mat, r, P, name; s.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s.len = float(s.S[-1])
    def at(s, u): i = min(max(np.searchsorted(s.S, u) - 1, 0), len(s.P) - 2); w = (u - s.S[i]) / (s.S[i + 1] - s.S[i]); return s.P[i] + w * (s.P[i + 1] - s.P[i])
    def dirn(s, u): i = min(max(np.searchsorted(s.S, u) - 1, 0), len(s.P) - 2); d = s.P[i + 1] - s.P[i]; return d / np.linalg.norm(d)
    def dist(s, Q):
        a, d = s.P[:-1], np.diff(s.P, axis=0); w = np.clip(((Q[:, None] - a) * d).sum(2) / (d * d).sum(1), 0, 1); return np.linalg.norm(Q[:, None] - a - w[..., None] * d, axis=2).min(1)
KIND = {"P-CW-Gn": ("half loop", 13), "HX-CW-Gn": ("cold supply", 13), "SV-CW": ("cold", 13), "SV-EM": ("emergency", 13), "TK-CD-Gn": ("condensate", 0), "WM-Gn": ("fire", 0), "TK-WM": ("fire", 0), "SV-W": ("small", 0), "SV-E": ("feeder", 0), "A-BR": ("air", 0), "NS-Gn-01": ("plant food", 0), "NS-Gn-02": ("plant food", 0), "NS-Gn-04": ("plant food", 0)}
def room(g, dl=DL):
    J = json.load(open(f"{dl}/{g}.json"))["lines"]; out = []; n = {}; half = v("half_loop_od_mm")[g]
    names = {}
    for nm, r, role, rooms, mm in ROUTES:
        if g[1] in rooms: names.setdefault((nm, round(r, 1)), []).append((np.array(mm[0]) / 1000, role))
    for e in SERV[g]:
        if e[1] in ("pipe", "duct"): names.setdefault((e[2], round(e[4], 1)), []).append((np.array(e[5][0]) / 1000, e[0]))
    for l in J:
        if not l["pipe"] or l["part"] not in KIND: continue
        part, r = l["part"], l["r"]; c = names.get((part, round(1000 * r, 1)), []); q = np.array(l["pts"][0]); best = min(c, key=lambda a: near(a[0], q), default=None); role = best[1] if best and near(best[0], q) < .02 else ""
        n[part] = n.get(part, 0) + 1; x = L(part, l["mat"], r, l["pts"], f"{part}/{n[part]}" + (f" {role}" if role else "")); kind, foam = KIND[part]; d = round(2000 * r, 1); foam = 14 if part == "SV-CW" and d > 90 else foam
        x.kind, x.foam, x.role = kind, foam, role; x.drain = part == "NS-Gn-02" or part == "TK-CD-Gn" and r > .02; x.metal = "Al" if kind == "air" else "316L" if kind == "small" and not (role or "").startswith("NS") else "Ti-2"; x.wet = 0 if kind == "air" or (role or "").startswith("CO2") else 1
        od = d - 2 * foam if kind != "condensate" else {48.0: 38.1, 36.0: 25.4}.get(d, d)
        if part in ("P-CW-Gn", "HX-CW-Gn"): od = half; x.true_r = (half / 2 + foam) / 1000
        else: x.true_r = r
        x.od = min([float(k) for k in v("wall_mm")], key=lambda k: abs(k - od)) if kind != "air" else d; x.t = .64 if kind == "air" else v("wall_fire_mm").get(str(x.od), v("wall_mm").get(str(x.od))) if kind == "fire" else v("wall_mm")[str(x.od) if str(x.od) in v("wall_mm") else f"{x.od:g}"]
        x.off = abs(x.od - od); x.temp = {"half loop": "half loop supply" if l["mat"] == "teal" else "half loop return", "cold": "cold supply" if l["mat"] == "blue" else "cold return", "cold supply": "cold supply", "emergency": "emergency", "plant food": "plant food"}.get(kind, "air"); out.append(x)
    return out
def gutters(g): return [(f"gutter {i}", np.array(mm, float) / 1000) for i, (nm, r, role, rooms, mm) in enumerate(ROUTES) if role == "gutter" and g[1] in rooms]
def drips(g): return [np.array(mm, float) / 1000 for nm, r, role, rooms, mm in ROUTES if role == "drip" and g[1] in rooms]
I["wall_mm"]["v"].setdefault("76.2", 0.89)   # A1: from inputs_E558.json, D-805
PUMPS = [(-.85, .75), (-.45, .75), (1.0, -.20), (1.4, -.20)]
def hose(a, e):
    """does this end stop at a pump? Then a short hose stands between them (A3), and the pump does not hold the pipe"""
    p = a.P[e]
    if a.part == "NS-Gn-04" and a.od in (31.75, 60.33) and abs(p[2] - .92) < .03: return True   # where a main leaves the pipe across the room (A3)
    return a.part in ("P-CW-Gn", "NS-Gn-01", "NS-Gn-04") and p[1] < -1.05 and any(abs(p[0] - x) < .03 and -.02 < p[2] - z < .24 for x, z in PUMPS)
def span(od): return next(m for d, m in v("span_mm_to_m") if od <= d + .05)
if __name__ == "__main__":
    import collections
    for g in ("G1", "G2", "G3", "G4"):
        R = room(g); c = collections.defaultdict(lambda: [0, 0., 0.])
        for x in R: k = (x.part, x.kind, x.od, x.t, round(2000 * x.true_r, 1), round(2000 * x.r, 1), x.metal, x.drain); c[k][0] += 1; c[k][1] += x.len; c[k][2] = max(c[k][2], x.off)
        print(g, len(R), round(sum(x.len for x in R), 1), "gutters", len(gutters(g)), round(sum(np.linalg.norm(p[1] - p[0]) for _, p in gutters(g)), 1), "drips", len(drips(g)))
        if g in ("G1", "G4"): [print("   ", k, a[0], round(a[1], 1), "off", round(a[2], 1)) for k, a in sorted(c.items(), key=str)]
