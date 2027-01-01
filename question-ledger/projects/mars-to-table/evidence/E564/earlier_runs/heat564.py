"""E-564 parts 1 and 2: how much lamp heat the plates take, and how the water gets there. python3 heat564.py INPUTS OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
sys.path.insert(0, "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485")
I = json.load(open(sys.argv[1])); V = lambda k: I[k]["v"]; G = ("G1", "G2", "G3", "G4"); out = {"_about": "E-564 parts 1 and 2. AI safety gate not yet passed; human review required (DR-25)."}
# ---- part 1: shares of the lamp power
def takes(way, wall, g, umol, conv, drv, t, c):
    A = V("area_m2")[g]; s = A["shelf1"] + A["shelf2"] + A["top"]; part = dict(H=.5, L=(A["shelf1"] + A["shelf2"]) / s, A=1.0)[way]
    return part * t * (1 - umol / conv - drv) + (c * drv if wall else 0)
W = {}
for wall in (0, 1):
    for way in "HLA":
        k = way + ("W" if wall else ""); q = {g: [takes(way, wall, g, V("umol_J"), c, d, t, e) for c in V("umol_per_J_light") for d in V("driver_loss") for t in V("plate_takes") for e in V("cabinet_takes")] for g in G}; W[k] = {g: [round(min(x), 3), round(max(x), 3)] for g, x in q.items()}; W[k]["pass"] = all(W[k][g][0] >= V("need") for g in G)
out["ways"] = W; out["chosen"] = next((k for k in ("H", "HW", "L", "LW", "A", "AW") if W[k]["pass"]), None)
out["control_greenhouse"] = round(V("plate_takes")[1] * (1 - 1.6 / 5.2 - .02), 3)   # must give 0.63
import rebuilt
E5 = json.load(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables/E188_in.json"))
def air(x, light=1.0):
    J = json.loads(json.dumps(E5)); J["capture_options"] = dict(A=x, B=x, C=x)
    for g in G: d = J["light_peak_kW"][g] * (1 - light); J["light_peak_kW"][g] -= d; J["heat_peak_kW"][g] -= d
    return {g: dict(v=round(r["v_canopy"], 2), duct=round(r["duct_share"], 3), fan=round(r["fan_kW_each"], 1)) for g, r in rebuilt.e188(J, floor=.2)["options"]["A"]["rooms"].items()}
out["air"] = {str(x): air(x) for x in (0, .1, .15, .2, .22, .24, .26, .28, .30)}
out["least_for_G4_ducts"] = next(x / 1000 for x in range(0, 400) if air(x / 1000)["G4"]["duct"] <= .25)
# ---- part 2: water
def fr(Re): return 64 / Re if Re < 2300 else max(64 / 2300, .3164 / Re ** .25) if Re < 4000 else (-1.8 * math.log10(6.9 / Re)) ** -2
def dp(m, od, wl, L): D = (od - 2 * wl) / 1000; v = m / V("rho") / (math.pi * D * D / 4); Re = V("rho") * v * D / V("mu"); return fr(Re) * L / D * V("rho") * v * v / 2 / 1000, v, Re, D
def jet(M, R, K): a = 2 * R + 2 * M * M * R * R / (1 - R) - R * R * (1 + M) ** 2 * (1 + K["throat"] + K["diffuser"]) - M * M * R * R * (1 + K["inlet"]) / (1 - R) ** 2; return a / (1 + K["nozzle"] - a)
def best(M, K): return max((jet(M, r / 1000, K), r / 1000) for r in range(20, 700, 2))
def momentum(M, R, K, V1=20.):   # control: the same jet from momentum and energy, step by step, areas in units of the throat
    rho = 1000.; An, As = R, 1 - R; W1 = rho * V1 * An; W2 = M * W1; Vs = W2 / rho / As; Vt = (W1 + W2) / rho; P2 = 0.; po = P2 - (1 + K["inlet"]) * rho * Vs ** 2 / 2; P1 = po + (1 + K["nozzle"]) * rho * V1 ** 2 / 2; pt = po + (W1 * V1 + W2 * Vs - (W1 + W2) * Vt) - K["throat"] * rho * Vt ** 2 / 2; PD = pt + rho * Vt ** 2 / 2 * (1 - K["diffuser"]); return (PD - P2) / (P1 - PD)
K = V("jet_K"); out["control_jet"] = [[round(jet(M, R, K), 4), round(momentum(M, R, K), 4)] for M, R in ((1, .2), (1, .35), (2, .15), (.5, .4))]
T = V("tube"); A = V("area_m2"); rooms = {}
for g in G:
    s = sum(A[g][k] for k in ("shelf1", "shelf2", "top")); P = V("lamp_kW")[g] * A[g]["largest"] / s; hi = 1 - V("umol_J") / V("umol_per_J_light")[1] - V("driver_loss")[0]; lo = 1 - V("umol_J") / V("umol_per_J_light")[0] - V("driver_loss")[1]
    Q = P * hi * V("plate_takes")[1]; m = Q / (V("cp") / 1000 * V("rise_K")); half = V("lamp_kW")[g] / 2 * hi * V("plate_takes")[1]; cab = V("cabinet_takes")[1] * (V("lamp_kW")[g] * V("driver_loss")[1] + 2 * V("converters_kW")[g]); mh = half / (V("cp") / 1000 * V("rise_K")) + cab / 2 / (V("cp") / 1000 * V("rise_K")); mr = m * 6   # a riser serves at most six lamps
    b = V("bends_extra"); leg = dict(lamp=dp(m, *T["lamp"], V("lamp_tube_m") * b), arms=dp(m, *T["arm"], .6 * b), riser=dp(mr, *T["riser"], 8.2 * b), main=dp(mh, *T["main"], 20 * b)); loss = sum(x[0] for x in leg.values()) + 2 * V("joint_kPa")
    M = (V("T_plate_min") - V("T_back")) / V("rise_K"); N, R = best(M, K); lift = N / (1 + N) * V("drive_kPa"); W1 = mh / (1 + M); v1 = math.sqrt(2 * (V("drive_kPa") * 1000) / V("rho") / (1 + K["nozzle"])); dn = math.sqrt(4 * W1 / V("rho") / v1 / math.pi) * 1000
    # part load: the valve before the jet closes until the water to the plates is warm enough; the loss follows the flow (laminar at the low end), so does the ratio
    part = {}
    for f in (1, .5, .2):
        for Tb in (14., 10.):
            def err(x):   # x = flow as share of the design flow
                L2 = sum((dp(q * x, *T[n], ln)[0] for q, n, ln in ((m, "lamp", V("lamp_tube_m") * b), (m, "arm", .6 * b), (mr, "riser", 8.2 * b), (mh, "main", 20 * b)))) + 2 * V("joint_kPa") * x * x
                lo_, hi_ = 0., 6.
                for _ in range(60):
                    M_ = (lo_ + hi_) / 2; n = jet(M_, R, K); w1 = x * mh / (1 + M_); pj = (w1 / W1) ** 2 * V("drive_kPa") * 1000 / (1 + 0); d = n / (1 + n) * pj / 1000 if n > 0 else -1
                    if d > L2: lo_ = M_
                    else: hi_ = M_
                return Tb + lo_ * (f * V("rise_K") / x), lo_
            a, c = .01, 1.6
            for _ in range(60):
                x = (a + c) / 2; t, M_ = err(x)
                if t > V("T_plate_min"): a = x
                else: c = x
            part[f"{int(f * 100)}% light, {Tb:.0f} degC back"] = dict(flow_share=round(x, 3), ratio=round(M_, 2), T_in=round(t, 1), T_out=round(t + f * V("rise_K") / x, 1))
    # own lamp: what gets lost to the air
    n3 = 3; Lp = 4.807; qs = P * 1000 * (hi - V("lens")) / n3 / Lp; D = leg["lamp"][3]; Re = leg["lamp"][2]; h = (3.66 if Re < 2300 else .023 * Re ** .8 * 6.8 ** .4) * .6 / D; film = P * 1000 * hi / (h * math.pi * D * V("lamp_tube_m")); fin = qs * V("tube_to_strip_m") / V("plate_k_t"); Tw = V("T_plate_min") + V("rise_K") / 2; Tp = Tw + film + fin / 2; Ts = Tw + film + fin + qs / .07 * V("contact_K_m2_W"); away = V("h_air") * (2 * A[g]["largest"] * (Tp - V("T_room")) + .07 * 3 * Lp * (Ts - V("T_room"))) + P * 1000 * V("lens"); own = 1 - away / (P * 1000 * hi)
    tb = [q / 1000 for q in T["lamp"]]; area = lambda n: math.pi * ((T[n][0] - 2 * T[n][1]) / 1000) ** 2 / 4 * 1000   # litres per metre
    water = dict(lamps=round(A[g]["lamps"] / 2 * V("lamp_tube_m") * area("lamp") * (s / (A[g]["largest"] * A[g]["lamps"])), 1), arms=round(A[g]["lamps"] / 2 * .6 * area("arm"), 1), risers=round((2 * 8.2 + 2 * 4.6) * area("riser"), 1), mains=round(20 * area("main"), 1))
    rooms[g] = dict(lamp_kW=round(P, 2), heat_lo_hi=[round(lo, 3), round(hi, 3)], lamp_heat_to_water_W=round(Q * 1000), kg_s_lamp=round(m, 4), kg_s_half=round(mh, 3), share_of_loop=round(mh / (1 + M) / V("loop_kg_s")[g], 3), cabinets_kW=round(cab, 2), speed={k: round(x[1], 2) for k, x in leg.items()}, Re={k: round(x[2]) for k, x in leg.items()}, loss_kPa={k: round(x[0], 2) for k, x in leg.items()} | {"all": round(loss, 2)}, jet=dict(ratio=M, N=round(N, 3), R=R, lift_kPa=round(lift, 1), nozzle_mm=round(dn, 2), throat_mm=round(dn / math.sqrt(R), 1), margin=round(lift / loss, 2)), part_load=part, strip_C=round(Ts, 1), plate_C=round(Tp, 1), own_lamp_takes=round(own, 3), water_L=water | {"all": round(sum(water.values()), 1)}, pump_extra_kW=round(mh / (1 + M) / V("rho") * (V("drive_kPa") + 47) / V("pump_eta"), 3))
out["rooms"] = rooms
# the two ways without a jet: a three-way valve alone. Its warm port is at the pump's inlet, the lowest pressure of the loop
out["valve_alone"] = dict(pressure_at_mixing_point_above_return_kPa=V("drive_kPa") - 1e-9, return_flow="none: it would have to run uphill", T_in=V("T_back"), dry=V("T_back") >= V("dew_day") + V("dew_margin"))
json.dump(out, open(sys.argv[2], "w"), indent=1)
if __name__ == "__main__": print(json.dumps({k: out[k] for k in ("ways", "chosen", "control_greenhouse", "control_jet", "least_for_G4_ducts", "air", "valve_alone")})[:3500]); print(json.dumps(rooms, indent=None)[:6000])
