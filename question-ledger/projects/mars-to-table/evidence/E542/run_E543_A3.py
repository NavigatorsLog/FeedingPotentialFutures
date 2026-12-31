"""E-543: smoke valves: how fast, which make, how wired, what a false alarm does. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, itertools, math, sys
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + "/inputs_E543.json")); OUT = sys.argv[1] if len(sys.argv) > 1 else "results_E543_A3.json"
def v(*k):
    x = D
    for a in k: x = x[a]
    return x["v"]
O = {"experiment": "E-543"}; d = v("duct", "d_m"); A = math.pi * d * d / 4; P0 = 56500.0; T = 293.0; R = v("leak", "R"); g = 1.4
# ---------- part 1
td, tn = v("detect_s"), v("notice_s"); t_smoke = 2 * (0.1 * tn - td); O["need_smoke_s"] = t_smoke
def mdot(P1, P2, area, Cd):
    if P1 <= P2: return -mdot(P2, P1, area, Cd) if P2 > P1 else 0.0
    r = max(P2 / P1, 0.528); return Cd * area * P1 / math.sqrt(R * T) * math.sqrt(2 * g / (g - 1) * (r ** (2 / g) - r ** ((g + 1) / g)))
def leak(hole_mm, close_s, free, Cdh):
    Vp, Vr = v("leak", "piece_m3"), v("leak", "room_m3") * free; Pp = Pr = P0; dt = 0.01; t = 0.0; trip = None; vmax = 0.0; Ah = math.pi * (hole_mm / 1000) ** 2 / 4
    while t < 4000:
        if trip is None and P0 - Pp >= v("leak", "trip_kPa") * 1000: trip, Ptrip = t, Pr
        op = 1.0 if trip is None else max(0.0, 1 - (t - trip) / close_s)
        if op == 0: return (Ptrip - Pr) / 1000, vmax, trip
        m1 = mdot(Pr, Pp, 2 * A * op, 0.6); m2 = mdot(Pp, 0.0, Ah, Cdh); Pr -= m1 * R * T / Vr * dt; Pp += (m1 - m2) * R * T / Vp * dt; vmax = max(vmax, m1 / (2 * A * Pr / (R * T))); t += dt
    return 0.0, vmax, None
rows = []; cand = [0.5 * i for i in range(1, 61)]; worst = {}
for c in (1, 2, 3, 5, 6, 10, 15, 20, 30): 
    q = max(leak(h, c, f, k)[0] for h in v("leak", "hole_mm") for f in v("leak", "free") for k in v("leak", "Cd")); rows.append([c, round(q, 3)])
O["leak_loss_kPa_by_closing_s"] = rows; t_leak = max([c for c in cand if max(leak(100, c, f, k)[0] for f in v("leak", "free") for k in v("leak", "Cd")) <= v("leak", "loss_max_kPa")] or [0]); O["need_leak_s"] = t_leak; need = min(t_smoke, t_leak); O["need_s"] = need
O["duct_air_m_s"] = max(leak(100, need, f, k)[1] for f in v("leak", "free") for k in v("leak", "Cd")); O["smoke_m3"] = {k: {str(c): round(x / 3600 * (td + c / 2), 2) for c in (2, need, 15)} for k, x in v("duct", "flow_m3_h").items()}
def floor_min(free, Cdh, adia):
    V_, P, t = v("leak", "room_m3") * free, P0, 0.0; Pf = (100 / 0.34 + 47) * 133.322
    while P > Pf: P -= mdot(P, 0.0, math.pi * 0.1 ** 2 / 4, Cdh) * R * T / V_ * 0.01 * (g if adia else 1); t += 0.01
    return t / 60
c_ = [floor_min(f, k, a) for f in v("leak", "free") for k in v("leak", "Cd") for a in (0, 1)]; O["control_floor_min"] = [min(c_), max(c_)]; O["control_ok"] = 0.85 <= min(c_) and max(c_) <= 2.95; print("control", O["control_floor_min"], O["control_ok"])
# ---------- part 2
rho = P0 / (R * T); I = v("v4", "disc_kg") * d * d / 16 * 2; Tair = v("v4", "air_Ct") * 0.5 * rho * O["duct_air_m_s"] ** 2 * d ** 3; O["air_torque_Nm"] = Tair
def shut(Ts, cd, worst_):
    w = v("v4", "weak") if worst_ else 1.0; lip = v("v4", "lip_N_m")[1 if worst_ else 0] * v("v4", "mu")[1 if worst_ else 0] * math.pi * d * d / 2; br = v("v4", "bearing_Nm")[1 if worst_ else 0]; c = cd * (v("v4", "damper_cold") if worst_ else 1.0)
    th, om, t, dt = math.pi / 2, 0.0, 0.0, 2e-4
    while th > 0 and t < 30:
        drive = w * Ts * (1 + 0.3 * th / (math.pi / 2)) - br - (Tair if worst_ else 0) - (lip if th < math.radians(10) else 0) - c * om
        om = max(0.0, om + drive / I * dt); th -= om * dt; t += dt
        if om == 0 and t > 1: return None, None, w * Ts / (lip + br + (Tair if worst_ else 0))
    return t, om * d / 2, w * Ts / (lip + br + (Tair if worst_ else 0))
best = None; scan = []
for Ts in v("v4", "springs_Nm"):
    for cd in v("v4", "damper_scan"):
        a, b = shut(Ts, cd, False), shut(Ts, cd, True); ok = b[0] is not None and b[0] <= need and b[2] >= v("v4", "margin") and a[0] is not None and a[1] <= v("v4", "edge_m_s"); scan.append([Ts, cd, a, b, ok])
        if ok and best is None: best = {"spring_Nm": Ts, "damper": cd, "new_s": a[0], "new_edge_m_s": a[1], "worst_s": b[0], "worst_margin": b[2], "magnet_N": 1.3 * Ts / v("v4", "arm_m")}
O["v4"] = best; O["v4_scan"] = scan
lipw = v("v4", "lip_N_m")[1] * v("v4", "mu")[1] * math.pi * d * d / 2; ask = lipw + v("v4", "bearing_Nm")[1] + Tair; O["seat_asks_Nm"] = ask; O["makes"] = {}
for n, m in D["makes"].items():
    if m.get("custom"): t, tq, kg = (best["worst_s"], best["spring_Nm"] * v("v4", "weak"), v("makes", n, "kg")) if best else (99, 0, v("makes", n, "kg"))
    else: t, tq, kg = max(v("makes", n, "close_s")), v("makes", n, "torque_Nm"), v("makes", n, "kg")
    x = {"close_s": t, "M1": t <= need, "M2": m["by"] == "spring" and "needs" not in m, "margin": tq / ask, "M3": tq / ask >= v("v4", "margin"), "M4": "panel" in m["reopen"] and "hand" in m["reopen"], "kg": kg}; x["valve_ok"] = all(x[k] for k in ("M1", "M2", "M3", "M4")); x["damper_ok"] = x["M1"] and x["M4"]; O["makes"][n] = x
ok = [n for n in O["makes"] if O["makes"][n]["valve_ok"]]; O["valve_pick"] = min(ok, key=lambda n: O["makes"][n]["kg"]) if ok else None
ok = [n for n in O["makes"] if O["makes"][n]["damper_ok"] and n != O["valve_pick"]]; O["damper_pick"] = min(ok, key=lambda n: O["makes"][n]["kg"]) if ok else None
# ---------- part 3
WIR = {"W0 SIS-01 alone": dict(direct=False, room_direct=False, one=False, past=False, added=0), "W0n SIS-01 and one relay past it (D-600, note 1)": dict(direct=False, room_direct=False, one=False, past=True, added=1), "W1 SIS-01 and the detector's own contact at the magnet": dict(direct=True, room_direct=False, one=False, past=False, added=0), "W2 W1 and two room detectors": dict(direct=True, room_direct=True, one=False, past=False, added=2), "W9 decoy: one contact for both": dict(direct=False, room_direct=False, one=True, past=False, added=0)}
PARTS = ["duct detector", "room detector 1", "room detector 2", "room detector 3", "SIS channel", "damper relay", "valve relay", "relay past SIS-01", "damper", "valve"]
def shuts(w, br):
    ok = lambda a: a not in br; D1 = ok("duct detector"); R2 = sum(ok(f"room detector {i}") for i in (1, 2, 3)) >= 2; sis = ok("SIS channel") and (D1 or R2)
    dr = sis and ok("damper relay"); vr = sis and ok("valve relay") if not w["one"] else dr
    if w["past"] and D1 and ok("relay past SIS-01"): dr = vr = True
    if w["direct"] and D1: vr = True
    if w["room_direct"] and R2: vr = True
    return int(dr and ok("damper")) + int(vr and ok("valve"))
q = v("fail", "per_demand"); pw = {"duct detector": q["detector"][1], "SIS channel": q["SIS channel"][1], "damper relay": q["relay"][1], "valve relay": q["relay"][1], "relay past SIS-01": q["relay"][1], "damper": q["damper"][1], "valve": q["valve"][1]}; pw.update({f"room detector {i}": q["detector"][1] for i in (1, 2, 3)}); beta = v("fail", "common_cause")[1]
O["wiring"] = {}
for n, w in WIR.items():
    bad = [p for p in PARTS if shuts(w, {p}) == 0]; prob = 0.0
    for combo in itertools.product([0, 1], repeat=len(PARTS)):
        br = {p for p, b in zip(PARTS, combo) if b}
        if shuts(w, br) == 0: prob += math.prod(pw[p] if p in br else 1 - pw[p] for p in PARTS)
    ccf = beta * q["detector"][1] + beta * min(pw["damper"], pw["valve"]) + beta * q["relay"][1] * (0 if w["direct"] else 1)
    O["wiring"][n] = {"N1_bad": bad, "N1": not bad, "independent": prob, "common": ccf, "none_shuts": prob + ccf, "N2": prob + ccf <= v("fail", "target"), "added": w["added"]}
SIG = {"S1 one detector in the shared return": {"AT-Gn-109": ["one room"], "AT-C1-407": ["commons"], "AT-SP-102 to 104": ["one corridor piece"], "AT-SP-105": ["room 1", "room 2", "room 3", "room 4", "way to the habitat"]}, "S2 two detectors in the shared return": {"AT-Gn-109": ["one room"], "AT-C1-407": ["commons"], "AT-SP-102 to 104": ["one corridor piece"], "AT-SP-105": ["way to the habitat"], "AT-SP-105B": ["way to the habitat"]}}
O["single_signals"] = {n: {"N3": all(len([x for x in y if x != "way to the habitat"]) <= 1 for y in s.values()), "worst": max(s.items(), key=lambda z: len(z[1]))} for n, s in SIG.items()}
ok = [n for n in O["wiring"] if O["wiring"][n]["N1"] and O["wiring"][n]["N2"]]; O["wiring_pick"] = min(ok, key=lambda n: O["wiring"][n]["added"]) if ok else None
# ---------- part 4
n1 = {f: P0 * f / (8.314 * T) for f in v("shut_room", "free_m3")}; hrs = {}
for lab, top in (("trip", v("shut_room", "o2_trip")), ("limit", v("shut_room", "o2_limit"))):
    hrs[lab] = [min(n * (top - v("shut_room", "o2_from")) / 100 * 0.032 / (k / h) for n in n1.values() for k in v("shut_room", "o2_kg_d") for h in v("shut_room", "light_h")), max(n * (top - v("shut_room", "o2_from")) / 100 * 0.032 / (k / h) for n in n1.values() for k in v("shut_room", "o2_kg_d") for h in v("shut_room", "light_h"))]
O["hours_shut_with_light"] = hrs; tau = v("false_alarm", "coincide_min") / 60 / 8760; LOG = {"F0 one detector: all off": dict(shut=1, off=1), "F1 one shuts, two turn off": dict(shut=1, off=2), "F2 two for anything": dict(shut=2, off=2)}; RES = {"H at the hatch": dict(by="hatch", person=True, steps=True), "P at the panel, in steps": dict(by="panel", person=True, steps=True), "A by itself after 30 min": dict(by="none", person=False, steps=False)}
O["false"] = {}
for ln, l in LOG.items():
    for rn, r in RES.items():
        t_first = td if l["shut"] == 1 else td + v("second_detector_s"); g1 = t_first + need / 2 <= 0.1 * tn
        back = {"with crew": v("false_alarm", "walk_min") / 60 if r["by"] == "hatch" else v("false_alarm", "check_min") / 60 if r["by"] == "panel" else 0.5, "no entry for 14 days": 24 * v("false_alarm", "no_entry_d") if r["by"] == "hatch" else v("false_alarm", "check_min") / 60 if r["by"] == "panel" else 0.5, "no crew": 24 * v("false_alarm", "uncrewed_d") if r["by"] == "hatch" else v("false_alarm", "check_min") / 60 if r["by"] == "panel" else 0.5}
        dark = {k: (b if l["off"] == 1 else max(0.0, b - hrs["trip"][0])) for k, b in back.items()}; lam = v("false_alarm", "per_detector_y"); nd = 1 if l["shut"] == 1 and l["off"] == 1 else v("false_alarm", "detectors_room")
        trips = [v("false_alarm", "rooms") * v("false_alarm", "stay_y") * (nd * x if l["shut"] == 1 else 6 * 2 * x * x * tau) for x in lam]
        x = {"G1": g1, "dark_h_each": dark, "G2": max(dark.values()) <= v("false_alarm", "dark_ok_h"), "G3": r["person"], "G4": hrs["limit"][0] >= 2, "G5": r["steps"], "false_shuts_a_stay": trips, "expected_dark_h_a_stay_crew": [t * dark["with crew"] for t in trips]}; x["G6"] = l["off"] == 1; x["passes"] = all(x[k] for k in ("G1", "G2", "G3", "G4", "G5", "G6")); O["false"][ln + " | " + rn] = x
ok = [n for n in O["false"] if O["false"][n]["passes"]]; O["false_pick"] = min(ok, key=lambda n: (O["false"][n]["expected_dark_h_a_stay_crew"][1], O["false"][n]["false_shuts_a_stay"][1])) if ok else None
O["hold_W"] = v("duct", "valves") * v("makes", "V4 spring valve held open by a magnet, wound up by a small motor", "W") + v("duct", "dampers") * v("makes", "V2 fast electronic motor", "W")
json.dump(O, open(H + "/" + OUT, "w"), indent=1)
for k in ("need_smoke_s", "leak_loss_kPa_by_closing_s", "need_leak_s", "need_s", "duct_air_m_s", "smoke_m3", "air_torque_Nm", "seat_asks_Nm", "v4", "valve_pick", "damper_pick", "wiring_pick", "single_signals", "hours_shut_with_light", "false_pick", "hold_W"): print(k, O[k])
for k in ("makes", "wiring"):
    for n, x in O[k].items(): print(n, {a: (round(b, 5) if isinstance(b, float) else b) for a, b in x.items()})
for n, x in O["false"].items(): print(n, x["passes"], {k: x[k] for k in ("G1", "G2", "G3", "G4", "G5", "G6")}, [round(t, 2) for t in x["false_shuts_a_stay"]], {k: round(b, 1) for k, b in x["dark_h_each"].items()})
