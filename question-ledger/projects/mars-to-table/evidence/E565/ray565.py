"""E-565: escape light on the floor by another ray tracer (Embree) on the triangles written out from the page. python3 ray565.py DUMP LAMPSPOTS.js OUT.json [high]   high: plants my own mistake, corridor lamps 0.195 m too high. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, re, numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
O = dict(C1=(4.35, -10.08, -1), G1=(4.35, 10.58, 1), G2=(13.05, -10.58, -1), G3=(13.05, 10.58, 1), G4=(21.75, -10.58, -1), CEL=(4.35, -10.08, -1)); I = {k: v["v"] for k, v in json.load(open("inputs_E565.json")).items() if k != "_about"}
OUT = re.compile(r"^crop|HV|CREW|ESCL|SIGN|CART|TROL"); CLEAR = {"glass", "water", "air"}
def lamps(f): return json.loads(re.search(r"LAMPS = (\[\[.*?\]\]);", open(f).read(), re.S)[1])
def scene(DL, s):
    n = "SP" if s[0] == "S" else "C1" if s == "CEL" else s; J = json.load(open(f"{DL}/{n}.json")); A = np.load(f"{DL}/{n}.npy", mmap_mode="r"); i = 0; T = []; who = []
    for m in J["meshes"]:
        t = np.asarray(A[i:i + m["n"]], np.float32); i += m["n"]; p = m["part"] or "?"
        if OUT.search(p) or str(m["mat"]) in CLEAR: continue
        T.append(t); who += [p + "|" + str(m["mat"])] * len(t)
    S = rs.EmbreeScene(); TriangleMesh(S, np.ascontiguousarray(np.concatenate(T))); return S, np.array(who), np.concatenate(T)
def gone(s, x, z): return s == "S1" and abs(x - 3.25) < .02 and abs(z - .83) < .02 or s[0] == "G" and 6.20 < abs(z) < 6.315 and (.50 < abs(x) < 1.70 or 2.70 < abs(x) < 3.30)   # A3: between a rack end and its water pipes; A4: inside a clamp
def points(P, s):   # the points of light565.py, in the frame the triangles are in
    q = np.array([p[1:3] for p in P if p[0] == s], float); base = -2.25 if s == "CEL" else .195 if s[0] == "S" else 0.
    if s in O: X, Z, g = O[s]; q = np.c_[g * (q[:, 0] - X), g * (q[:, 1] - Z)]
    q = np.array([v for v in q if not gone(s, *v)]); return np.c_[q[:, 0], np.full(len(q), base + I["point_height_m"]), q[:, 1]], base
def light(S, L, q, base):   # one row a lamp: lux at every point
    R = np.zeros((len(L), len(q)))
    for j, l in enumerate(L):
        o = np.array([l[1], l[2] - .05, l[3]]); d = q - o; n = np.linalg.norm(d, axis=1); h = l[2] - .05 - base; k = n <= I["far_m"]; t = S.run(np.repeat(o[None].astype(np.float32), k.sum(), 0), (d[k] / n[k][:, None]).astype(np.float32), dists=(n[k] - .002).astype(np.float32), query="INTERSECT"); v = np.zeros(len(q)); w = np.where(k)[0][t < 0]; v[w] = h * h / n[w] ** 4; R[j] = v
    return R * I["lamp_lm"] / np.pi
def verdict(A):
    E = A.sum(0); dead = (E[None] - A).min(); return dict(lamps=len(A), points=A.shape[1], average=round(float(E.mean()), 1), least=round(float(E.min()), 2), most=round(float(E.max()), 1), one_dead=round(float(dead), 2), ok=bool(E.mean() >= I["average_lux"] and E.min() >= I["least_lux"] and E.max() / max(E.min(), 1e-9) <= I["ratio"] and dead >= I["one_lamp_out_lux"]))
if __name__ == "__main__":
    DL, f, out = sys.argv[1:4]; L = lamps(f); P = json.load(open("see_GV.json"))["P"]; R = {}
    if "high" in sys.argv: L = [[l[0], l[1], l[2] + (.195 if l[0][0] == "S" else 0), *l[3:]] for l in L]
    for s in sorted({p[0] for p in P}): S, who, T = scene(DL, s); q, b = points(P, s); R[s] = verdict(light(S, [l for l in L if l[0] == s], q, b)); print(s, R[s], flush=True)
    json.dump(R, open(out, "w"), indent=1)
