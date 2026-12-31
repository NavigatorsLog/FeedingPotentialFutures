"""E-550: the rules of prereg_E550.md on the layout. Space, doors, heads, hands and speeds by check_E544.run, unchanged. python3 judge.py SP.json C1.json DUMP DOORS OUT     AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys, numpy as np
a = [os.path.abspath(x) for x in sys.argv[1:6]]; os.chdir("/home/claude/e544w"); sys.path[:0] = ["/home/claude/e544w"]; sys.argv = ["x"]
import check_E544 as CK
I = json.load(open("/home/claude/e550w/inputs_E550.json")); v = lambda k: I[k]["v"]; A, B = json.load(open(a[0])), json.load(open(a[1])); PL = json.load(open("places_E544.json")); bad = {}; near = []
T = A["things"]; box = [t for t in T if t["id"].startswith("FC-SP") and t["shape"] == "box"]; pipes = [t for t in T if t["shape"] == "round"]
# 1 all sixteen, each in its own piece
n = {l: [sum(1 for t in box if t["loop"] == l and 8.7 * i < t["c"][0] - .35 and t["c"][0] + .35 < 8.7 * (i + 1)) for i in range(3)] for l in "HE"}; bad["1 all sixteen"] = [] if n == {"H": v("coils")["habitat loop"], "E": v("coils")["emergency loop"]} else [n]
# 2 there and back: follow the pipe from the main to the cooler and from the cooler to the other main
def ends(p, q): return min(np.linalg.norm(np.subtract(p[e], a_ + np.clip(np.dot(np.subtract(p[e], a_), b_ - a_) / max(1e-12, np.dot(b_ - a_, b_ - a_)), 0, 1) * (b_ - a_))) for e in (0, -1) for a_, b_ in zip(map(np.array, q), map(np.array, q[1:])))
bad["2 there and back"] = []; M = v("mains"); HV = {t["id"]: t for t in T if t["id"].startswith("HV-")}
for t in box:
    k = int(t["id"][-2:])
    for w in "SR":
        br = [p for p in pipes if p["id"] == t["id"] + w]
        if not br: bad["2 there and back"].append([t["id"], "no pipe " + ("there" if w == "S" else "back")]); continue
        br = br[0]; c, s = np.array(t["c"]), np.array(t["s"]) / 2; d = np.linalg.norm(np.maximum(abs(np.array(br["pts"][-1]) - c) - s, 0)); hd = [p for p in pipes if p.get("group") == br["group"] and p["id"].endswith(w + "h")]; ri = [p for p in pipes if p.get("group") == br["group"] and p["id"].endswith(w) and p["id"].startswith("CW-")]
        ok = d < .03 and hd and ri and ends(br["pts"], hd[0]["pts"]) < .005 and min(ends(ri[0]["pts"], hd[0]["pts"]), ends(hd[0]["pts"], ri[0]["pts"])) < .005; mn = M[("CW-SP-0" if t["loop"] == "H" else "CW-EM-0") + ("1" if w == "S" else "2")]; rx = v("mains_reach_x")["CW-SP" if t["loop"] == "H" else "CW-EM"]
        q = ri[0]["pts"][0] if ri else [0, 0, 0]; ok = ok and abs(q[1] - mn[0]) < .005 and abs(q[2] - mn[1]) < .005 and rx[0] <= q[0] <= rx[1]
        if not ok: bad["2 there and back"].append([t["id"], w, "does not reach its main"])
        if f"HV-{br['group']:02d}{w}" not in HV: bad["2 there and back"].append([t["id"], w, "no hand valve"])
# 3, 4 galley
D, W = B["drains"], B["supply"]; X = {"SAN-C1": [.36, .96, -.4, .6], "DW-C1": [.36, .97, .65, 1.25], "HWS-C1": [.36, .76, 1.3, 1.8], "CO-C1": [2.82, 3.44, 2.22, 2.88], "HW-C1": [2.93, 3.44, 1.87, 2.08], "PL-C1": [2.8, 3.44, .35, .79]}; bad["3 galley"], bad["4 drains fall"] = [], []
inx = lambda q, m: X[m][0] + .01 <= q[0] <= X[m][1] - .01 and X[m][2] + .01 <= q[2] <= X[m][3] - .01
for m in v("galley_water"):
    if m != "SAN-C1" and not any(inx(p[-1], m) for p in W.values()): bad["3 galley"].append([m, "no water"])   # W-C1-01 already ends at the sink (E-545)
for m in v("galley_drains"):
    if not any(inx(p[0], m) for p in D.values()): bad["3 galley"].append([m, "no drain"])
for k, p in D.items():
    for a_, b_ in zip(p, p[1:]):
        h = math.hypot(b_[0] - a_[0], b_[2] - a_[2]); f = a_[1] - b_[1]
        if f < v("drain_slope") * h - 1e-6 or f < -1e-9: bad["4 drains fall"].append([k, a_, b_, round(f, 4)])
    e = p[-1]; o = [ends(p, q) for j, q in D.items() if j != k]
    if abs(e[1] - (-.600 + v("air_gap_mm") / 1000)) > .002 and min(ends([p[-1], p[-1]], q) for j, q in D.items() if j != k) > .005: bad["4 drains fall"].append([k, "ends at neither the funnel nor another drain", e])
S = json.load(open("/home/claude/e550w/sums_E550.json")); sl = min((a_[1] - b_[1]) / math.hypot(b_[0] - a_[0], b_[2] - a_[2]) for p in D.values() for a_, b_ in zip(p, p[1:]) if math.hypot(b_[0] - a_[0], b_[2] - a_[2]) > .02); od = B.get("od", 50.8); bad["5 runs off on the Moon"] = [] if sl >= S["least_slope"][str(od)]["Moon"] else [[od, sl, S["least_slope"][str(od)]["Moon"]]]
# 6 the rules of E-544
def run(things, levers, gone):
    ids = {t["id"] for t in things}; q = dict(things=things, levers=levers, crossings=[], holes=PL["holes"], needs=[], chains=[], trays=[], gone_parts=["FC-SP"], gone_lines=gone); r = CK.run(q, a[2], a[3])
    for k, w in r["bad"].items(): bad.setdefault("6 " + k[2:], []).extend([x for x in w if x[0] != "not in a tray" and x not in bad.get("6 " + k[2:], []) and k[0] != "1"])
    near.extend(r["report"]["within 30 mm"]); print("  judged", len(things), flush=True); return r["report"].get("speeds", {})
sp = {}; new = []
for t in T: t = dict(t); t["kind"] = t.get("kind", "stub") if t["shape"] == "round" or t["id"].startswith("HV") else "stub"; t["joins_old"] = {"H": ["SV-CW", "CW"], "E": ["SV-EM", "CW-EM"]}.get(t.get("loop"), []); new.append(t)
G = {}; [G.setdefault(t.get("group") or next(p["group"] for p in pipes if p["id"] == t["id"] + "S"), []).append(t) for t in new]
for g, l in sorted(G.items()):
    gone = [[[[q["pts"][0][0], .11, s * .97], [q["pts"][0][0], .24, s * 1.17]], .032] for q in l if q["shape"] == "round" and q["id"].startswith("CW-") and not q["id"].endswith("h") for s in [1 if q["pts"][-1][2] > 0 else -1]]   # the sleeve in the edge of the deck
    sp.update(run(l, [x for x in A["levers"] if x["id"] in {t["id"] for t in l}], gone))
K = {t["id"]: CK.shape(t) for t in new}; Q = {k: s.surf() for k, s in K.items()}   # groups against each other
gi = {t["id"]: g for g, l in G.items() for t in l}; ids = list(K)
for i, x in enumerate(ids):
    for y in ids[i + 1:]:
        if gi[x] != gi[y] and (K[x].lo < K[y].hi + .02).all() and (K[y].lo < K[x].hi + .02).all():
            d = CK.dist(K[x], K[y], Q[x], Q[y])
            if d < v("gaps")["between"]: bad["6 nothing touches"].append([x, y, round(d, 4)])
wd = lambda p: [[4.35 - q[0], q[1], -10.08 - q[2]] for q in p]; g = [dict(id=k, shape="round", pts=wd(p), d=od / 1000, kind="stub", joins=[j for j in D], joins_old=["DW-C1", "SAN-C1", "HWS-C1", "WT-C1", "CO-C1", "PL-C1"], space="C1") for k, p in D.items()] + [dict(id=k, shape="round", pts=wd(p), d=.0127, kind="stub", joins=[j for j in W], joins_old=["DW-C1", "SAN-C1", "HWS-C1", "WT-C1", "CO-C1", "PL-C1", "HW-C1", "SV-W"], space="C1") for k, p in W.items()]
gone = [[wd([[p[0][0], -.10, p[0][2]], [p[0][0], .045, p[0][2]]]), od / 2000 + .014] for p in D.values()] + [[wd([[x, -.10, z], [x, .045, z]]), .021] for x, z in ((3.30, 2.10), (.42, .90), (.42, 1.62))]
run(g, [], gone); ok = not any(bad.values()); json.dump(dict(passes=ok, bad=bad, speeds=sp, least_slope=round(sl, 4), within_30_mm=sorted(near, key=lambda q: q[2])[:40]), open(a[4], "w"), indent=1); print("PASS" if ok else "FAIL"); [print(" ", k, w[:12]) for k, w in bad.items() if w]; print("fastest", max(sp.values()) if sp else None, "least fall", round(sl, 4)); print(sorted(near, key=lambda q: q[2])[:12])
