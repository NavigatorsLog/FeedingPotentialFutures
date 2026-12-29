"""E-506: does the heat in the water under the floor reach the plants with no power? Usage: python3 run_E506.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, time
from model_E506 import *
ROOMS = ("G1", "G2", "G3", "G4"); BARE, PAINT = (.10, .10, .20), (.85, .85, .85); out = dict(below_floor_share=round(BELOW, 3), panel_faces_m2=round(2 * AP + PE, 1), floor_m2=round(AF, 1))
E1 = json.load(open(EV + "/E501/results_E501.json"))["ways"]["P-P 5 MPa 0.15 m"]["rooms"]; E6 = json.load(open(EV + "/E496/results_E496.json"))["mars"]["50 in, 0 out"]
c1 = {r: hold("moon", *split("moon", room=r), r, PAINT, strong=1000., metal=False)["h5"] for r in ROOMS}; cm = hold("mars", *split("mars"), "G1", PAINT, strong=1000., metal=False)["h5"]
C = dict(C1_moon={r: [c1[r], E1[r]["settled_h"]] for r in ROOMS}, C1_mars=[cm, E6["settled_h"]]); C["C1"] = all(abs(a / b_ - 1) <= .01 for a, b_ in list(C["C1_moon"].values()) + [C["C1_mars"]]); print(C)
RULE = {"R1 moon with soil": ("moon", True, 100.), "R2 mars with soil": ("mars", True, 11.51), "R3 mars before soil": ("mars", False, 6.12), "R4 moon before soil": ("moon", False, 6.12)}
def table(eps, corner, **kw):
    R = {}
    for n, (w, soil, need) in RULE.items():
        a = kw.get("aero", 50); q = {r: hold(w, *split(w, soil, corner, r, a), r, eps, **{k_: v for k_, v in kw.items() if k_ != "aero"}) for r in ROOMS}; lo = min(q, key=lambda r: q[r]["h5"])
        R[n] = dict(coldest=lo, h5=q[lo]["h5"], h0=q[lo]["h0"], need=need, PASS=q[lo]["h5"] >= need, rooms={r: [q[r]["h5"], q[r]["h0"]] for r in ROOMS}, T_at_5=q[lo]["T_at_5"], balance=max(abs(q[r]["balance"]) for r in ROOMS))
    R["ALL"] = all(R[n]["PASS"] for n in RULE); return R
def say(n, R): print(n, R["ALL"], {k_[:2]: (R[k_]["coldest"], R[k_]["h5"], R[k_]["h0"]) for k_ in RULE}, flush=True)
W4 = {"as drawn, hard corner": dict(eps=BARE, corner="pess"), "as drawn, middle": dict(eps=PAINT, corner="mid"), "F1 dull finish": dict(eps=PAINT, corner="pess")}
for a in (.5, 1., 2.): W4[f"F2 finish and openings {a} m2"] = dict(eps=PAINT, corner="pess", loop=a)
for m in (.5, 1.): W4[f"F3 finish, openings 2 m2 and a fan {m} m3/s"] = dict(eps=PAINT, corner="pess", loop=2., fan=m)
W4["F4 as F3 with 1 m3/s, 75 mm aerogel on Mars"] = dict(eps=PAINT, corner="pess", loop=2., fan=1., aero=75)
out["ways"] = {}
for n, kw in W4.items(): out["ways"][n] = table(**kw); say(n, out["ways"][n])
out["pick"] = next((n for n in W4 if n[0] == "F" and out["ways"][n]["ALL"]), None)
d = hold("moon", *split("moon"), "G1", BARE, water=0.); h1, h2 = (hold("mars", *split("mars"), "G2", BARE, dt=x)["h5"] for x in (60., 30.)); C.update(C2=max(R_[n]["balance"] for R_ in out["ways"].values() for n in RULE), C3=[h1, h2], decoy_drained_h=d["h5"])
C["C2_ok"], C["C3_ok"], C["decoy_ok"] = C["C2"] <= .005, abs(h2 / h1 - 1) < .01, d["h5"] < 100; C["all_pass"] = C["C1"] and C["C2_ok"] and C["C3_ok"] and C["decoy_ok"]; out["controls"] = C; print(C, out["pick"])
# added after the first run (amendment A1): what the answer leans on
Sx = {}
for n, w, soil, kw in (("Moon as drawn, no metal counted", "moon", True, dict(metal=False)), ("Mars as drawn, no metal counted", "mars", True, dict(metal=False)), ("Mars before soil, no metal counted", "mars", False, dict(metal=False)), ("Mars as drawn, half the water", "mars", True, dict(water=1900.)), ("Mars as drawn, panels empty", "mars", True, dict(water=0.)), ("Moon as drawn, half the water", "moon", True, dict(water=1900.))):
    q = hold(w, *split(w, soil), "G2", BARE, **kw); Sx[n] = [float(q["h5"]), float(q["h0"])]; print(n, Sx[n])
q = hold("mars", *split("mars", False), "G2", PAINT, loop=2., metal=False); Sx["Mars before soil with the fix, no metal counted"] = [float(q["h5"]), float(q["h0"])]; print(Sx["Mars before soil with the fix, no metal counted"])
out["leans_on"] = Sx
json.dump(out, open(sys.argv[1], "w"), indent=1, default=lambda o: o.item())
