"""E-565: the light of a growth room with the robot and the lifts in every place of A1. Used by find565.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
exec(open("ray565.py").read().split('if __name__')[0])
PO = np.load("poses.npz"); PP = json.load(open("see_GV.json"))["P"]
from scipy.spatial import cKDTree
CROPS = False; REST = cKDTree(PO["rest lifts"].mean(1))
def small(t): S = rs.EmbreeScene(); TriangleMesh(S, np.ascontiguousarray(t.astype(np.float32))); return S
POS = {"no robot": PO["rest lifts"], "rest": np.concatenate([PO["rest robot"], PO["rest lifts"]])}; POS.update({k: np.concatenate([PO[k], PO["rest lifts"]]) for k in PO.files if k.startswith("robot ")}); POS.update({k: np.concatenate([PO[k], PO["rest robot"]]) for k in PO.files if k.startswith("lift ")}); SC = {k: small(v) for k, v in POS.items()}
def fixed(DL, g):   # the room without bridge, arm and lifts
    J = json.load(open(f"{DL}/{g}.json")); A = np.load(f"{DL}/{g}.npy", mmap_mode="r"); i = 0; T = []; W = []
    for m in J["meshes"]:
        t = np.asarray(A[i:i + m["n"]], np.float32); i += m["n"]; p = m["part"] or "?"
        if OUT.search(p) and not (CROPS and p.startswith("crop")) or str(m["mat"]) in CLEAR or m["move"] in ("bridge", "carriage", "arm"): continue
        if p == "TEL-Gn" and m["inst"]: t = t[REST.query(t.mean(1))[0] > .002]   # only the lifts go out; their masts stay (they were lost at first)
        if not len(t): continue
        T.append(t); W += [p + "|" + str(m["mat"])] * len(t)
    if CROPS:   # the plants shade too (A6)
        D = np.load(f"/home/claude/e565w/crops_{g}.npz")
        for k in D.files:
            if not k.endswith("|g"): continue
            v, M = D[k], D[k[:-1] + "m"]; h = np.c_[v, np.ones(len(v), np.float32)]; x = np.einsum("nij,vj->nvi", M, h)[..., :3].reshape(-1, 3, 3); T.append(x.astype(np.float32)); W += [k.split("|")[1] + "|green"] * len(x)
    return small(np.concatenate(T)), np.concatenate(T), np.array(W)
def sees(S, l, q):   # can the lamp see each point?
    o = np.array([l[1], l[2] - .05, l[3]]); d = q - o; n = np.linalg.norm(d, axis=1); k = n <= I["far_m"]; v = np.zeros(len(q), bool)
    if k.any(): t = S.run(np.repeat(o[None].astype(np.float32), k.sum(), 0), (d[k] / n[k][:, None]).astype(np.float32), dists=(n[k] - .002).astype(np.float32), query="INTERSECT"); v[np.where(k)[0][t < 0]] = True
    return v, n
def rows(SF, l, q, base):   # lux of one lamp at every point: (places, points)
    v, n = sees(SF, l, q); h = l[2] - .05 - base; E = np.where(v, h * h / np.maximum(n, .1) ** 4, 0) * I["lamp_lm"] / np.pi; R = np.zeros((len(SC), len(q))); k = np.where(v)[0]
    for a, S in enumerate(SC.values()):
        w, _ = sees(S, l, q[k]); R[a, k] = np.where(w, E[k], 0)
    return R
def judge(A):   # A: (lamps, places, points)
    E = A.sum(0); D = (E[None] - A).min(0); return dict(average=E.mean(1).min(), least=E.min(1), dead=D.min(1), ratio=(E.max(1) / np.maximum(E.min(1), 1e-9)).max(), E=E, D=D)
