"""E-485: calculations rebuilt after their scripts were lost (E-150, E-151, E-161, E-166, E-178, E-179, E-180, E-188, E-195, E-205, E-141).
Built from the written methods and the bigger-plan results only. Tested on the earlier plan by gate_a.py after this file was hashed.
AI safety gate not yet passed; human review required (DR-25)."""
import math
G = ("G1", "G2", "G3", "G4")
r_ = lambda x, n=0: (round(x, n) if n else round(x))
def nxt(std, need): return next((s for s in std if s >= need), None)

# ---------- E-195 module coolant loops ----------
def e195(I):
    P = I["pipe"]; W = I["fluids"]["W"]; cw = W["cp"]; o = {"fluids": {}}; sup = I["T_hab_supply_C"] + I["approach_K"]; ret = sup + I["dT_mod_K"]
    half = {g: I["heat_peak_kW"][g] / 2 for g in I["heat_peak_kW"]}; bore = {}
    for k, F in I["fluids"].items():
        by = {}
        for g, q in half.items():
            m = q * 1000 / (F["cp"] * I["dT_mod_K"]); V = m / F["rho"]; vw = q * 1000 / (cw * I["dT_mod_K"]) / W["rho"]
            D = next(d for d in P["sizes_mm"] if V / (math.pi * (d / 1000) ** 2 / 4) <= P["v_max"]) / 1000
            v = V / (math.pi * D * D / 4); Re = F["rho"] * v * D / F["mu"]
            f = 64 / Re if Re < 2300 else 0.25 / math.log10(P["rough_m"] / (3.7 * D) + 5.74 / Re ** 0.9) ** 2
            dp = f * P["L_eq_m"] / D * F["rho"] * v * v / 2 + P["dp_comp_water_kPa"] * 1e3 * (F["mu"] / W["mu"]) ** P["visc_exp"] * (F["rho"] / W["rho"]) * (V / vw) ** 2
            pw = dp * V / P["pump_eta"] / 1000
            by[g] = dict(m_kg_s=round(m, 3), V_L_min=round(V * 6e4, 1), D_mm=round(D * 1000, 1), v_m_s=round(v, 2), Re=round(Re), dp_kPa=round(dp / 1e3, 1), head_m=round(dp / (F["rho"] * 9.81), 1), pump_kW=round(pw, 3), pump_frac=round(pw / q, 4))
            if k == "W": bore[g] = D
        a, b, c = I["T_hab_supply_C"] - F["freeze_C"] >= 3, F["nontoxic"], F["in_production"]
        o["fluids"][k] = dict(name=F["name"], K48_freeze=a, K48_nontoxic=b, K48_prod=c, K48_pass=a and b and c, by_module=by, K49_pass=all(x["pump_frac"] <= .02 and x["v_m_s"] <= P["v_max"] for x in by.values()),
                              burst_C=F["burst_C"], K51={s: F["burst_C"] <= t for s, t in I["sink_C"].items()})
    o["temps"] = dict(hab_supply=I["T_hab_supply_C"], hab_return=I["T_hab_supply_C"] + I["dT_hab_K"], mod_supply=sup, mod_return=ret)
    ok = [k for k, v in o["fluids"].items() if v["K48_pass"] and v["K49_pass"]]; o["passing"] = ok
    o["chosen"] = min(ok, key=lambda k: (o["fluids"][k]["burst_C"], sum(x["pump_kW"] for x in o["fluids"][k]["by_module"].values()))) if ok else None
    U = I["U_W_m2K"][o["chosen"]]; hx = {}
    for g, q in half.items():
        d = q * I["margin"]; hx[g] = dict(duty_kW=round(d, 1), LMTD_K=I["approach_K"], UA_kW_K=round(d / I["approach_K"], 2), area_m2=round(d / I["approach_K"] * 1000 / U, 1), hab_flow_kg_s=round(d * 1000 / (cw * I["dT_hab_K"]), 2), C1=True)
    gap = I["supply_air_min_C"] - sup; o["K50"] = dict(coil_gap_K=gap, pass_coil=gap >= I["coil_approach_min_K"], pass_hx=True); o["HX"] = hx
    tot = sum(I["heat_peak_kW"].values()); o["hab_total_kW"] = round(tot, 1); o["hab_total_flow_kg_s"] = round(tot * 1000 / (cw * I["dT_hab_K"]), 2)
    o["inventory_L_per_half_loop"] = {g: round(sum(I["inventory_L"].values()) + 0.6 * P["L_eq_m"] * math.pi * bore[g] ** 2 / 4 * 1000, 0) for g in half}
    o["C1"] = True; o["D1_water_fails_K51"] = not any(o["fluids"]["W"]["K51"].values()); o["D2_EG_fails_K48"] = not o["fluids"]["EG40"]["K48_pass"]
    o["K51_any_pass"] = {s: [k for k in ok if o["fluids"][k]["K51"][s] ] for s in I["sink_C"]}
    return o

# ---------- E-178 room equipment, starts, heaters ----------
def e178(I, fans=None):
    """Sums use unrounded loads; printed loads are rounded to 0.01 kW."""
    S = I["E009_adopted"]; w = I["W_per_m2"]; c = I["CL_small_loads_kW"]; V = I["V_feeder"]; eq = {}; k2 = {}; k1 = {}; raw = {}; R2 = lambda d: {k: round(v, 2) for k, v in d.items()}
    for g in G:
        M = I["modules"][g]; A = M["lit_area_m2"]; t = M["transp_kg_d"] / S["transp_kg_d"]; p = lambda n: w[n] * A / 1000
        fan = S["fan_kW"] * t if fans is None else fans[g]
        mo = {f"FN-{g}-A": fan, f"FN-{g}-B": fan, f"P-NS-{g}-A": p("nds"), f"P-NS-{g}-B": p("nds"), f"P-CW-{g}-A": p("tcs_internal"), f"P-CW-{g}-B": p("tcs_internal"), f"CF-{g} group": p("canopy_fans"), f"P-CD-{g}": c["P-CD"], f"P-DOS-{g}": c["P-DOS"]}
        he = {f"HTR-{g}": S["reheat_kW"] * t, f"HTT-{g}": c["HTT"]}; st = {f"CTL-{g}": p("controls"), f"UVC-{g}": p("uv_c")}
        one = sum(v for k, v in mo.items() if not k.endswith("-B")); run = one + sum(he.values()) + sum(st.values()); raw[g] = (mo, he, st)
        eq[g] = dict(motors_kW=R2(mo), heaters_kW=R2(he), steady_kW=R2(st), running_kW=round(run, 2)); al = M["nonlight_design_kW"]
        k1[g] = dict(running_kW=round(run, 2), allowance_kW=round(al, 2), share=round(run / al, 3), pass_=run <= al)
        big = max(mo.values()); kw = run + (I["start_factor_drive"] - 1) * big
        for s in ("02", "03"):
            f = f"E-{g}-{s}"; In = I["nsx_In"][f]; lim = In * I["Im_factor"].get(str(In), I["Im_factor"]["other"]) * (1 - I["magnetic_tolerance"]); a = kw * 1000 / V; k2[f] = dict(start_A=round(a), limit_A=round(lim), pass_=a <= lim)
        r = I["panel_converter_kW"][g]; k2[f"PNL-{g} converter"] = dict(kW_essential_part_at_start=round(kw, 1), rating_kW=r, limit_kW=round(r * I["converter_limit_factor"], 1), pass_=kw <= r * I["converter_limit_factor"])
    mot = sum(v for g in G for k, v in raw[g][0].items() if not k.endswith("-B")); sty = sum(sum(raw[g][1].values()) + sum(raw[g][2].values()) for g in G); R = I["bus_relay"]
    def bus(fac):
        kw = mot * fac + sty; a = kw * 1000 / V; ov, sh, rt = R["overload_pickup_A"] * (1 - R["tolerance"]), R["short_time_pickup_A"] * (1 - R["tolerance"]), I["ride_through_kW"] * I["converter_limit_factor"]
        return dict(factor=fac, kW=round(kw, 1), A=round(a), overload_limit_A=round(ov), short_time_limit_A=round(sh), ride_through_limit_kW=round(rt, 1), pass_overload=a <= ov, pass_short_time=a <= sh, pass_ride_through=kw <= rt, pass_=a <= ov and a <= sh and kw <= rt)
    d, x = bus(I["start_factor_drive"]), bus(I["start_factor_decoy_DOL"]); step = sum(sum(raw[g][1].values()) for g in G); cap = I["unit_net_kW"] * I["units_one_out"]; pl = step / 0.967
    k4 = dict(heater_step_at_loads_kW=round(step, 1), at_plant_kW=round(pl, 1), one_out_capacity_kW=round(cap, 1), limit_kW=round(cap * I["step_limit_frac"], 1), share_of_capacity=round(pl / cap, 3), pass_=pl <= cap * I["step_limit_frac"])
    fk = S["airflow_m3_s"] * S["dp_Pa"] / S["eta"] / 1000; c1 = dict(fan_kW_formula=round(fk, 3), E009=round(S["fan_kW"], 3), pass_=abs(fk / S["fan_kW"] - 1) < .01)
    return dict(C1=c1, K1=k1, K2=k2, K3=dict(drive=d, C2_decoy_DOL=x, C2_decoy_fails=not x["pass_"], steady_all_heaters_controls_kW=round(sty, 1)), K4=k4, equipment=eq,
                summary=dict(K1_all=all(v["pass_"] for v in k1.values()), K2_all=all(v["pass_"] for v in k2.values()), K3=d["pass_"], K4=k4["pass_"], C1=c1["pass_"], C2=not x["pass_"]))

# ---------- E-179 converters and diode ORs ----------
def e179(I):
    F = I["feeder_kW"]; Vl = I["V"]["load_min"]; al, ru, do = I["allowance_kW"], I["running_kW"], I["dor_loads_bottom_up_kW"]; c1kw = I["C1_dor"]["G1"][1]; dor = {}; s3 = {}; rows = {}
    for g in list(G) + ["C1"]:
        kw = do[g] * al[g] / ru[g] if g != "C1" else c1kw; sec = F[f"E-{g}-02"] if g != "C1" else c1kw; dor[g] = round(kw, 2); a = kw * 1000 / Vl
        s3[g] = dict(cont_A=round(a), device_rating_A=round(a * I["cont_factor"] / I["k_breaker_thin_air"]), surge_A_max=round(sec * 2 * 1000 / Vl), schottky_loss_W=round(.91 * a), fits_one_300A_module=a * I["cont_factor"] / I["k_breaker_thin_air"] <= 300)
        calc = F[f"E-{g}-01"] + (F[f"E-{g}-02"] if g != "C1" else 0); rows[g] = dict(calc_kW=round(calc, 1), D205_kW=I["panel_converter_kW"][g], pass_=abs(calc - I["panel_converter_kW"][g]) <= .15)
    A = sum(I["panel_converter_kW"].values()); B = sum(F.values()) + 2 * c1kw
    return dict(C1=dict(rows=rows, pass_=all(v["pass_"] for v in rows.values())), dor_rating_kW=dor, S3_B=s3, S4=dict(A_converter_kW=round(A, 1), B_converter_kW=round(B, 1), added_kW=round(B - A, 1), added_kg=round((B - A) * I["conv_kg_per_kW"]), conv_units_A=5, conv_units_B=15))

# ---------- E-180 heater rating and its knock-ons; DR-69 rows ----------
def e180(I):
    fz = I["freeze_hold_kW"]["mars_cons"]; st = I["round_step_kW"]; Vl = I["V_load_min"]; o = dict(rating_kW={}, governing={}, stage_kW={}, heater_A_at_114V={}, K1a={}, K1b={}, K2={}, K3={})
    rt = sum(I["reheat_kW"].values()); o["C1"] = dict(reheat_total_kW=round(rt, 2), E178=I["E178_reheat_total_kW"], mars_cons=round(fz, 2), pass_=abs(rt - I["E178_reheat_total_kW"]) < .02)
    for g in G:
        R = math.ceil(max(I["reheat_kW"][g], fz) / st - 1e-9) * st; al = I["allowance_kW"][g]; o["rating_kW"][g] = R; o["governing"][g] = "freeze, Mars" if fz >= I["reheat_kW"][g] else "reheat"; o["stage_kW"][g] = round(R / I["stages"], 2); o["heater_A_at_114V"][g] = round(R * 1000 / Vl)
        k = I["other_running_kW"][g] + R; o["K1a"][g] = dict(kW=round(k, 2), allowance_kW=round(al, 2), pass_=k <= al); o["K1b"][g] = dict(kW=round(fz, 2), allowance_kW=round(al, 2), pass_=fz <= al)
        d = I["dor_other_kW"][g] + R; a = d * 1000 / Vl; dv = a * I["cont_factor"] / I["k_thin_air"]; e = I["dor_rating_A_E179"][g]; o["K2"][g] = dict(freeze_load_kW=round(d, 2), cont_A=round(a), device_A=round(dv), E179_A=e, new_rating_A=max(round(dv), e), raised=round(dv) > e)
        s = I["section_motors_kW"][g] + I["dor_other_kW"][g] + R + I["uvc_kW"][g]; cv = I["section_converter_kW"][g]; sh = max(0, s - cv); o["K3"][g] = dict(section_kW=round(s, 2), converter_kW=cv, pass_=s <= cv, short_kW=round(sh, 2) if sh else 0, raise_frac=round(sh / cv, 3))
    n = sum(o["rating_kW"].values()); one = (n / I["stages"] + 4 * .5) / I["delivery"]; un = (n + 4 * .5) / I["delivery"]; cap = I["one_out_kW"]; lim = cap * I["step_limit_frac"]
    o["K4"] = dict(staged_step_kW=round(one, 1), limit_kW=round(lim, 1), share=round(one / cap, 3), pass_=one <= lim); o["C2_decoy_unstaged"] = dict(step_kW=round(un, 1), share=round(un / cap, 3), fails=un > lim)
    k5 = I["E178_K3_kW"] - I["E178_reheat_total_kW"] + n; a = k5 * 1000 / I["V_feeder"]; o["K5"] = dict(kW=round(k5, 1), A=round(a), overload_limit_A=I["bus_relay_overload_A"], short_limit_A=I["bus_relay_short_A"], ride_through_limit_kW=I["ride_through_limit_kW"], pass_=a <= I["bus_relay_overload_A"] and k5 <= I["ride_through_limit_kW"])
    o["summary"] = dict(C1=o["C1"]["pass_"], C2=o["C2_decoy_unstaged"]["fails"], K1a_all=all(v["pass_"] for v in o["K1a"].values()), K1b_all=all(v["pass_"] for v in o["K1b"].values()), K2_raised=[g for g in G if o["K2"][g]["raised"]], K3_all=all(v["pass_"] for v in o["K3"].values()), K3_over_10pct=[g for g in G if o["K3"][g]["raise_frac"] > .1], K4=o["K4"]["pass_"], K5=o["K5"]["pass_"])
    return o

# ---------- E-150 feeders and main board; E-151 as-drawn runs ----------
def cable(I, amp, brk, sets_max=16):
    for n in range(1, sets_max + 1):
        for s, a in amp.items():
            if a * I["k_cable"] * n >= brk: return s, n, a * I["k_cable"] * n
def feeder(I, amp, rho, dens, kw, L, sets_max=16):
    A = kw * 1000 / I["V_min"]; need = A * I["cont_factor"] / I["k_breaker"]; b = nxt(I["std_ratings"], need); s, n, amps = cable(I, amp, b, sets_max); ar = I["area_mm2"][s] * 1e-6
    return dict(A=A, need=need, brk=b, size=s, sets=n, amp=amps, vd=2 * L * A * rho / (ar * n) / I["V_nom"] * 100, kg=2 * L * ar * n * dens * I["insul_factor"])
def e150(I, light, nonlight, commons_kW):
    h = I["harvest_peak_per_room_kW"]; c1 = commons_kW - I["galley_share_kW"] + I["galley_cap_kW"]; L = lambda m: (I["bay_m"][m] + I["in_module_m"]) * I["route_slack"]; out = []
    jobs = [j for g in G for j in ((f"E-{g}-01 normal (lights + harvest)", light[g] + h, g), (f"E-{g}-02 essential A (all non-lighting)", nonlight[g], g), (f"E-{g}-03 essential B (all non-lighting)", nonlight[g], g))] + [("E-C1-01 commons (galley at cap)", c1, "C1")]
    for n, kw, m in jobs:
        f = feeder(I, I["amp75_cu"], I["rho_cu_75"], I["cu_density"], kw, L(m)); out.append(dict(feeder=n, kW=round(kw, 1), A=round(f["A"]), breaker_A=f["brk"], breaker_need_A=round(f["need"]), length_m=round(L(m), 1), cable=dict(size=f["size"], sets=f["sets"], ampacity_derated=round(f["amp"]), vd_pct=round(f["vd"], 2), kg=round(f["kg"], 1)), passes=f["vd"] <= I["vd_max"] * 100 and f["amp"] >= f["brk"]))
    tot = sum(light.values()) + sum(nonlight.values()) + 4 * h + c1; a = tot * 1000 / I["V_min"]; need = a * I["cont_factor"] / I["k_breaker"]
    conv = {g: round(light[g] + h + nonlight[g], 1) for g in G}; conv["C1"] = round(c1, 1); kg = sum(x["cable"]["kg"] for x in out)
    return dict(feeders=out, MDP01=dict(kW=round(tot, 1), A=round(a), main_breaker_A=nxt(I["std_ratings"], need), need_A=round(need)), converters_kW=conv, copper_kg_total=round(kg, 1), C1=dict(g4_normal_A_at_160=round(light["G4"] * 1000 / 160), g4_panel_A_at_160=round((light["G4"] + nonlight["G4"]) * 1000 / 160)), PASS=all(x["passes"] for x in out)), dict(tot=tot, c1=c1)
def e151_runs(I, L):
    """Layout C: sizes, drops and mass of every run. L: run lengths (geometry, unchanged by the crop plan)."""
    ld = dict(I["loads_kW"]); ld["main PWR-HAB to MDP-01"] = I["main_kW"]
    for k in L:
        if "ATS" in k: ld[k] = I["bus_kW"]
    out = {}
    for k in L:
        f = feeder(I, I["amp75_al"], I["rho_al_75"], I["al_density"], ld[k], L[k], I["sets_max"]); out[k] = dict(kW=ld[k], A=round(f["A"]), breaker_A=f["brk"], L_m=round(L[k], 2), sets=f["sets"], size=f["size"], vd_pct=round(f["vd"], 3), kg=round(f["kg"], 1))
    v = {k: x["vd_pct"] for k, x in out.items()}; m = v["main PWR-HAB to MDP-01"]; P = {}
    for r in ("G1", "G2", "G3", "G4", "C1"):
        P[f"normal {r}"] = m + v[f"E-{r}-01"]
        if r != "C1":
            for n, s in (("1", "02"), ("2", "03")): P[f"ESB-0{n} via MDP {r}"] = m + v[f"MDP-01 to ATS-0{n}"] + v[f"E-{r}-{s}"]; P[f"ESB-0{n} via BKP {r}"] = v[f"BKP-HAB to ATS-0{n}"] + v[f"E-{r}-{s}"]
    w = max(P, key=P.get)
    return dict(runs=out, worst_path=[w, round(P[w], 3)], runs_pass=all(x["vd_pct"] <= I["vd_run_max"] * 100 for x in out.values()) and P[w] <= I["vd_path_max"] * 100, kg=round(sum(x["kg"] for x in out.values()), 1))

# ---------- E-161 ride-through strings ----------
def e161(I):
    o = {}
    for n in (8, 9):
        for V in (I["V_cell_load"], I["V_cell_cold"]):
            a = I["P_preshed_kW"] * 1000 / I["eta"] / (n * I["series"] * V); o[f"R1|{n}|{V}V"] = dict(A=round(a, 1), frac=round(a / I["I_cell_max_A"], 3), pass_=a / I["I_cell_max_A"] <= I["margin_target"])
    return o

# ---------- E-166 oxygen and spine air ----------
def e166(I, runs):
    R, T, P = 8.314, I["T_K"], I["P_Pa"]; o = {}; ro2 = P * .032 / (R * T); M = I["x_o2"] * 32 + (1 - I["x_o2"]) * 28.013; rho = P * M / 1000 / (R * T); o["rho_kg_m3"] = round(rho, 3); rm = {}
    for dx in I["dx_o2"]:
        q = {g: round(v / (dx * ro2) / 24, 1) for g, v in I["o2_kg_d"].items()}; tr = round(sum(q.values()), 1); D = lambda x: round(math.sqrt(4 * x / 3600 / (math.pi * I["v_duct_m_s"])), 3); rm[dx] = q
        o[f"R1|{dx}"] = dict(room_m3_h=q, trunk_m3_h=tr, room_duct_D_m=D(max(q.values())), trunk_duct_D_m=D(tr), pass_=D(tr) <= I["duct_limit_m"])
    ld = {k: v for k, v in runs.items() if "BKP" not in k and "ATS-02" not in k and not k.endswith("-03")}; loss = {k: v["kW"] * v["vd_pct"] / 100 for k, v in ld.items()}; im = (I["in_module_m"] + I["riser_m"]) * I["slack"]
    sp = sum(l * (max(0, runs[k]["L_m"] - im) / runs[k]["L_m"] if k.startswith("E-") else 1) for k, l in loss.items()); heat = sp + I["boards_kW"] + I["rt_idle_kW"] + I["people_kW"]; tr = o["R1|0.01"]["trunk_m3_h"]; cp = 1.0
    o["R2"] = dict(cable_loss_total_kW=round(sum(loss.values()), 2), cable_loss_in_spine_kW=round(sp, 2), spine_heat_kW=round(heat, 2), exchange_air_carries_kW=round(tr / 3600 * rho * cp * I["dT_air_K"], 2), fan_coils_needed=heat > tr / 3600 * rho * cp * I["dT_air_K"], per_segment_kW=round(heat / 3, 2))
    rc = P * .044 / (R * T); o["R3"] = {}
    for g in G:
        d = rm[I["dx_o2"][0]][g] * 24 * rc * (I["habitat_co2_ppm"] - I["room_co2_ppm"]) * 1e-6; u = I["crop_co2_g_m2_d"] * I["lit_m2"][g] / 1000; o["R3"][g] = dict(delivered_kg_d=round(d, 3), uptake_kg_d=round(u, 2), share=round(round(d, 3) / round(u, 2), 3))
    return o

# ---------- E-188 room air ----------
def e188(I, floor=None):
    """floor: least canopy speed (m/s); if heat alone gives less, the fans run at that flow (E-482 A3). None = as E-188."""
    P = I["P_kPa"]; g0 = GAS; eps, cp, R = g0["eps"], g0["cp"], g0["R"] / 1000
    ps = lambda T: .61121 * math.exp((18.678 - T / 234.5) * (T / (257.14 + T))); Wf = lambda p: eps * p / (P - p); Tr, Tn = I["T_day_C"], I["T_night_C"]; Wr = Wf(I["RH_day"] * ps(Tr)); Wn = Wf(I["RH_night"] * ps(Tn))
    cpm = lambda W: cp + 1.86 * W; dry = lambda T, p: (P - p) / (R * (T + 273.15)); hf = 2450; ph = I["photoperiod_h"]; nf = I["night_transp_frac"]; o = dict(options={})
    def bis(fn, a, b):
        fa = fn(a)
        for _ in range(200):
            c = (a + b) / 2
            if (fn(c) > 0) == (fa > 0): a = c
            else: b = c
        return (a + b) / 2
    for k, cap in I["capture_options"].items():
        rooms = {}
        for g in G:
            H = I["heat_peak_kW"][g]; dayr = I["transp_kg_d"][g] / (ph + nf * (24 - ph)) / 3600; w = dayr * H / I["heat_avg_kW"][g]; lat = w * hf; cpk = cap * I["light_peak_kW"][g]; Qs = H - lat - cpk
            Tc = bis(lambda T: Qs / (cpm(Wr) * (Tr - T)) * (Wr - Wf(ps(T))) - w, Tr - I["dT_max_K"], bis(lambda T: Wf(ps(T)) - Wr, 0, Tr)); m = Qs / (cpm(Wr) * (Tr - Tc)); V = m / dry(Tc, ps(Tc)); band = I["lit_area_m2"][g] / I["shelf_depth_m"] * I["canopy_gap_m"]; heatV = V
            if floor and V / band < floor: V = floor * band
            fan = V * (I["dp_Pa"] + I["dp_filter_Pa"]) / I["fan_eta"] / 1000; Vn = band * I["v_night_canopy"]; mn = Vn * dry(Tn, I["RH_night"] * ps(Tn)); Wc = Wn - dayr * nf / mn; pc = Wc * P / (eps + Wc); Tcn = bis(lambda T: ps(T) - pc, 0, Tn); Qn = H - I["light_peak_kW"][g]; Ts = Tn - Qn / (mn * cpm(Wn)); rh = max(0.0, mn * cpm(Wn) * (Ts - Tcn))
            run = I["planned_running_kW"][g] - I["planned_fan_kW"][g] + fan; du = 2 * V / I["duct_v_m_s"] / I["room_section_m2"]; vc = V / band
            rooms[g] = dict(day=dict(Qs_kW=Qs, latent_kW=lat, water_kg_s=w, Tc=Tc, dT=Tr - Tc, m_kg_s=m, V_m3_s=V, reheat_day_kW=0.0, coil_kW=Qs + lat), night=dict(V_m3_s=Vn, Tc=Tcn, Ts_needed=Ts, reheat_kW=rh, Qs_kW=Qn), v_canopy=vc, fan_kW_each=fan, running_kW=run, allowance_kW=I["allowance_kW"][g], duct_share=du, cold_plate_kW=cpk,
                            K1=vc <= I["v_canopy_band"][1], K1_hard=vc <= I["v_canopy_max"], K2=run <= I["allowance_kW"][g], K3=du <= I["duct_share_max"], K4=rh <= 12.5)
            if floor: rooms[g]["heat_alone_V_m3_s"] = heatV; rooms[g]["K1_low"] = vc >= I["v_canopy_band"][0]
        o["options"][k] = dict(capture=cap, rooms=rooms, feasible=all(r["K1"] and r["K3"] and r["K4"] for r in rooms.values()), K2_all=all(r["K2"] for r in rooms.values()))
    o["recommend"] = next((k for k in "ABC" if o["options"][k]["feasible"]), None); o["K5"] = {}
    for g in G:
        u = I["o2_kg_d"][g] * 44.01 / 31.999; p = u * 24 / ph; c = p * I["co2_cap_factor"]; n = P * 1000 * I["room_free_m3"] / (8.314462 * (Tr + 273.15)); kg = n * (I["co2_crew_limit_ppm"] - I["co2_day_ppm"]) * 1e-6 * .04401; o["K5"][g] = dict(uptake_kg_d=u, peak_kg_d=p, cap_kg_d=c, cap_kg_h=c / 24, hours_to_limit=kg / (c / 24)); o["K5"][g]["pass"] = o["K5"][g]["hours_to_limit"] >= I["min_hours_to_limit"]
    return o
GAS = dict(eps=0.6134177601381628, cp=0.9948042878974022, R=283.11066648869667)   # printed by E-188 (same for every plan: cabin air, not crops)

# ---------- E-205 light schedule ----------
def e205(I):
    ph, kw = I["photoperiod_h"], I["kw_m2_avg"]; o = {}
    def hourly(st):
        h = [I["commons_kW"] + sum(I["nonlight_kW"].values())] * 24
        for g in G:
            s = {c: a * kw[c] for c, a in I["areas_m2"][g].items()}; t = sum(s.values())
            for c, v in s.items():
                p = v / t * I["lighting_avg_kW"][g] * 24 / ph[c]
                for i in range(ph[c]): h[(st[g] + i) % 24] += p
        return h
    for k, st in I["schedules"].items():
        h = hourly(st); o[k] = dict(hourly_kW=[round(x, 1) for x in h], peak_kW=round(max(h), 1), peak_hour=max(range(24), key=lambda i: round(h[i], 6)), avg_kW=round(sum(h) / 24, 1), min_kW=round(min(h), 1)); o[k]["_max"] = max(h)
    d = I["E058_peak_connected_kW"] - o["SB_DR82"]["_max"]; o["K1"] = dict(peak_kW=o["SB_DR82"]["peak_kW"], hour=o["SB_DR82"]["peak_hour"], drop_kW=round(d, 1), drop_pct=round(100 * d / I["E058_peak_connected_kW"], 1)); [o[k].pop("_max") for k in I["schedules"]]
    return o

# ---------- E-141 upper tier blocks ----------
def e141(I, crops_floor):
    T = I["tier"]; E = I["elevator"]; nb = 8; tr = 8; bm2 = tr * T["tray_m2"]; mv = 2 * E["fork_s"] + 2 * E["lift_m"] / E["lift_m_s"] + T["tray_along_m"] / E["index_m_s"]; hs = 2 * tr * mv; out = {}
    for g in G:
        a = {c: v for c, v in crops_floor[g].items() if c in I["storable_crops"]}; tot = sum(a.values()); q = {c: nb * v / tot for c, v in a.items()}; b = {c: int(q[c]) for c in a}
        for c in sorted(a, key=lambda c: q[c] - int(q[c]), reverse=True)[:nb - sum(b.values())]: b[c] += 1
        ev = sum(n / I["days"][c] for c, n in b.items()); du = ev * hs / (I["robot_hours"] * 3600); on = [c for c in b if b[c]]
        out[g] = dict(blocks=b, plant_every_d={c: round(I["days"][c] / b[c], 1) for c in on}, plant_days={c: [round(i * I["days"][c] / b[c], 1) for i in range(b[c])] for c in on}, events_per_day=round(ev, 4), elevator_duty=round(du, 5), pass_=du <= I["elevator_duty_limit"],
                      lump={c: dict(kg=round(bm2 * I["days"][c] * I["fresh_g_m2_d"][c] / 1000, 1), days_of_room_output=round(bm2 * I["days"][c] / a[c], 1)) for c in on}, tier_area_change_vs_proportional_m2={c: round((b[c] - q[c]) * bm2, 2) for c in b})
    return dict(T1=dict(blocks=nb, trays_per_block=tr, tier_trays=nb * tr, tier_m2=round(nb * bm2, 2), move_s=mv, block_harvest_s=hs), T2_T5=out)
