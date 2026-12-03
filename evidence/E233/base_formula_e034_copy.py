"""E-034 run: system re-baseline for P8 (DR-03) with crew time booked once (REQ-029). LP and system objective copied from E-032; downstream formulas from E-029/E-033. Implements E034_preregistration.md."""
import hashlib, json, statistics, itertools
import scipy
from scipy.optimize import linprog
H = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
assert H("inputs_frozen.json") == "55c2567029d48d36c79b00a4eca2166057e5f99e207d9d8abfcadb7278d7459b", "inputs changed"
assert H("E034_preregistration.md") == "f2af049b1f5e26e1910c9bbbeb42fa2dd56a01a23165c0b2936ee688e5d73161", "prereg changed"
for f, h in (("e005_inputs_frozen.json", "f82d8202870b948d71c6dec66505e03a6e19a584e3b73b63c8a0ad73c5968d0c"), ("e031_inputs_frozen.json", "43fa6a85537daf1f6ae4f09802ae61cb3f1d62094b727dcc91e4030dcd3c3c74"), ("e032_inputs_frozen.json", "d0b77983be834f020fda38d316bb35763756a8e75bc4b58003e1a8620a5e63a4")):
    assert H(f) == h, f
IN = json.load(open("e005_inputs_frozen.json")); E4 = IN["from_E004"]; E3 = E4["from_E003"]; E2 = E3["from_E002"]
C0 = E2["crops"]; S = E2["scp"]; TG = E2["targets"]; M = E2["mission"]; L = E2["lighting"]
FP = E3["food_pattern_3000kcal_per_person"]; EQ = E3["equivalents"]
FIB = E4["fiber_g_per_100g"]; RET = E4["retention_pct"]; PR = E4["protein"]; GA = E4["glycoalkaloid"]; CT = E4["crew_time"]
NEW = IN["new_crops"]; FLOW = IN["bvad_table_4_91_flows"]
J31 = json.load(open("e031_inputs_frozen.json"))
NEW = dict(NEW, rice=J31["new_crops_e031"]["rice"])
FLOW = {k: dict(v, rice=J31["bvad_flows_rice"][k]) if isinstance(v, dict) else v for k, v in FLOW.items()}
CREW = M["crew"]; D = CREW * M["kcal_per_crew_day"]; T = D * M["nonearth_fraction"]
GROUPS = {"veg_dark_green": FP["veg_dark_green_cup_wk"] / 7, "veg_red_orange": FP["veg_red_orange_cup_wk"] / 7,
          "veg_beans_peas": FP["veg_beans_peas_cup_wk"] / 7, "veg_starchy": FP["veg_starchy_cup_wk"] / 7}
ALLG = list(GROUPS) + ["grains_whole", "nuts_seeds_soy", "fruit"]

def crop_table(include=(), lib="A", pepper_yield=1.0, pepper_vitc=1.0):
    rue = E4["library_B_measured_rue"]["g_dm_per_mol"]
    bv = {n: C0[n]["edible_dry_g_m2_d"] / C0[n]["dli_mol_m2_d"] for n in C0}
    ratio = {n: rue[n] / bv[n] for n in rue}; med = statistics.median(ratio.values())
    tab = {}
    for n, c in C0.items():
        dry = c["edible_dry_g_m2_d"]
        if lib == "B":
            r = rue[n] if n in rue else bv[n] * (ratio["white_potato"] if n == "sweet_potato" else med)
            dry = r * c["dli_mol_m2_d"]
        e = EQ[n]
        tab[n] = dict(kcal=c["kcal"], water=c["water"], prot=c["protein"], fat=c["fat"], vitc=c["vitc_mg"] * RET[n]["vitc"] / 100,
                      thia=c["thiamin_mg"] * RET[n]["thiamin"] / 100, fib=FIB[n], dry=dry, dli=c["dli_mol_m2_d"],
                      group=e["group"], g_eq=e.get("g_per_cup_eq", e.get("g_per_oz_eq")))
    for n in include:
        c = NEW[n]; dry = c["edible_dry_g_m2_d"]
        if lib == "B":
            dry = IN["library_B_new"]["pepper"]["rue_g_dm_per_mol"] * c["dli_mol_m2_d"] if n == "pepper" else dry / c["dli_mol_m2_d"] * med * c["dli_mol_m2_d"]
        if n == "pepper": dry *= pepper_yield
        tab[n] = dict(kcal=c["kcal"], water=c["water"], prot=c["protein"], fat=c["fat"],
                      vitc=c["vitc_mg"] * c["retention"]["vitc"] / 100 * (pepper_vitc if n == "pepper" else 1.0),
                      thia=c["thiamin_mg"] * c["retention"]["thiamin"] / 100, fib=c["fiber"], dry=dry, dli=c["dli_mol_m2_d"],
                      group=c["group"], g_eq=c.get("g_per_cup_eq", c.get("g_per_oz_eq")))
    return tab

def potato_cap_g(tga, bw): return GA["loael_mg_per_kg_bw"] / GA["moe"] * bw / tga * 1000.0

def solve(include=("pepper",), lib="A", grain="G1", p=1.2, tga=None, eff=None, ceiling=2.0, bw=None,
          pepper_yield=1.0, pepper_vitc=1.0, drop=None, caps=None, nocap_groups=(), fatfree=False, obj=None):
    tga = GA["tga_mg_per_kg_fresh_mean"] if tga is None else tga; bw = PR["body_mass_kg"] if bw is None else bw
    eff = eff or L["led_efficacy_umol_per_J"]
    tab = crop_table(include, lib, pepper_yield, pepper_vitc); names = list(tab); n = len(names)
    rows = []
    for k in names:
        t = tab[k]; kc = t["kcal"]
        kcal_m2 = t["dry"] * kc / (100 - t["water"]); kwh_m2 = t["dli"] / (eff * 1e-6 * L["delivery_fraction"]) / 3.6e6
        r = dict(name=k, kcal_m2=kcal_m2, cost=kwh_m2 / kcal_m2, vitc=t["vitc"] / kc, thia=t["thia"] / kc, prot=t["prot"] / kc,
                 fat=t["fat"] / kc, fib=t["fib"] / kc, g_fresh=100.0 / kc)
        for g in ALLG: r[g] = (100.0 / (kc * t["g_eq"])) if t["group"] == g else 0.0
        rows.append(r)
    A, b, lab = [], [], []
    def add(co, rhs, name):
        if drop and name.split(":")[0] == drop: return
        A.append(co); b.append(rhs); lab.append(name)
    add([-1.0] * n, -T, "energy")
    add([-r["vitc"] for r in rows], -CREW * TG["vitc_mg_per_person_day"]["value"], "vitamin C")
    add([-r["thia"] for r in rows], -CREW * TG["thiamin_mg_per_person_day"]["value"], "thiamin")
    Pt = p * bw * CREW; add([-(r["prot"] - Pt / D) for r in rows], 0.0, "protein floor")
    add([4 * r["prot"] - TG["protein_energy_max"] for r in rows], 0.0, "protein ceiling")
    Ft = E4["fiber_target_g_per_person_day"]["value"] * CREW; add([-(r["fib"] - Ft / D) for r in rows], 0.0, "fiber")
    if not fatfree: add([-(9 * r["fat"] - TG["fat_energy_min"]) for r in rows], 0.0, "fat floor")
    if not fatfree: add([9 * r["fat"] - TG["fat_energy_max"] for r in rows], 0.0, "fat ceiling")
    cap = potato_cap_g(tga, bw)
    for g, per in GROUPS.items():
        floor = min(per, cap / EQ["white_potato"]["g_per_cup_eq"]) if g == "veg_starchy" else per
        add([-r[g] for r in rows], -CREW * floor, g + ":floor")
        if g not in nocap_groups: add([r[g] for r in rows], CREW * per * ceiling, g + ":ceiling")
    add([-r["grains_whole"] for r in rows], -CREW * E4["grain_arms"][grain]["grown_whole_grain_oz_eq_per_person_day"], "grains")
    add([-r["nuts_seeds_soy"] for r in rows], -CREW * FP["nuts_seeds_soy_oz_wk"] / 7, "nuts seeds soy")
    ip = names.index("white_potato")
    add([rows[ip]["g_fresh"] if i == ip else 0.0 for i in range(n)], CREW * cap, "glycoalkaloid")
    for cn, cg in (caps or {}).items():
        ic = names.index(cn); add([rows[ic]["g_fresh"] if i == ic else 0.0 for i in range(n)], CREW * cg, "acceptability")
    cf = E4["single_crop_cap"]["value"]
    for i, r in enumerate(rows):
        if grain == "G2" and r["name"] == "wheat": continue
        add([(1 - cf) if j == i else -cf for j in range(n)], 0.0, "single crop cap:" + r["name"])
    res = linprog([obj(r) if obj else r["cost"] for r in rows], A_ub=A, b_ub=b, bounds=[(0, None)] * n, method="highs")
    if res.status != 0: return dict(feasible=False, message=res.message)
    x = res.x; G = sum(x); area_i = {rows[i]["name"]: x[i] / rows[i]["kcal_m2"] for i in range(n)}; area = sum(area_i.values())
    mix = {rows[i]["name"]: x[i] / G for i in range(n) if x[i] > 1e-6}
    labor_h_wk = area * CT["min_per_m2_day"] * 7 / 60
    o2_ksc = area * E4["flows"]["crop_o2_g_m2_d"] / 1000; o2_bvad = sum(area_i[k] * FLOW["o2_g_m2_d"][k] for k in area_i) / 1000
    crew_o2 = CREW * E4["flows"]["crew_o2_kg_cm_d"]
    return dict(feasible=True, kW=sum(x[i] * rows[i]["cost"] for i in range(n)) / 24, kW_by_crop={rows[i]["name"]: x[i] * rows[i]["cost"] / 24 for i in range(n)}, kcal_by_crop={rows[i]["name"]: x[i] for i in range(n)}, area_m2=area, area_by_crop=area_i, grown_share=G / D, mix=mix,
                top2=sorted(mix, key=mix.get, reverse=True)[:2],
                fresh_g_person_day=sum(x[i] * rows[i]["g_fresh"] for i in range(n)) / CREW,
                g_person_day={rows[i]["name"]: x[i] * rows[i]["g_fresh"] / CREW for i in range(n) if x[i] > 1e-6},
                vitc_mg_pp=sum(x[i] * rows[i]["vitc"] for i in range(n)) / CREW,
                protein_g_pp=sum(x[i] * rows[i]["prot"] for i in range(n)) / CREW,
                fiber_g_pp=sum(x[i] * rows[i]["fib"] for i in range(n)) / CREW,
                fat_g_pp=sum(x[i] * rows[i]["fat"] for i in range(n)) / CREW, kcal_pp=G / CREW,
                kcal_mix_pp={rows[i]["name"]: x[i] / CREW for i in range(n) if x[i] > 1e-6},
                fruit_cup_eq_pp=sum(x[i] * rows[i]["fruit"] for i in range(n)) / CREW,
                binding=[lab[i] for i, s in enumerate(res.ineqlin.residual) if abs(s) < 1e-6 * max(1, abs(b[i]))],
                labor_h_per_week=labor_h_wk,
                automation_factor={"90h": labor_h_wk / IN["crew_time_range_h_per_week"]["nominal"], "45h": labor_h_wk / IN["crew_time_range_h_per_week"]["conservative"]},
                o2_ratio={"ksc_avg": o2_ksc / crew_o2, "bvad_per_crop": o2_bvad / crew_o2},
                o2_kg_d={"ksc_avg": o2_ksc, "bvad_per_crop": o2_bvad, "crew": crew_o2},
                transpiration_t_d={"ksc_avg": area * E4["flows"]["transpiration_kg_m2_d"] / 1000,
                                   "bvad_per_crop": sum(area_i[k] * FLOW["transpiration_kg_m2_d"][k] for k in area_i) / 1000})

def drop_test(**kw):
    gs = ["acceptability", "energy", "vitamin C", "thiamin", "protein floor", "protein ceiling", "fiber", "fat floor", "fat ceiling", "veg_dark_green",
          "veg_red_orange", "veg_beans_peas", "veg_starchy", "grains", "nuts seeds soy", "glycoalkaloid", "single crop cap"]
    return [g for g in gs if solve(drop=g, **kw)["feasible"]]






K = json.load(open("e032_inputs_frozen.json"))
OFF = tuple(J31["groups_off"]); CAP9 = dict(J31["e028_caps_g"]); HR = J31["habitual_refs_g_per_day"]
CAP11 = dict(CAP9, rice=HR["rice"]["value"], strawberry=HR["strawberry"]["value"]); INC11 = ("pepper", "strawberry", "rice")
VO, PO, GR, SF, AI, BI, CR = K["volume"], K["power"], K["growth"], K["site_factors"], K["area_items"], K["biomass_items"], K["crew"]
W = dict(CR["weights_h_per_kg"]); W["peanut"] = W.pop("peanut_kernel_kf070"); vmid = (W["white_potato"] + W["dry_bean"]) / 2
for c in ("lettuce", "pepper", "tomato", "strawberry"): W[c] = vmid
W["soybean"] = W["dry_bean"]
P5 = solve(); P5g = {c: v * CREW for c, v in P5["g_person_day"].items()}; S5 = sum(P5g[c] * W[c] for c in P5g)
def coeff(site="moon_fission", crew_mode="e030", pcase="design", extras=True):
    f = SF[site]; pt = f["power_kg_kwe"] + f["thermal_kg_kwth"]
    nl = PO["nonlighting_kW_per_m2_design"] if pcase == "design" else (PO["p5_target_kW"] - PO["p5_kW"]) / PO["p5_area_m2"]
    def per_m2(c):
        v = 1 / VO["levels"][c] / (1 - VO["aisle_frac"]) * VO["room_height_m"] * (1 + VO["service_frac"])
        k = GR["mass_kg_per_m2"] + v * GR["unshielded_vol_kg_m3"] + nl * pt
        if crew_mode == "bvad": k += GR["bvad_crew_CMh_per_m2_y"] * GR["mission_days"] / 365 * f["crew_kg_cmh"]
        if extras:
            k += AI["automation_esm_t_U"][site] * 1000 / AI["per_area_of_m2"]
            k += BI["inedible_dry_g_m2_d"][c] / 1000 * (BI["loop_esm_t_U_bvad"][site] * 1000 + BI["oxidizer_kg"] * BI["spares_frac"]) / BI["per_inedible_kg_d"]
        return k
    per_kW = GR["led_fixture_kg_per_kW"] + pt
    crew_h = lambda c: CR["plant_p5_S2_h_week"] * W[c] / S5  # hours/week per g/day of crop c
    per_g = (lambda c: crew_h(c) * CR["days"] / 7 * f["crew_kg_cmh"]) if crew_mode == "e030" else (lambda c: 0.0)
    return per_m2, per_kW, per_g
def objective(**kw):
    per_m2, per_kW, per_g = coeff(**kw)
    return lambda r: (per_m2(r["name"]) / r["kcal_m2"] + per_kW * r["cost"] / 24 + per_g(r["name"]) * r["g_fresh"]) / 1000
def score(g, **kw):
    per_m2, per_kW, per_g = coeff(**kw)
    a = {c: v for c, v in g["area_by_crop"].items() if v > 1e-9}
    gt = {c: v * CREW for c, v in g["g_person_day"].items()}
    parts = dict(area_linked=sum(per_m2(c) * a[c] for c in a) / 1000, lighting_linked=per_kW * g["kW"] / 1000, crew=sum(per_g(c) * gt[c] for c in gt) / 1000)
    return dict(total_t=sum(parts.values()), parts=parts, plant_h_week=CR["plant_p5_S2_h_week"] * sum(gt[c] * W[c] for c in gt) / S5,
                area=g["area_m2"], kW=g["kW"], design_kW=g["kW"] + PO["nonlighting_kW_per_m2_design"] * g["area_m2"])

Q = json.load(open("inputs_frozen.json")); Z = Q["e029"]; E22 = Z["e022"]; CQ = Q["crew"]; SITES = ["moon_fission", "moon_solar_rfc", "mars"]
P7 = solve(caps=CAP9, nocap_groups=OFF, fatfree=True)
P8 = solve(caps=CAP9, nocap_groups=OFF, fatfree=True, obj=objective())
s8 = score(P8); C2 = dict(total=s8["total_t"], area=P8["area_m2"], kW=P8["kW"])
assert abs(s8["total_t"] - Q["controls"]["e032_s1_total_t"]) < 1e-6 and abs(P8["area_m2"] - Q["controls"]["e032_s1_area"]) < 1e-6 and abs(P8["kW"] - Q["controls"]["e032_s1_kW"]) < 1e-6, C2
INED = dict(Z["biomass"]["inedible_dry_g_m2_d"]); INED.pop("src", None); INED.update(Q["biomass_extra_inedible_g_m2_d"])
O2 = FLOW["o2_g_m2_d"]; TRB = FLOW["transpiration_kg_m2_d"]; KSC = Q["ksc_flows"]
def areas(g): return {k: v for k, v in g["area_by_crop"].items() if v > 1e-9}
def volume(ab):
    V = Z["volume"]; fp = sum(a / V["levels_nominal"].get(c, V["levels_default_unlisted"]) for c, a in ab.items())
    return fp / (1 - V["aisle_frac"]) * V["room_height_m"] * (1 + V["service_frac"])
PWR = Z["power"]; P5REF = Z["p5_ref"]; tnl = (PWR["p5_target_kW"] - 108.76477291588684) / P5REF["area_m2"]
def physical(g):
    ab = areas(g); A = g["area_m2"]
    return dict(area=A, volume=volume(ab), lighting=g["kW"], design_kW=g["kW"] + PWR["n1_nonlighting_kW_per_m2"] * A, target_kW=g["kW"] + tnl * A,
                o2_bvad=sum(ab[c] * O2[c] for c in ab) / 1000, o2_ksc=A * KSC["crop_o2_g_m2_d"] / 1000,
                transp_bvad=sum(ab[c] * TRB[c] for c in ab) / 1000, transp_ksc=A * KSC["transpiration_kg_m2_d"] / 1000,
                inedible=sum(ab[c] * INED[c] for c in ab) / 1000, area_by_crop=ab, g_person_day=g["g_person_day"])
# crew hours (E-030 Index B bracket and Index A nominal)
LB = 0.45359237; WB0 = {"wheat": 103 / (100 * 60 * LB), "white_potato": 25 / 907.18474, "sweet_potato": 51 / 907.18474, "dry_bean": 6.6 / (100 * LB), "rice": 202 / (100 * 45 * LB) / 0.8}
IA = CQ["index_A"]
WA0 = {"wheat": (47.5 + IA["wheat"]["processing"]) / 1000, "white_potato": IA["white_potato"]["harvest"] / 1000, "sweet_potato": IA["sweet_potato"]["harvest"] / 1000, "dry_bean": (IA["dry_bean"]["harvest"] + IA["dry_bean"]["processing"]) / 1000, "rice": WB0["rice"]}
P5g = P5["g_person_day"]
def weights(base, peanut_per_kg_shell, kf, v):
    w = dict(base); w["peanut"] = peanut_per_kg_shell / kf; vv = w["white_potato"] + v * (w["dry_bean"] - w["white_potato"])
    for c in ("lettuce", "pepper", "tomato", "strawberry"): w[c] = vv
    w["soybean"] = w["dry_bean"]; return w
def ratio(g, w): return sum(g[c] * w[c] for c in g) / sum(P5g[c] * w[c] for c in P5g)
pB = 8.7 / (100 * LB); pA = (IA["peanut"]["harvest"] + IA["peanut"]["processing"]) / 1000
KF = CQ["peanut_kernel_fraction"]
def ratios(g):
    br = [ratio(g["g_person_day"], weights(WB0, pB, kf, v)) for kf in (KF["low"], KF["high"]) for v in (0.0, 1.0)]
    return dict(B_nominal=ratio(g["g_person_day"], weights(WB0, pB, KF["nominal"], 0.5)), B_min=min(br), B_max=max(br), A_nominal=ratio(g["g_person_day"], weights(WA0, pA, KF["nominal"], 0.5)))
def hours(plan, r): p = CQ["plans"][plan]; return p["p5_plant"] * r + p["cook"] + p["proc"]
GE = Z["growth_esm"]; F = {k: v for k, v in GE["factors"].items() if k != "src"}; D = CQ["days"]
fz = E22["fertilizer"]
FERT = sum(fz["kg_per_person_year_full_diet_2500kcal"]) / 2 * fz["grown_kcal"] / 2500 * E22["crew"] * (E22["days"] / 365.25) * (1 - fz["recycle_frac_through_reactor"] * E22["loop_reactor_frac"]["bvad"]) / 1000
def totals(ph, plan_hours):
    out = {}
    for pc in ("design", "target"):
        kw = ph["design_kW"] if pc == "design" else ph["target_kW"]
        for o in ("U", "S"):
            for s in SITES:
                f = F[s]; vf = GE["unshielded_vol_kg_m3"] if o == "U" else f["vol_kg_m3"]["nominal"]
                growth = (ph["area"] * GE["mass_kg_per_m2"] + GE["led_fixture_kg_per_kW"] * ph["lighting"] + ph["volume"] * vf + kw * (f["power_kg_kwe"]["nominal"] + f["thermal_kg_kwth"]["nominal"])) / 1000
                rin = ph["inedible"] / P5REF["inedible_dry_kg_d"]; ra = ph["area"] / P5REF["area_m2"]
                parts = dict(growth_hw=growth, kitchen_stores_hw=Q["kitchen_nocrew_t"][o][s], automation=E22["automation_esm_t"][o][s] * ra,
                             biomass_loop=E22["loop_esm_t"]["bvad"][o][s] * rin, o2_backup=E22["oga_backup_esm_t"][s],
                             spares=(E22["oga_backup_kg"] + E22["thermal_oxidizer_kg"]["bvad"] * rin) * E22["spares_frac_of_hw_mass"]["nominal"] / 1000, fertilizer=FERT,
                             crew=plan_hours * D / 7 * CQ["kg_per_cmh"][s] / 1000)
                out[f"{pc}|{o}|{s}"] = dict(total=sum(parts.values()), parts=parts)
    return out
ph7, ph8 = physical(P7), physical(P8); r7, r8 = ratios(P7), ratios(P8)
C3 = dict(volume=ph7["volume"], design=ph7["design_kW"], o2=ph7["o2_bvad"], ined=ph7["inedible"])
c3e = Q["controls"]["e029_p7"]
assert abs(C3["volume"] - c3e["volume"]) < 1e-6 and abs(C3["design"] - c3e["design_kW"]) < 1e-6 and abs(C3["o2"] - c3e["o2_bvad"]) < 1e-6 and abs(C3["ined"] - c3e["inedible"]) < 1e-6, C3
t7 = totals(ph7, hours("S2", r7["B_nominal"]))
C1 = {k: t7[k]["total"] - Q["controls"]["e033_p7_totals_S2"][k] for k in t7}
assert all(abs(v) <= 0.01 for v in C1.values()), C1
t8 = totals(ph8, hours("S2", r8["B_nominal"])); t8lo = totals(ph8, hours("S2", min(r8["A_nominal"], r8["B_min"]))); t8hi = totals(ph8, hours("S2", r8["B_max"])); t8s3 = totals(ph8, hours("S3", r8["B_nominal"]))
R1 = dict(P7={k: v for k, v in ph7.items()}, P8={k: v for k, v in ph8.items()})
cheap = all(min(SITES, key=lambda s: t8[f"{pc}|{o}|{s}"]["total"]) == "moon_fission" for pc in ("design", "target") for o in ("U", "S"))
red = {f"{pc}|{s}": 1 - t8[f"{pc}|U|{s}"]["total"] / t8[f"{pc}|S|{s}"]["total"] for pc in ("design", "target") for s in SITES}
R2 = dict(totals={k: dict(S2_nominal=t8[k]["total"], S2_low=t8lo[k]["total"], S2_high=t8hi[k]["total"], S3_nominal=t8s3[k]["total"], parts=t8[k]["parts"], P7=t7[k]["total"], P8_minus_P7=t8[k]["total"] - t7[k]["total"]) for k in t8},
          moon_fission_cheapest=cheap, u_reduction=red, u_range=[min(red.values()), max(red.values())], verdict=("verdicts hold" if cheap and min(red.values()) > 0.4 else "a verdict changed"))
H2 = {k: hours("S2", v) for k, v in r8.items()}; H3 = {k: hours("S3", v) for k, v in r8.items()}
R3 = dict(ratios_P8=r8, ratios_P7=r7, S2_h_week=H2, S3_h_week=H3, S2_fits=H2["B_max"] <= CQ["budgets"]["S2"], S3_fits=H3["B_max"] <= CQ["budgets"]["S3"],
          S3_verdict=("fits" if H3["B_max"] <= 45 else ("fits nominally" if H3["B_nominal"] <= 45 else "does not fit")))
cov = lambda ph: {k: min(Q["e020_coverage_nominal"], ph["o2_" + k] / Q["crew_o2_kg_d"]) for k in ("ksc", "bvad")}
R4 = dict(P8=cov(ph8), P7=cov(ph7))
R5 = dict(P8_lighter_all=all(R2["totals"][k]["P8_minus_P7"] < 0 for k in t8), deltas={k: v["P8_minus_P7"] for k, v in R2["totals"].items()})
out = dict(input_hash=H("inputs_frozen.json"), prereg_hash=H("E034_preregistration.md"), script_hash=H(__file__), scipy=scipy.__version__,
           controls=dict(C1_p7_vs_e033=C1, C2_p8_vs_e032=C2, C3_p7_physical=C3), rules=dict(R1=R1, R2=R2, R3=R3, R4=R4, R5=R5))
json.dump(out, open("E034_results.json", "w"), indent=1, default=float)
r = lambda x: round(x, 2)
print("C1 max", max(abs(v) for v in C1.values()))
for k in ("area", "volume", "lighting", "design_kW", "target_kW", "o2_bvad", "o2_ksc", "transp_bvad", "transp_ksc", "inedible"): print("R1", k, r(ph7[k]), "->", r(ph8[k]))
for k, v in R2["totals"].items(): print("R2", k, "P7", r(v["P7"]), "P8", r(v["S2_nominal"]), f"[{r(v['S2_low'])}..{r(v['S2_high'])}]", "S3", r(v["S3_nominal"]), "d", r(v["P8_minus_P7"]))
print("R2", R2["verdict"], [round(x * 100) for x in R2["u_range"]]); print("R3", {k: r(v) for k, v in H2.items()}, {k: r(v) for k, v in H3.items()}, R3["S3_verdict"], {k: round(v, 3) for k, v in r8.items()})
print("R4", {k: {a: round(b, 3) for a, b in v.items()} for k, v in R4.items()}); print("R5", R5["P8_lighter_all"])
