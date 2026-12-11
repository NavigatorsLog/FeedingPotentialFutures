"""E-185: condensate routing options (A local loop, B as drawn, C local loop plus export) and water-side sizing.
Frozen instrument: see E185_preregistration.md. Reads inputs_frozen.json; writes results_E185.json."""
import json, math, sys

I = json.load(open("inputs_frozen.json"))
rho, mu = I["rho"], I["mu"]
G = ["G1", "G2", "G3", "G4"]
gs = I["g"]
OUT = {"experiment": "E-185", "date": "2026-11-28"}


def tube_id(sz):
    od, w = I["tubes_mm"][sz]
    return (od - 2 * w) / 1000.0


SIZES = list(I["tubes_mm"].keys())


def f_sj(Re, D):
    if Re < 2300:
        return 64.0 / max(Re, 1e-9)
    e = I["roughness_m"]
    return 0.25 / (math.log10(e / (3.7 * D) + 5.74 / Re ** 0.9)) ** 2


def f_colebrook(Re, D):
    e = I["roughness_m"]; f = 0.02
    for _ in range(200):
        f = (-2 * math.log10(e / (3.7 * D) + 2.51 / (Re * math.sqrt(f)))) ** -2
    return f


def dp_pipe(Q, D, L, K=0.0):
    """Pa for flow Q (m3/s) in tube ID D over L m with minor loss K."""
    if Q <= 0:
        return 0.0
    A = math.pi * D * D / 4; v = Q / A; Re = rho * v * D / mu
    return (f_sj(Re, D) * L / D + K) * rho * v * v / 2


def vel(Q, D):
    return Q / (math.pi * D * D / 4)


def pick(Q, minsz):
    for s in SIZES[SIZES.index(minsz):]:
        if vel(Q, tube_id(s)) <= I["v_max"]:
            return s
    return None


def ro_Q(dp_Pa, d_mm):
    A = math.pi * (d_mm / 1000) ** 2 / 4
    return I["ro_cd"] * A * math.sqrt(2 * max(dp_Pa, 0) / rho)


def ro_dp(Q, d_mm):
    A = math.pi * (d_mm / 1000) ** 2 / 4
    return rho / 2 * (Q / (I["ro_cd"] * A)) ** 2


# ---------- water balance ----------
T = I["transp_kg_d"]; Ttot = sum(T.values())
fw_w = {}
for g in G:
    fw_w[g] = sum(kg / d * I["moisture"][c] for c, (kg, d) in I["room_output_kg_d"][g].items())
sw = sum(fw_w.values())
food = {g: I["food_water_total_kg_d"] * fw_w[g] / sw for g in G}


def balance(rec):
    loss = {g: T[g] * (1 - rec) for g in G}
    mk = {g: loss[g] + food[g] for g in G}
    return {"loss": loss, "makeup": mk, "cond": {g: T[g] * rec for g in G}}


BP = balance(I["recovery_plan"]); BB = balance(I["recovery_bound"])
OUT["C1"] = {"transp": Ttot, "cond": sum(BP["cond"].values()), "makeup": sum(BP["makeup"].values()),
             "pass": abs(Ttot - 2337) / 2337 < 0.01 and abs(sum(BP["cond"].values()) - 2290) / 2290 < 0.01 and abs(sum(BP["makeup"].values()) - 60) / 60 < 0.01}
OUT["split"] = {"food_kg_d": food, "plan": {k: v for k, v in BP.items()}, "bound": {k: v for k, v in BB.items()}}

# ---------- C2, C3 ----------
c2 = []
for Re in (1e4, 1e5):
    D = tube_id("3/4"); a, b = f_sj(Re, D), f_colebrook(Re, D); c2.append(abs(a - b) / b)
OUT["C2"] = {"err": c2, "pass": max(c2) < 0.02}


def gravity_Q(D, S, g, fill=0.5):
    # half-full circular: area pi D^2/8, hydraulic radius D/4
    A = math.pi * D * D / 8; R = D / 4; f = 0.02
    for _ in range(100):
        V = math.sqrt(8 * g * R * S / f); Re = rho * V * 4 * R / mu; f = f_sj(Re, 4 * R)
    return V * A


qm = gravity_Q(tube_id("1"), 0.01, gs["Moon"]); qe = gravity_Q(tube_id("1"), 0.01, gs["Earth"])
ratio_th = math.sqrt(gs["Moon"] / gs["Earth"])
OUT["C3"] = {"ratio": qm / qe, "theory": ratio_th, "pass": abs(qm / qe - ratio_th) / ratio_th < 0.01}
# note: friction factor depends weakly on Re, so the ratio is close to but not exactly sqrt(g)


def overflow_Q(D, h, g):
    weir = I["weir_cd"] * (2 / 3) * math.pi * D * math.sqrt(2 * g) * h ** 1.5
    orif = I["orifice_cd"] * math.pi * D * D / 4 * math.sqrt(2 * g * h)
    return min(weir, orif)


def overflow_size(Q, g, h=None):
    h = h if h is not None else I["overflow_head_max_mm"] / 1000
    for s in SIZES[SIZES.index(I["min_gravity_tube"]):]:
        if overflow_Q(tube_id(s), h, g) >= Q:
            return s
    return None


# ---------- options ----------
def option(name):
    r = {"name": name}
    loc = name in ("A", "C")
    # branch design flow (m3/s) per module: what the header must deliver
    bdes = {}
    for g in G:
        daily = (BB["makeup"][g] if loc else T[g] + food[g])  # bound recovery for local loop sizing
        bdes[g] = daily / rho / 86400 * I["peak_factor"] * I["control_factor"]
    gal = I["galley_kg_d"] / rho / 86400 * I["peak_factor"] * I["control_factor"]
    Qh = sum(bdes.values()) + gal
    r["branch_design_L_s"] = {g: q * 1000 for g, q in bdes.items()}; r["galley_design_L_s"] = gal * 1000
    r["header_design_L_s"] = Qh * 1000
    hs = pick(Qh, I["min_pressure_tube"]); bs = {g: pick(q, I["min_pressure_tube"]) for g, q in bdes.items()}
    r["header_tube"] = hs; r["branch_tube"] = bs
    r["K1"] = {"header_v": vel(Qh, tube_id(hs)), "branch_v": {g: vel(bdes[g], tube_id(bs[g])) for g in G}}
    r["K1"]["pass"] = r["K1"]["header_v"] <= I["v_max"] and all(v <= I["v_max"] for v in r["K1"]["branch_v"].values())

    def deliver(g, d_ro, P_kPa):
        Lh = I["bay_m"][g] * I["route_slack"]; Lb = I["in_module_m"] * I["route_slack"]
        dp_fix = I["cv_crack_kPa"] * 1e3 + dp_pipe(Qh, tube_id(hs), Lh) + rho * gs["Earth"] * I["dz_adverse_m"]
        avail = P_kPa * 1e3 - dp_fix
        lo, hi = 0.0, 0.01
        for _ in range(80):
            q = (lo + hi) / 2
            need = dp_pipe(q, tube_id(bs[g]), Lb, I["k_valves"] + I["k_fittings"]) + ro_dp(q, d_ro)
            lo, hi = (q, hi) if need < avail else (lo, q)
        return lo

    K2 = {g: {"Q_L_s": deliver(g, I["ro_bore_mm"], I["pt_start_kPa"]) * 1000, "need_L_s": bdes[g] * 1000} for g in G}
    for g in G:
        K2[g]["pass"] = K2[g]["Q_L_s"] >= K2[g]["need_L_s"]
    r["K2"] = K2; r["K2_pass"] = all(K2[g]["pass"] for g in G)
    D2 = {g: deliver(g, 1.0, I["pt_start_kPa"]) * 1000 >= bdes[g] * 1000 for g in G}
    r["D2_decoy_passes"] = all(D2.values())
    # K3 overflow of TK-NS-Gn, largest inflow
    qmax_ro = ro_Q(I["hab_supply_kPa_above_cabin"][1] * 1e3, I["ro_bore_mm"])
    q_in = qmax_ro + (I["pcd_flow_L_s"] / 1000 if loc else 0.0)
    r["overflow_inflow_L_s"] = q_in * 1000
    ovs = {pl: overflow_size(q_in, gv) for pl, gv in gs.items()}
    r["overflow_tube"] = ovs
    s_m = ovs["Moon"]
    r["K3"] = {"tube": s_m, "head_mm_moon": None, "pass": s_m is not None}
    if s_m:
        D = tube_id(s_m); lo, hi = 0.0, 0.5
        for _ in range(80):
            h = (lo + hi) / 2; lo, hi = (h, hi) if overflow_Q(D, h, gs["Moon"]) < q_in else (lo, h)
        r["K3"]["head_mm_moon"] = hi * 1000
    e = ovs["Earth"]
    r["D1_decoy_passes"] = overflow_Q(tube_id(e), I["overflow_head_max_mm"] / 1000, gs["Moon"]) >= q_in if e else False
    r["D1_earth_tube"] = e
    # reserve
    draw = (sum(BP["makeup"].values()) if loc else Ttot + sum(food.values())) + I["galley_kg_d"]
    drawB = (sum(BB["makeup"].values()) if loc else Ttot + sum(food.values())) + I["galley_kg_d"]
    use = I["max_fill"] - I["heel"]
    r["reserve_draw_kg_d"] = draw; r["reserve_draw_bound_kg_d"] = drawB
    r["reserve_gross_m3"] = {str(d): draw * d / rho / use for d in [I["autonomy_d"]] + I["autonomy_sens_d"]}
    r["M1_habitat_kg_d"] = 0.0 if loc else sum(BP["cond"].values())
    r["M1_crew_multiple"] = r["M1_habitat_kg_d"] / (I["crew"] * I["crew_water_kg_d"])
    r["M4_hatch_lines"] = 1 if name == "A" else 2
    r["M5"] = {"header_L_s": Qh * 1000, "tube": hs}
    r["valves_extra"] = {"A": 0, "B": 0, "C": 4}[name]
    return r


OPT = {n: option(n) for n in "ABC"}
# reserve chosen size from option A (round up to 0.05 m3)
vA = math.ceil(OPT["A"]["reserve_gross_m3"][str(I["autonomy_d"])] / 0.05) * 0.05
for n, r in OPT.items():
    use = I["max_fill"] - I["heel"]
    r["M3_autonomy_h_with_A_tank"] = vA * use * rho / r["reserve_draw_kg_d"] * 24
    r["M3_autonomy_h_with_A_tank_bound"] = vA * use * rho / r["reserve_draw_bound_kg_d"] * 24
    g7 = r["reserve_gross_m3"][str(I["autonomy_d"])]
    r["M2"] = {"gross_m3": g7, "water_kg": g7 * use * rho, "tank_kg": g7 * 1000 * I["tank_kg_per_L"]}
    r["K5"] = {"gross_m3": g7, "pass": g7 <= I["reserve_gross_max_m3"]}
OUT["reserve_tank_m3"] = vA

# ---------- common checks ----------
D_out = tube_id(I["min_pressure_tube"])
bo = rho * gs["Moon"] * 0.025 ** 2 / I["sigma"]
OUT["K4"] = {"gap_mm": I["airgap_mm"], "rule_mm": max(2 * D_out * 1000, 25), "bond_moon_25mm": bo,
             "pass": I["airgap_mm"] >= max(2 * D_out * 1000, 25) and bo >= I["bond_min"]}
npsha = I["p_cabin_min_kPa"] - I["pv_kPa"] - I["suction_loss_kPa"]
OUT["K6"] = {"npsha_kPa": npsha, "npshr_kPa": I["npshr_kPa"], "margin": npsha / I["npshr_kPa"], "pass": npsha / I["npshr_kPa"] >= I["npsh_margin_min"]}
peak_cd = max(BP["cond"].values()) / rho / 86400 * I["peak_factor"]
cap = {pl: gravity_Q(tube_id(I["min_gravity_tube"]), I["drain_slope"], gv) for pl, gv in gs.items()}
OUT["K7"] = {"tube": I["min_gravity_tube"], "need_L_s": 2 * peak_cd * 1000, "cap_L_s": {k: v * 1000 for k, v in cap.items()}, "pass": cap["Moon"] >= 2 * peak_cd}
# K8 surge: longest column (G4 header run plus branch) at branch velocity with the orifice open at 300 kPa (worst)
L = I["bay_m"]["G4"] * I["route_slack"] + I["in_module_m"] * I["route_slack"]
vmax_b = vel(ro_Q(I["hab_supply_kPa_above_cabin"][1] * 1e3, I["ro_bore_mm"]), tube_id(I["min_pressure_tube"]))
t_min = rho * 2 * L * vmax_b / (I["surge_max_kPa"] * 1e3)
tcrit = 2 * L / I["wave_speed_m_s"]
OUT["K8"] = {"L_m": L, "v_m_s": vmax_b, "t_close_min_s": t_min, "t_crit_s": tcrit, "joukowsky_kPa": rho * I["wave_speed_m_s"] * vmax_b / 1e3,
             "pass": t_min <= I["close_s_max_practical"] and t_min > tcrit}
# K9 vents
A = math.pi * (I["hole_mm"] / 1000) ** 2 / 4; P = I["p_cabin_min_kPa"] * 1e3; Rg, gam = 287.0, 1.4
mdot = 0.6 * A * P * math.sqrt(gam / (Rg * I["air_T_K"])) * (2 / (gam + 1)) ** ((gam + 1) / (2 * (gam - 1)))
mass = P / (Rg * I["air_T_K"]) * I["module_m3"]; tau = mass / mdot
Qv = I["ullage_m3"] / tau; rho_a = P / (Rg * I["air_T_K"])
Dv = tube_id("1/2"); dpv = I["vent_k"] * rho_a * vel(Qv, Dv) ** 2 / 2
OUT["K9"] = {"tau_s": tau, "dPdt_Pa_s": P / tau, "air_m3_s": Qv, "dp_kPa": dpv / 1e3, "pass": dpv / 1e3 <= I["vent_dp_max_kPa"]}

OUT["options"] = OPT
feas = [n for n, r in OPT.items() if r["K5"]["pass"] and r["K1"]["pass"] and r["K2_pass"] and r["K3"]["pass"]]
common = OUT["K4"]["pass"] and OUT["K6"]["pass"] and OUT["K7"]["pass"] and OUT["K8"]["pass"] and OUT["K9"]["pass"]
rank = sorted(feas, key=lambda n: (OPT[n]["M1_habitat_kg_d"], OPT[n]["M4_hatch_lines"], OPT[n]["valves_extra"])) if common else []
OUT["feasible"] = feas; OUT["common_pass"] = common; OUT["recommend"] = rank[0] if rank else None
OUT["controls_pass"] = OUT["C1"]["pass"] and OUT["C2"]["pass"] and OUT["C3"]["pass"]
OUT["decoys_fail_as_required"] = (not any(r["D1_decoy_passes"] for r in OPT.values())) and (not any(r["D2_decoy_passes"] for r in OPT.values()))
json.dump(OUT, open("results_E185.json", "w"), indent=1, default=float)
print(json.dumps({k: OUT[k] for k in ("C1", "C2", "C3", "K4", "K6", "K7", "K8", "K9", "feasible", "recommend", "controls_pass", "decoys_fail_as_required", "reserve_tank_m3")}, indent=1, default=float))
for n, r in OPT.items():
    print(n, json.dumps({k: r[k] for k in ("M1_habitat_kg_d", "M1_crew_multiple", "M2", "M3_autonomy_h_with_A_tank", "M4_hatch_lines", "M5", "branch_tube", "K1", "K2_pass", "K3", "overflow_tube", "D1_earth_tube", "D1_decoy_passes", "D2_decoy_passes", "K5", "overflow_inflow_L_s")}, default=float))
