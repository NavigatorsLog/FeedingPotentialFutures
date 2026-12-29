"""E-507: least openings, water and insulation for an unpowered room. Usage: python3 run_E507.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
from model_E507 import *
ROOMS = ("G1", "G2", "G3", "G4"); BARE, PAINT, WORN = (.10, .10, .20), (.85, .85, .85), (.60, .60, .60); out = {}
NEED = {"moon soil": ("moon", True, 100.), "mars soil": ("mars", True, 11.51), "mars bare": ("mars", False, 6.12), "moon bare": ("moon", False, 6.12)}
def h(n, r, eps=PAINT, aero=50, **kw): w, soil, _ = NEED[n]; return float(hold(w, *split(w, soil, "pess", r, aero), r, eps, **kw)["h5"])
def worst(n, **kw): return min(h(n, r, **kw) for r in ROOMS)
def tab(**kw): q = {n: worst(n, **kw) for n in NEED}; q["PASS"] = all(q[n] >= NEED[n][2] for n in NEED); return q
out["check_E506"] = [h("mars soil", "G2", loop=2.), h("mars bare", "G2", loop=2.)]; print(out["check_E506"])
P1 = {a: dict(whole=tab(loop=float(a)), half_blocked=tab(loop=a / 2)) for a in (2, 3, 4, 5, 6)}; [print(a, v) for a, v in P1.items()]; pick = next((a for a in P1 if P1[a]["half_blocked"]["PASS"]), None); out["openings_m2_each_way"], out["pick_m2"] = P1, pick; print("pick", pick)
B = (pick or 6) / 2
out["at_the_pick"] = {n: tab(**kw) for n, kw in {"skirt 1.0 m, half blocked": dict(loop=B, H=1.), "skirt 2.0 m, half blocked": dict(loop=B, H=2.), "finish worn to 0.6, half blocked": dict(loop=B, eps=WORN), "insulating liner, half blocked": dict(loop=B, Rl=.5), "insulating liner, closed floor, bare metal": dict(eps=BARE, Rl=.5), "closed floor, bare metal": dict(eps=BARE)}.items()}; [print(n, v) for n, v in out["at_the_pick"].items()]
def least(r, tests):
    for w in range(0, 4100, 100):
        if all(h(n, r, loop=B, water=float(w)) >= t for n, t in tests): return w
    return None
today = {r: R6[r]["added_L"] for r in ROOMS}; mo = {r: least(r, [("moon soil", 110.), ("moon bare", 6.12)]) for r in ROOMS}; ma = {r: least(r, [("mars soil", 11.51), ("mars bare", 6.12)]) for r in ROOMS}
out["water"] = dict(today_L=today, moon_least_L=mo, mars_least_L=ma, moon_reserve_t=round(sum(today[r] - mo[r] for r in ROOMS) / 1000, 2) if None not in mo.values() else None, mars_reserve_t=round(sum(today[r] - ma[r] for r in ROOMS) / 1000, 2) if None not in ma.values() else None); print(out["water"])
ins = {}; tot = sum(today.values()) / 1000
for mm in (50, 60, 75, 100):
    for nm, k_ in (("today's water", 1.), ("half", .5), ("none", 0.)):
        for fl, kw in (("closed, bare", dict(eps=BARE)), ("openings half blocked", dict(loop=B))):
            q = {n: min(h(n, r, aero=mm, water=today[r] * k_, **kw) for r in ROOMS) for n in ("mars soil", "mars bare")}; dW = -(1 - k_) * tot
            ins[f"{mm} mm, {nm}, {fl}"] = dict(**q, PASS=q["mars soil"] >= 11.51 and q["mars bare"] >= 6.12, mass_t=[round(dW * 1.21 + 4.61 * (mm - 50) / 25, 1), round(dW * 1.04 + 4.97 * (mm - 50) / 25, 1)]); print(f"{mm} mm, {nm}, {fl}", ins[f"{mm} mm, {nm}, {fl}"])
out["mars_insulation"] = ins
s0 = tab(loop=6., H=1e-6); c0 = tab(); a, b_ = out["at_the_pick"]["insulating liner, half blocked"], P1[pick or 6]["half_blocked"]; a2, b2 = out["at_the_pick"]["insulating liner, closed floor, bare metal"], out["at_the_pick"]["closed floor, bare metal"]
out["controls"] = dict(E506=abs(out["check_E506"][0] - 12.9) <= .1 and abs(out["check_E506"][1] - 6.2) <= .1, liner_no_shorter=all(a[n] >= b_[n] - .1 for n in NEED) and all(a2[n] >= b2[n] - .1 for n in NEED), decoy=all(s0[n] <= c0[n] + .1 for n in NEED)); out["controls"]["all_pass"] = all(out["controls"].values()); print(out["controls"])
json.dump(out, open(sys.argv[1], "w"), indent=1)
