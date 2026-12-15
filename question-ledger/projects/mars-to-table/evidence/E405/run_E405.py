"""E-405 growth-room crew limit from inspired O2 in the dark. Usage: python3 run_E405.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys
I = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs_E405.json")))
A = I["atmos"]; P = A["P_kPa"] * 1e3; n = P / (8.314 * A["T_K"]); Pm = P / 133.322; X127 = A["floor_mmHg"] / (Pm - A["water_vapour_mmHg"])
def sim(V, Q, S, x0, xh, hours, dt=1.0):
    x = x0; xmin = x; t = 0.0
    while t < hours * 3600:
        x += (Q * n * (xh - x) - S) / (V * n) / 3600 * dt; t += dt; xmin = min(xmin, x)
    return (Pm - A["water_vapour_mmHg"]) * xmin
# control: E-301 design case
c = I["control_E301"]; cn = c["people"] * I["crew_O2_mol_h"]["value"] + c["mush_mol_h"]
x0 = c["xh"] - (2 * I["crew_O2_mol_h"]["value"] + c["mush_mol_h"]) / (c["Q"] * n)
ctl = sim(c["V"], c["Q"], cn, x0, c["xh"], c["meal_min"] / 60)
CR = I["crop"]
def dark_mol_h(g, f, scale):
    A_ = CR["crop_areas"][g]; w = {k: A_[k] * CR["edible_dry_g_m2_d"][k] for k in A_}; tw = sum(w.values()); tot = 0.0
    for k in A_:
        Lc = CR["photoperiod_by_crop"][k]; d = CR["crop_o2_kg_d"][g] * w[k] / tw; p = d / (Lc - (24 - Lc) * f); tot += f * p
    return tot * scale * 1000 / 32.0
def nmax(g, f=CR["f_dark"], sc=1.0, wf=I["crew_O2_mol_h"]["work_factor"], x0=I["room_start"]["conservative"], Q=None):
    Q = Q or I["exchange_m3_h"][g]; V = I["room_volume_m3"]["value"]; xh = I["habitat_O2_bottom"]["value"]
    s_area = I["area_scale"]["P10_lit_m2"][g] / I["area_scale"]["P9_m2"][g]
    Sc = dark_mol_h(g, f, s_area * sc); k = -1
    for N in range(0, 16):
        if sim(V, Q, Sc + N * I["crew_O2_mol_h"]["value"] * wf, x0, xh, I["dark_h"]["value"], dt=5.0) >= A["floor_mmHg"]: k = N
        else: break
    empty = sim(V, Q, Sc, x0, xh, I["dark_h"]["value"], dt=5.0)
    return dict(N_max=k, empty_room_min_mmHg=round(empty, 2), crop_dark_mol_h=round(Sc, 2))
G = ["G1", "G2", "G3", "G4"]
R = {"X127_pct": round(X127 * 100, 3), "control": dict(mmHg=round(ctl, 2), target=c["target_mmHg"], PASS=abs(ctl - c["target_mmHg"]) <= 0.02)}
R["design"] = {g: nmax(g) for g in G}
R["nominal_start"] = {g: nmax(g, x0=I["room_start"]["nominal"]) for g in G}
R["sens"] = {}
for g in G:
    R["sens"][g] = {f"f{f}": nmax(g, f=f)["N_max"] for f in CR["f_sens"]}
    R["sens"][g].update({f"scale{s}": nmax(g, sc=s)["N_max"] for s in I["area_scale"]["band"]})
    R["sens"][g].update({f"work{w}": nmax(g, wf=w)["N_max"] for w in I["crew_O2_mol_h"]["work_sens"]})
    R["sens"][g]["half_exchange"] = nmax(g, Q=I["exchange_half_m3_h"][g])["N_max"]
lim = min(R["design"][g]["N_max"] for g in G)
R["rule"] = dict(limit_from_O2=lim, shelter_cap=I["shelter_cap"]["value"], limit=min(lim, I["shelter_cap"]["value"]) if lim >= 0 else "none safe (empty room below floor)")
R["decoy_monotonic"] = all(R["sens"][g]["half_exchange"] <= R["design"][g]["N_max"] for g in G)
json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R, indent=1))
