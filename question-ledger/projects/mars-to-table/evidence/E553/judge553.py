"""E-553: the layout rules of amendments A2, A4 and A5 on a layout. Space, doors, heads, hands and speeds by check_E544.run, unchanged. python3 judge553.py SP.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, os, sys, numpy as np
a = [os.path.abspath(x) for x in sys.argv[1:3]]; os.chdir("/home/claude/e544w"); sys.path[:0] = ["/home/claude/e544w"]; sys.argv = ["x"]
import check_E544 as CK
I = json.load(open("/home/claude/e553w/inputs_E553.json")); C = I["coolers"]["v"]; W = json.load(open("/home/claude/e553w/coolers_A3.json"))["coolers"]; I5 = json.load(open("/home/claude/e550w/inputs_E550.json")); v5 = lambda k: I5[k]["v"]
A = json.load(open(a[0])); PL = json.load(open("places_E544.json")); T = A["things"]; by = {t["id"]: t for t in T}; bad = {}; near = []; box = [t for t in T if t["id"].startswith("FC-SP") and t["shape"] == "box"]; M = v5("mains")
def on(p, q): return min(np.linalg.norm(np.subtract(p, a_ + np.clip(np.dot(np.subtract(p, a_), b_ - a_) / max(1e-12, np.dot(b_ - a_, b_ - a_)), 0, 1) * (b_ - a_))) for a_, b_ in zip(map(np.array, q), map(np.array, q[1:])))
ends = lambda p, q: min(on(p[0], q), on(p[-1], q)); touch = lambda t, p: float(np.linalg.norm(np.maximum(abs(np.array(p) - t["c"]) - np.array(t["s"]) / 2, 0)))
r1 = bad["1 twelve, in their piece, true size"] = []
if {t["id"][-2:] for t in box} != set(W): r1.append(["which coolers", sorted({t["id"][-2:] for t in box} ^ set(W))])
for t in box:
    w = W.get(t["id"][-2:]); 
    if not w: continue
    L = C[w["type"]][5]; s = [L, .22, .43] if w["hung"] == "lying" else [L, .43, .22]; p = w["piece"]
    if max(abs(np.array(t["s"]) - s)) > 1e-6 or not 8.7 * (p - 1) < t["c"][0] - L / 2 < t["c"][0] + L / 2 < 8.7 * p: r1.append([t["id"], t["s"], round(t["c"][0], 2)])
r2 = bad["2 there and back"] = []; r3 = bad["3 every drain reaches the waste line"] = []; ww = next(t for t in PL["things"] if t["id"] == "WW-SP-01")["pts"]; cd = by.get("CD-SP-01")
if not cd: r3.append("no CD-SP-01")
elif ends(cd["pts"], ww) > .014: r3.append(["CD-SP-01 does not reach WW-SP-01", round(ends(cd["pts"], ww), 3)])
for t in box:
    i = t["id"][-2:]; w = W.get(i) or {}; l = t["loop"]
    for k in "SR":
        br = by.get(t["id"] + k); hd = br and by.get(f"CW-{'SP' if l == 'H' else 'EM'}-{br['group']:02d}{k}h"); ri = br and by.get(f"CW-{'SP' if l == 'H' else 'EM'}-{br['group']:02d}{k}")
        if not (br and hd and ri): r2.append([t["id"], "no pipe " + k]); continue
        mn = M[("CW-SP-0" if l == "H" else "CW-EM-0") + ("1" if k == "S" else "2")]; rx = v5("mains_reach_x")["CW-SP" if l == "H" else "CW-EM"]; q = ri["pts"][0]
        if touch(t, br["pts"][-1]) > .03 or ends(br["pts"], hd["pts"]) > .005 or min(ends(ri["pts"], hd["pts"]), ends(hd["pts"], ri["pts"])) > .005 or abs(q[1] - mn[0]) > .005 or abs(q[2] - mn[1]) > .005 or not rx[0] <= q[0] <= rx[1]: r2.append([t["id"], k, "does not reach"])
        if f"HV-{br['group']:02d}{k}" not in by: r2.append([t["id"], k, "no hand valve"])
    d = by.get(t["id"] + "D"); h = d and by.get(f"CD-SP-{d['group'] + 10}h"); r = d and by.get(f"CD-SP-{d['group'] + 10}")
    if not (d and h and r and cd): r3.append([t["id"], "no drain"]); continue
    if touch(t, d["pts"][-1]) > .03 or ends(d["pts"], h["pts"]) > .005 or min(ends(r["pts"], h["pts"]), ends(h["pts"], r["pts"])) > .005 or on(r["pts"][0], cd["pts"]) > .005: r3.append([t["id"], "its drain does not reach CD-SP-01"])
r4 = bad["4 no wet cooler by a switchboard"] = [[t["id"], n] for t in box for n, (x0, x1, s) in I["boards_x"]["v"].items() if s == (1 if t["c"][2] > 0 else -1) and t["c"][0] + t["s"][0] / 2 > x0 - .3 + 1e-6 and t["c"][0] - t["s"][0] / 2 < x1 + .3 - 1e-6]
r5 = bad["5 air in and out in every piece"] = []
for p in (1, 2, 3):
    for n, z in (("AO", -.165), ("AI", .165)):
        t = by.get(f"{n}-SP-{p}")
        if not t or not 8.7 * (p - 1) + .2 < t["c"][0] < 8.7 * p - .2 or abs(t["c"][2] - z) > .02 or t["c"][1] + t["s"][1] / 2 < 2.719 - (.1435 if p == 1 else .125) - .03: r5.append([n, p, t and t["c"]])
def run(things, levers, gone):
    q = dict(things=things, levers=levers, crossings=[], holes=PL["holes"], needs=[], chains=[], trays=[], gone_parts=["FC-SP"], gone_lines=gone); r = CK.run(q, "/tmp/dl_e550a", "/home/claude/e549w/doors")
    for k, w in r["bad"].items(): bad.setdefault("6 " + k[2:], []).extend([x for x in w if x[0] != "not in a tray" and k[0] != "1"])
    near.extend(r["report"]["within 30 mm"]); return r["report"].get("speeds", {})
sp = {}; new = []
for t in T: t = dict(t); t["kind"] = t.get("kind", "stub") if (t["shape"] == "round" and t.get("loop") in ("H", "E")) or t["id"].startswith("HV") else "stub"; t["joins_old"] = {"H": ["SV-CW", "CW"], "E": ["SV-EM", "CW-EM"]}.get(t.get("loop"), t.get("joins_old", [])); new.append(t)
G = {}; [G.setdefault(t.get("group") or "rest", []).append(t) for t in new]
for g, l in G.items():
    gone = [[[[q["pts"][0][0], .11, s * .97], [q["pts"][0][0], .24, s * 1.17]], .032] for q in l if q["shape"] == "round" and q["id"].startswith("CW-") and not q["id"].endswith("h") for s in [1 if q["pts"][-1][2] > 0 else -1]]
    for q in l:   # amendment A4: the drain riser's own 34 mm hole through the edge of the deck
        if q["id"].startswith("CD-SP-1") and not q["id"].endswith("h") or q["id"] == "CD-SP-20": gone += [[[a_, b_], .017] for a_, b_ in zip(q["pts"], q["pts"][1:]) if min(a_[1], b_[1]) < .24 and max(a_[1], b_[1]) > .08]
    if g == "rest": gone = [[[[x - .1, -.25, -.28], [x + .1, -.25, -.28]], .02] for x in (8.7, 17.4)]   # its hole in the two inner walls
    sp.update(run(l, [x for x in A["levers"] if x["id"] in {t["id"] for t in l}], gone)); print("  judged", g, len(l), flush=True)
K = {t["id"]: CK.shape(t) for t in new}; Q = {k: s.surf() for k, s in K.items()}; gi = {t["id"]: t.get("group") or "rest" for t in new}; ids = list(K)
for i, x in enumerate(ids):
    for y in ids[i + 1:]:
        if gi[x] != gi[y] and not (x in by[y].get("joins", []) or y in by[x].get("joins", [])) and (K[x].lo < K[y].hi + .02).all() and (K[y].lo < K[x].hi + .02).all():
            d = CK.dist(K[x], K[y], Q[x], Q[y])
            if d < v5("gaps")["between"]: bad["6 nothing touches"].append([x, y, round(d, 4)])
r9 = bad["9 cold, warm and drain apart inside a group"] = []   # amendment A5
def sort_of(t):
    if t["shape"] == "box": return "box" if t["id"].startswith("FC-SP") else None
    b = t["id"].rstrip("h"); return "D" if b.startswith("CD-SP") else b[-1] if b[-1] in "SRD" else None
for i, x in enumerate(ids):
    for y in ids[i + 1:]:
        p, q = sort_of(by[x]), sort_of(by[y])
        if gi[x] != gi[y] or gi[x] == "rest" or None in (p, q) or p == q: continue
        if "box" in (p, q):
            bx, pi = (x, y) if p == "box" else (y, x)
            if by[pi].get("cooler") == bx[-2:]: continue
        if (K[x].lo < K[y].hi + .02).all() and (K[y].lo < K[x].hi + .02).all():
            d = CK.dist(K[x], K[y], Q[x], Q[y])
            if d < v5("gaps")["between"]: r9.append([x, y, round(float(d), 4)])
names = [t["id"] for t in T]; bad["8 every name once"] = sorted({n for n in names if names.count(n) > 1})
if cd:   # amendment A4: the waste line itself is excused, every other old line is not
    kc = CK.shape(cd); qc = kc.surf()
    for t in PL["things"]:
        if t["shape"] == "round" and t["id"] not in ("WW-SP-01",):
            kt = CK.shape(t)
            if (kc.lo < kt.hi + .02).all() and (kt.lo < kc.hi + .02).all():
                d = CK.dist(kc, kt, qc, kt.surf())
                if d < v5("gaps")["between"]: bad["6 nothing touches"].append(["CD-SP-01", "old line " + t["id"], round(float(d), 4)])
o = PL["things"]; hb = [t for t in o if t["shape"] == "round" and len(t["pts"]) == 2 and abs(t["pts"][0][0] - t["pts"][1][0]) > 5]; mt = {t["id"]: round(math.hypot(t["pts"][0][1] + .25, t["pts"][0][2] + .28) - t["d"] / 2 - t.get("foam", 0) - .008, 3) for t in hb}; bad["7 25 mm of metal round its hole in the inner walls"] = [[k, x] for k, x in mt.items() if x < .025]
ok = not any(bad.values()); json.dump(dict(passes=ok, bad=bad, speeds=sp, metal_round_the_hole=mt, within_30_mm=sorted(near, key=lambda q: q[2])[:40]), open(a[1], "w"), indent=1); print("PASS" if ok else "FAIL"); [print(" ", k, w[:10]) for k, w in bad.items() if w]; print("fastest", max(sp.values()) if sp else None); print(sorted(near, key=lambda q: q[2])[:8])
