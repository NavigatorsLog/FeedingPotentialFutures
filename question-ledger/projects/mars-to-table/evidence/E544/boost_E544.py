"""E-544 A2: the other three rooms while one has its night boost. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else "/home/claude/e522w"); import os; here = os.getcwd()
import room_o2_E522 as R
G, V, C = R.G, R.V, R.C; Q = 180.
def go(wheat, dark, disp, boost=None, cap3=414., dim=False, dt=.02, days=5, cap=494.):
    n = V * C; x = {g: 0. for g in G}; hi = {g: 0. for g in G}; hours = 0; k0 = int((days - 1) * 24 / dt); most = 0.
    rt = {(g, h): R.rate(g, h, wheat, dark) for g in G for h in range(24)}
    for k in range(int(days * 24 / dt)):
        h = int(k * dt % 24); q = {}; on = boost is not None and rt[(boost, h)] <= 0
        for g in G:
            f = min(1., max(.2, .2 + .8 * (100 * x[g] - .30) / .15)); f = min(1 / 3, max(.2, -100 * x[g] / .3)) if x[g] < 0 else f; q[g] = Q * f
        if on: q[boost] = 0.
        c = min(1., (cap3 if on else cap) / sum(q.values())); q = {g: v * c for g, v in q.items()}
        if on: q[boost] = 450.
        for g in G: x[g] += (rt[(g, h)] * (max(.5, 1 - 5 * (100 * x[g] - .40)) if dim and rt[(g, h)] > 0 and 100 * x[g] > .40 else 1.) * ((1 - .342) if disp else 1) / n - q[g] / V * x[g]) * dt
        if k >= k0:
            for g in G: hi[g] = max(hi[g], x[g])
            if on: hours += dt; most = max(most, sum(q.values()) - 450.)
    return {g: round(100 * v, 3) for g, v in hi.items()}, round(hours, 1), round(most)
old = json.load(open((sys.argv[1] if len(sys.argv) > 1 else "/home/claude/e522w") + "/results_dampers_A4_E522.json")); o = {"cases": {}, "control_exact": True}; bad = []; was = []; dec = 0; diff = 0.
for b, d in (("simple", False), ("full", True)):
    for w in (56., 78., 96., 129.):
        for k in (.1, .3, .5):
            nm = f"{b} | wheat {w:.0f} | dark {k}"; r0, _, _ = go(w, k, d); e = old["option | " + nm]["max_rise"]; o["control_exact"] &= r0 == e
            for z in G:
                r, hrs, most = go(w, k, d, z); oth = {g: r[g] for g in G if g != z}; m = max(oth.values()); before = max(e[g] for g in oth); o["cases"][f"{nm} | boost {z}"] = dict(rise=r, hours=hrs, most_for_three=most, worst=m, before=before); diff = max(diff, m - before)
                if m > .5: (was if before > .5 else bad).append((nm, z, m, before))
            r, _, _ = go(w, k, d, "G4", 150.); dec += max(v for g, v in r.items() if g != "G4") > .5
dm = {"worst": 0., "fails": 0}
for b, d in (("simple", False), ("full", True)):
    for w in (56., 78., 96., 129.):
        for k in (.1, .3, .5):
            for z in (None,) + tuple(G):
                r, _, _ = go(w, k, d, z, dim=True); m = max(v for g, v in r.items() if g != z); dm["worst"] = max(dm["worst"], m); dm["fails"] += m > .5
o["with_lamps_dimming_from_0.4"] = dm
o.update(fails_because_of_the_boost=bad, failed_already_without=was, decoy_fails_in=f"{dec} of 24", worst=max(c["worst"] for c in o["cases"].values()), most_added=round(diff, 3), passes=not bad)
json.dump(o, open(here + "/boost_E544.json", "w"), indent=1); print({k: v for k, v in o.items() if k != "cases"}); print(list(o["cases"].items())[-4:])
