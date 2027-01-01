"""E-564: does the lowered clamp bar of E-562 (G2, G3) still touch its clamp and its beam, and nothing else? AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
src = open("/home/claude/e563w/judge563.py").read(); exec(src[src.index("def dist("):src.index("def near(")])
c, h = np.array([2.889, -.11975, 6.2848]), np.array([.010, .2144, .0085]); X = np.array([[-.9982, -.0606, 0], [0, 0, 1.]]); X = np.vstack([X, np.cross(X[0], X[1])]); u = [np.linspace(-1, 1, max(3, int(2 * s / .005))) for s in h]; G = np.stack(np.meshgrid(*u, indexing="ij"), -1).reshape(-1, 3); G = G[(abs(G) > .999).any(1)] * h @ X + c; R = {}
for g in ("G2", "G3"):
    J = json.load(open(f"/tmp/dl_564/{g}.json")); A = np.load(f"/tmp/dl_564/{g}.npy", mmap_mode="r"); i = 0; R[g] = {}
    for m in J["meshes"]:
        t = np.asarray(A[i:i + m["n"]], float); i += m["n"]; k = ((t.min(1) < G.max(0) + .02) & (t.max(1) > G.min(0) - .02)).all(1); t = t[k]
        if m["part"] == "CLP-Gn" and m["mat"] == "steel": t = t[~(np.abs(((t - c) @ X.T)) < h + 3e-4).all((1, 2))]
        if len(t): R[g][f"{m['part']}|{m['mat']}"] = round(float(dist(G, t).min()) * 1000, 1)
    print(g, R[g])
json.dump(R, open("bar_E564.json", "w"), indent=1)
