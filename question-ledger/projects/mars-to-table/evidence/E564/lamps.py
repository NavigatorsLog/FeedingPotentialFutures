"""E-564: the lamps of each room in the 3D model. python3 lamps.py DUMP OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, numpy as np
D, O = sys.argv[1:3]; out = {}
for g in ("G1", "G2", "G3", "G4"):
    L = json.load(open(f"{D}/{g}.json")); T = np.load(f"{D}/{g}.npy", mmap_mode="r"); i = 0; F = []
    for m in L["meshes"]:
        t = np.asarray(T[i:i + m["n"]], float); i += m["n"]
        if m["part"] == "LED-Gn" and m["mat"] == "white":
            k = m["n"] // m["inst"]
            for j in range(m["inst"]): q = t[j * k:(j + 1) * k].reshape(-1, 3); F.append([q.min(0).round(3).tolist(), q.max(0).round(3).tolist()])
    F.sort(key=lambda f: (round(f[0][1], 1), f[0][2], f[0][0])); out[g] = F
json.dump(out, open(O, "w"), indent=0)
for g, F in out.items():
    A = [(f[1][0] - f[0][0]) * (f[1][2] - f[0][2]) for f in F]; S = {1: 0, 2: 0, 3: 0}
    for f, a in zip(F, A): S[1 if f[0][1] < 1.5 else 2 if f[0][1] < 3 else 3] += a
    print(g, len(F), round(sum(A), 1), {k: (round(v, 1), round(v / sum(A), 3)) for k, v in S.items()})
