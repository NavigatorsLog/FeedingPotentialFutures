"""E-561: lamps, condensate pump, third sensors and the harvest cell. python3 stage3.py OUT.json (after stage2.py)   AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np, sys, json, time
exec(open("stage2.py").read().split("E_ = [")[0].replace("'occ0.npy'", "'occ2.npy'")); out = json.load(open("ways2.json")); [out.pop(k) for k in ("condensate pump and UV", "third air sensors")]
def lay(name, w, r):
    w = np.array(w, float); q = box(w, 0); i = np.rint((q - LO) / C).astype(int); e = float(g.e[tuple(i.T)].min()) if g.e is not None else None; out[name] = {"ok": True, "why": "laid", "R": r, "way": w.round(3).tolist(), "m": round(float(np.abs(np.diff(w, axis=0)).sum()), 2), "nearest_grid_m": e}; print(name, "laid", out[name]["m"], "nearest", e); g.add(box(w, r))
from scipy.ndimage import distance_transform_edt as edt
g.e = edt(~g.occ) * C; keep = g.e
for s, t in ((1, "right"), (-1, "left")):
    for z, h in ((-6.27, "near"), (1.47, "far")):
        g.e = keep; lay(f"lamps {t} middle {h}", [(s * .82, 4.30, z), (s * 1.105, 4.30, z), (s * 1.105, 1.08, z)], .018)
        g.e = keep; lay(f"lamps {t} wall {h}", [(s * 3.44, 1.93, z), (s * 3.30, 1.93, z), (s * 3.30, 1.08, z)], .012); g.e = keep; lay(f"lamps {t} wall {h} top", [(s * 3.30, 1.93, z), (s * 3.30, 2.17, z)], .010)
    g.e = keep; lay(f"end lamps {t}, top", [(s * 2.60, 1.16, 7.0), (s * 2.60, 2.18, 7.0)], .010)
g.e = None
end("condensate pump and UV", "LU", 2.4, (-.65, -.60, 2.72), .012, .12)
end("third air sensors", "RW", -1.45, (3.40, 1.72, -1.45), .010, .10)
def line(k): w = np.array(out[k]["way"]); return [p for a, b in zip(w, w[1:]) for p in a + (b - a) * np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / .06)))[:, None]]
q, c = near("RU", -1.0, -.1); go("harvest panel to the right tray", [(3.53, 1.28, -.60), (3.53, 1.28, -.54)], q, .020, [((3.53, 1.28, -.57), .10), ((3.375, .0, -.57), .16)] + c)
go("harvest cables to the left tray", q, near("LU", -1.6, -.6)[0], .020, c + near("LU", -1.6, -.6)[1])
for s, t, T_ in ((1, "right", "RO"), (-1, "left", "LO")):
    for z, h in ((-1.31, "near"), (1.31, "far")): end(f"lifts {t} {h}", T_, z, (s * 1.105, 3.13, z), .010, .10)
end("robot, end of the right rail", "RW", -1.75, (3.34, 2.50, -1.70), .012, .14)
for n, t_, z, p in (("drum", "LU", -.3, (-1.45, -.10, -.31)), ("packing", "LU", .4, (-1.35, -.10, .41)), ("wash", "RU", -.36, (1.45, -.10, -.36)), ("residue", "RU", .3, (1.45, -.10, .36)), ("floor scanners", "RU", .4, (.30, -.10, 1.42))): end(n, t_, z, p, .010, .14)
go("stops right", [(3.53, 1.90, -.80)], [(3.62, 1.42, -1.20)], .006, [((3.53, 1.90, -.80), .06), ((3.62, 1.42, -1.20), .08)]); q, c = near("LW", -1.5, -.9); go("stops left", q, [(-3.62, 1.42, -1.20)], .006, c + [((-3.62, 1.42, -1.20), .08)])
json.dump(out, open("ways3_part.json", "w"), indent=1); np.save("occ3_part.npy", g.occ)
for z, h in ((-3.57, "near"), (3.57, "far")):
    end(f"curtain 2.61 {h}", "RW", z, (2.61, 2.17, z), .006, .08); end(f"curtain 0.40 {h}", "RO", z, (.40, 2.17, z), .006, .08); end(f"curtain -1.81 {h}", "LO", z, (-1.81, 2.17, z), .006, .08)
json.dump(out, open(sys.argv[1], "w"), indent=1); np.save("occ3.npy", g.occ); print("failed:", [k for k, v in out.items() if not v["ok"]], round(time.time() - t0))
