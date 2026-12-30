"""E-529: materials. Usage: python3 run_E529.py results_E529.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.environ.get("E527", "/home/claude/e527w")]
import items, routes_E527 as old_rt, importlib.util, subprocess
_s = importlib.util.spec_from_file_location("routes_new", HERE + "/new/routes_E527.py"); rt = importlib.util.module_from_spec(_s); _s.loader.exec_module(rt)          # amendment A2: the new sizes; old_rt only for control C1
I = json.load(open(HERE + "/inputs_E529.json")); M, PL, SV, RU = I["metals"], I["plastics"], I["services"], I["rules"]; W = I["walls_mm"]["v"]; out = {}
v = lambda k: RU[k]["v"]
def moc(p, at=56.5):
    m = sorted((float(a), b) for a, b in PL[p]["moc"].items())
    if not m: return None
    if at <= m[0][0]: return m[0][1]
    for (a, x), (b, y) in zip(m, m[1:]):
        if a <= at <= b: return round(x + (y - x) * (at - a) / (b - a), 1)
    return m[-1][1]
def fire(p): m = moc(p); return None if m is None else m >= I["cabin"]["need_pct"]["v"]
def gates(m, s):
    d, f = M[m], []; w = s["wet"]
    if w == "roots" and d["bad"] > I["roots"]["limit_pct"]["v"]: f.append("F2 roots")
    if w == "pure oxygen" and m == "Ti-2": f.append("F3 oxygen")
    if w == "pure oxygen" and s["P"] > 3400 and m != "N04400": f.append("F3b oxygen above 3.4 MPa")          # amendment A1
    if s["what"].startswith("relief and vent") and m in ("6061-T6", "Cu"): f.append("F8 heat leak")          # amendment A1
    if w == "silver" and m in I["silver"]["barred"]: f.append("F4 silver")
    if s["T"] > d["Tmax"]: f.append("F5 heat")
    if w in ("roots", "silver", "waste", "water") and m in ("6061-T6", "Cu", "N04400"): f.append("F6 water")
    if w == "wet H2S" and m in ("Cu", "N04400"): f.append("F7 sulfide")
    return f
g = 9.80665
def tube(m, od, t): D, d = od / 1000, (od - 2 * t) / 1000; return math.pi / 4 * (D * D - d * d), math.pi / 64 * (D ** 4 - d ** 4), d
def surge(m, od, t, vel): d = (od - 2 * t); a = math.sqrt(v("K") / v("water") / (1 + v("K") * d / (M[m]["E"] * 1e9 * t))); return v("water") * a * vel
def check(m, od, t, s, drain):
    A, J, d = tube(m, od, t); X = M[m]; p = s["P"] * 1e3 + surge(m, od, t, s["v"]) if s["v"] else s["P"] * 1e3
    r = dict(burst_x=X["Fu_w"] * 1e6 / (p * (od - t) / 2 / t), D_t=od / t); liquid = s["wet"] in ("roots", "silver", "waste", "water", "HFE")
    w = g * (A * X["rho"] + (math.pi / 4 * d * d * v("water") if liquid else 0)); L = v("span_m"); r["bend_MPa"] = w * L * L / 8 * od / 2000 / J / 1e6; r["slope"] = w * L ** 3 / 24 / (X["E"] * 1e9 * J); r["kg_m"] = A * X["rho"]; r["surge_kPa"] = (p - s["P"] * 1e3) / 1e3
    r["ok"] = r["burst_x"] >= v("burst") and r["D_t"] <= v("od_over_t") and r["bend_MPa"] * v("yield_f") <= X["Fy"] and (not drain or r["slope"] <= v("slope_eaten")); return r
def wall(m, od, s, drain):
    for t in W:
        if 2 * t >= od: break
        r = check(m, od, t, s, drain)
        if r["ok"]: return dict(wall_mm=t, **{k: round(x, 5) if isinstance(x, float) else x for k, x in r.items()})
    return None
def ns_tubes():
    T = {}
    for r in ("G1", "G2", "G3", "G4"):
        for p in rt.routes(r):
            if p["kind"] in ("gutter", "drip"): continue
            T[p["od"]] = T.get(p["od"], 0) + sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:]))
    return [[k, round(x, 1)] for k, x in sorted(T.items())]
def al_room(r):
    k = 0
    for p in old_rt.routes(r): L = sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])); k += L * (math.pi / 4 * (p["od"] ** 2 - p["bore"] ** 2) if p["kind"] != "gutter" else 150.) * 1e-6 * 2700
    return k
# ---- pipes
P = {}
for k, s in SV.items():
    tb = ns_tubes() if s["tubes"] == "routes_E527" else s["tubes"]; c = {}
    for m in M:
        f = gates(m, s); ws = {str(od): wall(m, od, s, k in I["drain_checks"]) for od, _ in tb}
        if any(x is None for x in ws.values()): f.append("no wall strong enough")
        c[m] = dict(fails=f, walls={o: (x and x["wall_mm"]) for o, x in ws.items()}, kg=None if any(x is None for x in ws.values()) else round(sum(L * ws[str(od)]["kg_m"] for od, L in tb), 1), detail=ws)
    ok = {m: x["kg"] for m, x in c.items() if not x["fails"]}; best = min(ok, key=ok.get) if ok else None
    pick = "316L" if best and "316L" in ok and ok["316L"] - ok[best] < 20 else best
    P[k] = dict(what=s["what"], pick=pick, lightest=best, kg=ok.get(pick), choices={m: dict(kg=x["kg"], fails=x["fails"]) for m, x in c.items()}, walls=c[pick]["walls"] if pick else None, least=dict(burst_x=round(min(x["burst_x"] for x in c[pick]["detail"].values()), 1), bend_MPa=round(max(x["bend_MPa"] for x in c[pick]["detail"].values()), 1), surge_kPa=round(max(x["surge_kPa"] for x in c[pick]["detail"].values()))) if pick else None, m=round(sum(L for _, L in tb), 1), tubes=tb)
out["pipes"] = P
# gutters and drips
gl = sum(sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])) for r in ("G1", "G2", "G3", "G4") for p in rt.routes(r) if p["kind"] == "gutter"); dl = sum(sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])) for r in ("G1", "G2", "G3", "G4") for p in rt.routes(r) if p["kind"] == "drip")
gut = dict(m=round(gl, 1), kg=round(gl * .150 * .0005 * 4510, 1)); dr = dict(m=round(dl, 1), kg=round(dl * math.pi / 4 * (64 - 36) * 1e-6 * 2160, 1)); out["gutters"], out["drips"] = gut, dr
bare = sum(p["kg"] for p in P.values()) + gut["kg"] + dr["kg"]; ns = P["NS"]["kg"] + gut["kg"] + dr["kg"]
# foam on cold pipes
F = I["foam"]; Tr, Td = I["cabin"]["room_C"]["v"], I["cabin"]["dew_C"]["v"] + 1
def foam(od):
    r1 = od / 2000
    for mm in range(1, 80):
        r2 = r1 + mm / 1000; q = (Tr - F["T_pipe"]) / (math.log(r2 / r1) / (2 * math.pi * F["k"]) + 1 / (F["h"] * 2 * math.pi * r2)); Ts = Tr - q / (F["h"] * 2 * math.pi * r2)
        if Ts >= Td: return mm, math.pi * (r2 ** 2 - r1 ** 2) * PL["PVDF foam"]["rho"]
fo = {str(od): foam(od) for od, _ in SV["CW"]["tubes"]}; fkg = sum(L * fo[str(od)][1] for od, L in SV["CW"]["tubes"]); out["foam"] = dict(thick_mm={k: x[0] for k, x in fo.items()}, kg=round(fkg, 1))
lo, hi = v("fittings"); pipes_t = [round((bare * (1 + f) + fkg) / 1000, 2) for f in (lo, hi)]; m41 = [round(pipes_t[i] + I["ducts"]["t"][i], 2) for i in (0, 1)]
out["mass"] = dict(plant_food_bare_kg=round(ns, 1), was_plant_food_Al_kg=I["old"]["NS_Al_kg"], all_pipes_bare_kg=round(bare, 1), pipes_t=pipes_t, ducts_t=I["ducts"]["t"], M41_new_t=m41, M41_was_t=I["old"]["M41"], all_316L_plant_food_kg=round(P["NS"]["choices"]["316L"]["kg"], 1))
# panels
p = I["panel"]; pan = {}
for w, d in p["d"].items():
    A = 2 * p["w"] * p["l"] + 2 * (p["w"] + p["l"]) * d; n = 4 * p["n_room"]; pan[w] = dict(panels=n, area_m2=round(A, 3), Ti_t=round(n * (A * p["t_mm"] / 1000 * 4510 + p["fittings_kg"]) / 1000 + p["uv_t"], 2), PE_t=round(n * (A * p["HDPE_mm"] / 1000 * 950 + p["fittings_kg"]) / 1000 + p["uv_t"], 2), film_bag_was_low=True)
    q = v("water") * g * d; pan[w]["tie_spacing_mm"] = round(1000 * p["t_mm"] / 1000 * math.sqrt(M["Ti-2"]["Fy"] * 1e6 / 1.5 / (.308 * q)))
out["panels"] = pan
for w, d in p["d"].items(): pan[w]["Ti_band_t"] = [round(4 * p["n_room"] * (pan[w]["area_m2"] * p["t_mm"] / 1000 * 4510 + f) / 1000 + p["uv_t"], 2) for f in (.5, 1.5)]          # amendment A1
# water that runs back and E-527's rules, with the new sizes (amendments A1 V1 and A2)
A2 = json.loads(subprocess.run([sys.executable, "check_new.py"], cwd=HERE + "/new", capture_output=True, text=True).stdout); out["feed_and_drain"] = A2; stand = sum(x["feed_L"] + x["drain_L"] for x in A2["rooms"].values()) / 1000
walls = {float(k): x for k, x in P["NS"]["walls"].items()}; same = all(abs(rt.T[k][0] - 2 * walls[rt.T[k][0]] - rt.T[k][1]) < .011 for k in rt.T if k not in ("gutter", "drip")); out["walls_in_routes_match"] = same
# trays
t = I["tray"]; flat = t["w"] * t["l"] + 2 * (t["w"] + t["l"]) * t["d"]; ch = {n: n * (.15 + 2 * .15) * t["l"] + 2 * n * .15 * .15 for n in (2, 3)}; kg = {"flat": flat, "2 channels": ch[2], "3 channels": ch[3]}
out["trays"] = {k: round(A * t["t_mm"] / 1000 * 4510 + t["rim_kg"], 2) for k, A in kg.items()}; out["trays_in_plan"] = all(t["plan_kg"][0] <= x <= t["plan_kg"][1] for x in out["trays"].values())
# push, creep
X = {}
for m in ("Ti-2", "316L"):
    for od, tt in ((12.7, .71), (19.05, .71), (25.4, .71), (31.75, .71), (38.1, .71), (57.2, .89), (101.6, .89)): A, J, d = tube(m, od, tt); X[f"{m} {od}/{tt}"] = round(4 * M[m]["Fy"] * 1e6 / v("push_f") * J / (od / 2000) / v("push_N"), 2)
out["push_clamp_spacing_m"] = X; out["creep_mm"] = {m: round(abs(M[m]["a"] - M["6061-T6"]["a"]) * 1e-6 * v("dT") * v("run_m") * 1000, 1) for m in ("Ti-2", "316L")}
# frames at the lower strength on record
out["frames_241"] = {"doors (E-480), 61 MPa, half of 241": 61 <= 241 / 2, "soil deck hoops (E-501), 163 MPa at twice the load": 163 <= 241, "soil deck sheet (E-501), 100 MPa at twice the load": 100 <= 241}
# register v1.13
import csv
reg = list(csv.DictReader(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/mass_register/mass_register_v1_12.csv"))); num = lambda z: [float(q) for q in z.replace(" to ", "|").split("|")] if z.strip() else [0., 0.]
def tot(R, c): Z = [num(r[c]) for r in R if r["in_ESM_boundary"] == "yes" and "." not in r["line"]]; return [round(sum(z[0] for z in Z), 1), round(sum(z[-1] for z in Z), 1)]
was = {c: tot(reg, c) for c in ("moon_t", "mars_t")}; st = [7 * 45 / 1000, 7 * 65 / 1000]
NEW = {"M-41": dict(moon_t=m41, mars_t=m41), "M-22": dict(moon_t=pan["Moon"]["Ti_band_t"], mars_t=pan["Mars"]["Ti_band_t"]), "M-44": dict(moon_t=[round(stand, 2)] * 2, mars_t=[round(stand, 2)] * 2), "M-42": {c: [num(next(r for r in reg if r["line"] == "M-42")[c])[0], round(num(next(r for r in reg if r["line"] == "M-42")[c])[1] - .91 + st[1], 2)] for c in ("moon_t", "mars_t")}}
f2 = lambda z: f"{z[0]:.2f}" if z[0] == z[1] else f"{z[0]:.2f} to {z[1]:.2f}"
for r in reg:
    if r["line"] in NEW:
        for c in ("moon_t", "mars_t"): r[c] = f2(NEW[r["line"]][c])
out["register"] = dict(was=was, now={c: tot(reg, c) for c in was}, lines={k: {c: f2(z) for c, z in v_.items()} for k, v_ in NEW.items()}, stands_t=st); out["_reg"] = reg
# ---- the list
FAM = {"PTFE": "PTFE", "PTFE-glass": "PTFE-glass", "PVDF foam": "PVDF foam", "ETFE": "ETFE", "silicone": "silicone", "copper, PTFE and polyimide": "PTFE"}; res = []
for x in items.L:
    a = P[x["svc"]]["pick"] if x["svc"] else x["after"]; f = []; open_ = None
    spec = x["spec"] or {"Ti-2": items.T, "316L": items.S3, "6061-T6": "ASTM B210, drawn", "N04400": "ASTM B165", "N06230": "ASTM B626"}.get(a)
    if a in FAM and x["touch"] != "outside":
        z = fire(FAM[a])
        if x["touch"] == "buried rubber": pass
        elif z is None: open_ = "no NASA figure; must pass " + "TP-01"
        elif not z: f.append("F1 fire")
    if x["touch"] == "roots" and a in M and M[a]["bad"] > 1: f.append("F2 roots")
    if x["touch"] == "pure oxygen" and a == "Ti-2": f.append("F3 oxygen")
    if x["touch"] == "silver" and a == "Ti-2": f.append("F4 silver")
    if x["touch"] == "water" and a in ("6061-T6", "Cu"): f.append("F6 water")
    res.append(dict(id=x["id"], group=x["group"], what=x["what"], sheets=x["sheets"], was=x["before"] and [x["before"][0], x["before"][1]], now=a, spec=spec, form=x["form"], joint=x["joint"], by=x["by"], fails=f, open=open_, note=x["note"], complete=bool(a and spec and x["form"] is not None)))
    if x["before"]: q = " ".join(x["before"][2].split()); assert q in " ".join(open(x["before"][3]).read().split()), x["id"]
out["list"] = res; N = len(res)
old = {x["id"]: x["before"] for x in items.L}
changed = [r["id"] for r in res if r["was"] and not {"aluminium": r["now"][:4] in ("6061", "5052", "2195", "AA-8", "6101"), "stainless steel": r["now"] == "316L", "polyethylene": r["now"] == "PE", "steel": r["now"] in ("316L", "304L")}.get(r["was"][0], True)]
out["counts"] = dict(kinds=N, no_material_before=sum(r["was"] is None for r in res), material_but_no_grade=sum(bool(r["was"] and not r["was"][1]) for r in res), grade_before=sum(bool(r["was"] and r["was"][1]) for r in res), complete_after=sum(r["complete"] for r in res), ours=sum(r["by"] == "ours" for r in res), maker=sum(r["by"] == "maker" for r in res), open_after=[r["id"] for r in res if r["open"]], fails=[r["id"] for r in res if r["fails"]], metal_changed=changed)
# ---- controls
alr = {r: round(al_room(r), 1) for r in ("G1", "G2", "G3", "G4")}; roots, ox = SV["NS"], SV["OXL"]
C = dict(C1_kg=alr, C1=any(abs(x / 286 - 1) <= .02 for x in alr.values()), C2=not gates("Ti-2", SV["WW"]) and not gates("Ti-2", SV["CW"]) and not gates("316L", SV["W"]), decoy_copper=bool(gates("Cu", roots)), decoy_ti_oxygen=bool(gates("Ti-2", ox)), decoy_pvdf=fire("PVDF pipe") is False, decoy_pe=fire("PE") is False)
C["all_pass"] = all(x for k, x in C.items() if k != "C1_kg"); out["controls"] = C; out["plastic_limits_pct"] = {k: moc(k) for k in PL}
out["rules"] = dict(R1=out["counts"]["complete_after"] == N, R2=not out["counts"]["fails"], R3=A2["all"] and same and all(x["pick"] for x in P.values()) and all(out["frames_241"].values()), P1=all(P[k]["pick"] == "Ti-2" for k in ("NS", "CD", "WW", "CW")), P2=ns < I["old"]["NS_Al_kg"], P3=I["old"]["M41"][0] <= m41[0] and m41[1] <= I["old"]["M41"][1], P4=all(x["Ti_t"] < x["PE_t"] for x in pan.values()))
reg = out.pop("_reg"); w_ = csv.DictWriter(open(HERE + "/register_numbers.csv", "w"), reg[0].keys()); w_.writeheader(); w_.writerows(reg); json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps({k: out[k] for k in ("controls", "rules", "counts", "mass", "panels", "trays", "foam", "gutters", "drips", "push_clamp_spacing_m", "creep_mm", "register")}, indent=0))
for k, x in P.items(): print(k, x["pick"], "| lightest", x["lightest"], x["kg"], "kg", x["m"], "m", x["walls"], x["least"], "|", {m: (c["kg"], c["fails"]) for m, c in x["choices"].items() if m in ("Ti-2", "316L", "6061-T6")})
