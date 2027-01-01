"""E-558 A1: hoops with feet for the air ducts, lugs for the cable trays, clips for the cable bundles; then all of it as simple solids.
Proposes; judge558.py decides. python3 extras.py P.json LAYOUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np
import frame as F, clash as C, place3 as P
S = json.load(open("services_RevGR.json"))["sp"]; RK = json.load(open("racks.json")); FL = .195
TIGHT = [[3.3, 3.95], [4.95, 5.75], [12, 12.62], [13.62, 14.25], [20.7, 21.3], [22.3, 23]]; near = lambda x: any(a < x < b for a, b in TIGHT)
def basis(d, out): d = np.array(d, float); e = np.array(out, float); e = e - (e @ d) * d; e /= np.linalg.norm(e); return d, e, np.cross(d, e)
sol = []; who = {}
def add(name, kind, role, **k): sol.append(dict(name=name, kind=kind, role=role, **{a: (np.round(b, 4).tolist() if not isinstance(b, (int, float, str)) else b if isinstance(b, str) else round(float(b), 4)) for a, b in k.items()}))
def bx(name, role, lo, hi, **k): lo, hi = np.minimum(lo, hi), np.maximum(lo, hi); add(name, "box", role, c=(lo + hi) / 2, h=(hi - lo) / 2, ax=np.eye(3), **k)
def clamp(name, own, p, d, r, out, g, t=.008, w=.03, fw=.02, plate=True, to="shell"):
    """ring, foot and base plate"""
    d, e, s = basis(d, out); out = np.array(out, float); out /= np.linalg.norm(out); add(name, "ring", "clamp", own=own, c=p, d=d, r0=r, r1=r + t, w=w)
    if g > .003: add(name + "f", "box", "foot", own=own, c=p + out * (r + g / 2), h=[w / 2, g / 2, fw / 2], ax=[d, out, np.cross(d, out)] if abs(d @ out) < .05 else [s, out, np.cross(s, out)], to=to)
    if plate and g > .016: add(name + "p", "box", "plate", own=own, c=p + out * (r + g - .002), h=[.03, .002, .03], ax=[d, out, np.cross(d, out)] if abs(d @ out) < .05 else [s, out, np.cross(s, out)], to=to)
def rack_solids(used=None):
    """used: names of the bars that hold something; the others are left out (A7)"""
    """bars, posts and arms of the racks"""
    for i, r in enumerate(RK):
        r = r if used is None else {k: [b for j, b in enumerate(v) if (i, k, j) in used] if k in ("fronts", "arms", "singles", "extra") else v for k, v in r.items()}
        sg = r["slot"][2]; Z = lambda lo, hi: (np.array(lo) * [1, 1, sg], np.array(hi) * [1, 1, sg]); q = f"RK-{i + 1}"
        for j, b in enumerate(r["fronts"]):
            y, z, (xa, xb) = b["y"], b["z"], b["x"]; bx(f"{q}f{j}", "bar", *Z([xa, y - .015, z - .005], [xb, y + .015, z + .005]))
            for s, x in zip("ab", (xa, xb)): bx(f"{q}f{j}{s}", "post", *Z([x - .015, FL, z - .015], [x + .015, y + .015, z + .015]))
        for j, b in enumerate(r["arms"]):
            y, z, (xa, xb) = b["y"], b["z"], b["x"]; bx(f"{q}a{j}", "bar", *Z([xa, y - .005, z - .015], [xb, y + .005, z + .015]))
            for s, x in zip("ab", (xa, xb)): bx(f"{q}a{j}{s}", "arm", *Z([x - .01, y - .015, z - .015], [x + .01, y + .015, 1.932]))
        for j, b in enumerate(r.get("extra", [])): bx(f"{q}x{j}", "upright", b["lo"], b["hi"])
        for j, b in enumerate(r["singles"]):
            y, z, x = b["y"], b["z"], b["x"][0]; lo = b["on_bar"] + .0151 if "on_bar" in b else FL; bx(f"{q}s{j}", "upright" if "on_bar" in b else "post", *Z([x - .015, lo, z - .015], [x + .015, y + .015, z + .015]))
def main(pj, outp):
    D = json.load(open(pj)); L = {a.id: a for a in F.load("services_RevGR.json")}; held = {}
    F.v("metal_of").setdefault("SV-E", "Ti-2"); F.v("metal_of").setdefault("A-SP", "Ti-2"); F.v("metal_of").setdefault("A-BR", "Ti-2")
    occ = C.Occ(); n = 0
    def rackclip(a, u):
        for i, r in enumerate(RK):
            for k in ("fronts", "arms", "singles", "extra"):
                for j, b in enumerate(r.get(k, [])):
                    if a.id in b["holds"] and abs(b["holds"][a.id][0] - u) < .0095: return f"RK-{i + 1}", b
    for k, v in D["clamps"].items():
        a = L[k]
        for u, g, kind, out in v:
            n += 1; nm = f"CL-{n:03d}"; who[nm] = [k, u]; held.setdefault(k, []).append(u); p = a.at(u); d = a.dirn(u)
            if kind == "rack": clamp(nm, k, p, d, a.r, out, g, t=.003, w=.02, fw=.016, plate=False, to=rackclip(a, u)[0]); continue
            clamp(nm, k, p, d, a.r, out, g, to=kind)
            if kind == "hoop":
                z = math.copysign(.165, p[2]); R = next(R for x0, x1, R in P.DUCT(p[2]) if x0 < p[0] < x1); c = np.array([p[0], 2.719, z]); o = np.array([0, 2.719 - 1.275, z]); o /= np.linalg.norm(o); clamp(nm + "h", "A-SP", c, [1, 0, 0], R, o, 1.62 - math.hypot(2.719 - 1.275, z) - R, to="shell"); held.setdefault("duct" + ("-" if z < 0 else "+"), []).append(float(p[0]))
    hold = [(k, c[0]) for v_ in (D["clamps"], D["more"]) for k, v in v_.items() for c in v if c[2] == "rack"]; used = {(i, k, j) for i, r in enumerate(RK) for k in ("fronts", "arms", "singles", "extra") for j, b in enumerate(r.get(k, [])) if any(a in b["holds"] and abs(b["holds"][a][0] - u) < .0095 for a, u in hold)}
    for i, r in enumerate(RK):   # a side arm or an upright stands on the bar in front
        if any((i, k, j) in used for k in ("singles", "extra") for j in range(len(r.get(k, [])))): used.add((i, "fronts", 0))
    rack_solids(used)
    # the ducts' hoops and the cables' clips, from the placer
    for k, us in D["more_held"].items(): held[k] = list(us)
    for k, v in D["more"].items():
        e = next(e for e in S if e[0] == k); a = F.Line([e[0], "pipe", e[2], "x", e[4], e[5]])
        for u, g, kind, out in v:
            n += 1; who[f"CL-{n:03d}"] = [k, u]
            if kind == "rack": clamp(f"CL-{n:03d}", k, a.at(u), a.dirn(u), a.r, out, g, t=.003, w=.02, fw=.016, plate=False, to=rackclip(a, u)[0])
            else: clamp(f"CL-{n:03d}", k, a.at(u), a.dirn(u), a.r, out, g, to=kind)
    # flat ducts: two straps up to the shell beside the far end
    for e in S:
        if e[1] == "flat" and e[0].endswith("x"):
            q = np.array(e[5], float) / 1000; sg = np.sign(q[1, 2] - q[0, 2]); z = q[1, 2] - sg * .03; top = q[1, 1] + e[4][1] / 2000; n += 1
            for s in (-1, 1): x = q[1, 0] + s * (e[4][0] / 2000 - .03); bx(f"CL-{n:03d}{'ab'[s > 0]}", "strap", [x - .015, top, z - .002], [x + .015, 1.275 + math.sqrt(1.62 ** 2 - z * z), z + .002], own=e[0], to="shell")
            held.setdefault(e[0], []).append(.74)
    # cable trays: lugs up to the deck every 1.5 m; cable bundles: a clip at least every 1.4 m
    for e in S:
        if e[1] == "tray":
            w, h, d = [k / 1000 for k in e[4]]; c = np.array(e[5][0]) / 1000; m = int(math.ceil(w / 1.5)) + 1
            for x in np.linspace(c[0] - w / 2 + .1, c[0] + w / 2 - .1, m):
                n += 1; held.setdefault(e[0], []).append(float(x))
                for s in (-1, 1): bx(f"CL-{n:03d}{'ab'[s > 0]}", "lug", [x - .015, c[1] + h / 2, c[2] + s * (d / 2 - .02) - .015], [x + .015, .145, c[2] + s * (d / 2 - .02) + .015], own=e[0], to="deck")
    json.dump(dict(_about="E-558: every clamp, hoop, lug, bar, post and arm as a simple solid, metres, corridor frame", way=D["way"], blown={k: "a drain cock in every dip, handle 2.07 m above the floor" for k in ("WM-H2", "WM-4.35+e", "WM-13.05+e", "WM-21.75-e")} | {k: "the valves in the corridor, blown towards the habitat" for k in ("CW-SP-01", "CW-SP-02")} | {"NS-C1-02": "the valve at its foot, blown towards the coupling in C1"}, held=held, who=who, clamps=D["clamps"], anchors={k: v["anchor"] for k, v in D["summary"].items()}, solids=sol), open(outp, "w"), indent=0); from collections import Counter; print(len(sol), Counter(s["role"] for s in sol), "clamps", n)
if __name__ == "__main__": main(*sys.argv[1:3])
