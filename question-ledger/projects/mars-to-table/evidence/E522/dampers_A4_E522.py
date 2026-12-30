"""E-522 A4: dampers that follow the oxygen reading and share a cap. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import room_o2_E522 as R
G = R.G; V, C = R.V, R.C
def go(Qm, wheat, dark, disp, dt=.02, days=5, cap=494.):
    n = V * C; x = {g: 0. for g in G}; hi = {g: 0. for g in G}; lo = {g: 9. for g in G}; S = 0.; mean = 0.; N = int(days * 24 / dt); k0 = int((days - 1) * 24 / dt)
    for k in range(N):
        h = int(k * dt % 24); q = {}
        for g in G:
            f = min(1., max(.2, .2 + .8 * (100 * x[g] - .30) / .15)); f = min(1 / 3, max(.2, -100 * x[g] / .3)) if x[g] < 0 else f; q[g] = Qm[g] * f
        c = min(1., cap / sum(q.values())); q = {g: v * c for g, v in q.items()}
        for g in G:
            x[g] += (R.rate(g, h, wheat, dark) * ((1 - .342) if disp else 1) / n - q[g] / V * x[g]) * dt
        if k >= k0:
            S = max(S, sum(q.values())); mean += sum(q.values()) / (N - k0)
            for g in G: hi[g], lo[g] = max(hi[g], x[g]), min(lo[g], x[g])
    return dict(max_rise={g: round(100 * hi[g], 3) for g in G}, max_fall={g: round(100 * lo[g], 3) for g in G}, sum_max=round(S), mean=round(mean))
big = {g: 180. for g in G}; out = {}; ok = True; dec = True
for nm, Qm in (("option", big), ("decoy, today's flows", R.NOW)):
    for b, d in (("simple", False), ("full", True)):
        for w in (56., 78., 96., 129.):
            for k in (.1, .3, .5):
                r = go(Qm, w, k, d); p = max(r["max_rise"].values()) <= .5 and r["sum_max"] <= 494; r["pass_"] = p; out[f"{nm} | {b} | wheat {w:.0f} | dark {k}"] = r
                if nm == "option": ok &= p
                else: dec &= p
today = {f"{b} dark {k}": {g: round(R.run(g, R.NOW[g], 56., k, disp=d)[1], 3) for g in G} for b, d in (("simple", False), ("full", True)) for k in (.1, .3, .5)}
out["option passes all"] = ok; out["decoy fails"] = not dec; out["today, lowest rise"] = today
json.dump(out, open("results_dampers_A4_E522.json", "w"), indent=1)
for k, v in out.items(): print(k, json.dumps(v)[:330])
