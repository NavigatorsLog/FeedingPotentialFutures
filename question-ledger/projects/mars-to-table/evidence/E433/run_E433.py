"""E-433 run. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E433.json")); B = I["main_basis"]; Q = I["Q_peak_kW"]["v"]*1e3; s = 5.670374e-8
M = json.load(open("../E174/inputs_frozen.json"))
def solar(site, orient):
    if site == "moon":
        el = math.radians(M["moon"]["sun_elev_deg"]); S = M["moon"]["S"]
        return S*math.sin(el) if orient == "horizontal" else S*math.cos(el)
    m = M["mars"]; zen = math.radians(m["lat_deg"]-m["decl_deg"]); dirn = m["S_toa"]*m["tau_transmit"]*(1-m["diffuse_frac"]); dif = m["S_toa"]*m["tau_transmit"]*m["diffuse_frac"]
    return dirn*math.cos(zen)+dif if orient == "horizontal" else 0.5*dif + 0.0
def net(site, orient, alpha, T):
    o = M["orientations"][orient]; e = I["sunlit_method"]["eps_coat"]
    env = o["F_sky"]*M[site]["T_sky"]**4 + o["F_gnd"]*M[site]["T_gnd_K"]**4
    return e*s*(T**4 - env) - alpha*solar(site, orient)
ctl = net("moon","horizontal",M["alpha_clean"],290)
ref = {f"sky_{t}K": round(Q/(B["eps"]*s*(B["T_rad_K"]**4 - t**4)),1) for t in B["sky_K"]}
upper = max(ref.values())
cases = {}
for site in ("moon","mars"):
    for orient in ("horizontal","vertical"):
        al = {"clean": M["alpha_clean"], "dusty": M["alpha_dusty"][site]}
        if site == "mars": al["cleaned"] = M["alpha_cleaned_mars"]
        for k,a in al.items():
            n = net(site, orient, a, B["T_rad_K"])
            cases[f"{site}|{orient}|{k}"] = {"net_W_m2": round(n,1), "area_m2": round(Q/n,1) if n > 0 else None}
verdict = {}
for site in ("moon","mars"):
    d = cases[f"{site}|horizontal|dusty"]["area_m2"]
    if d is not None and d <= upper: verdict[site] = "PASS"
    elif site == "mars" and cases["mars|horizontal|cleaned"]["area_m2"] <= upper: verdict[site] = "PASS WITH CLEANING"
    else: verdict[site] = "FAIL"
S = I["shell"]; estar = S["flux_night_W_m2"]/(s*S["T_in_K"]**4)
gain_room = estar*s*(S["T_out_sun_K"]**4 - S["T_in_K"]**4)*S["wall_m2"]*S["sunlit_frac"]
out = {"control_moon_flat_clean_290K_W_m2": round(ctl,1), "control_pass": abs(ctl-360.7)/360.7 <= 0.01,
  "reference_area_m2": ref, "reference_upper_m2": upper, "cases": cases, "verdict": verdict,
  "shell": {"effective_emittance": round(estar,5), "sunlit_gain_kW_per_room": round(gain_room/1e3,3), "base_kW": round(gain_room*S["rooms"]/1e3,2), "share_of_peak": round(gain_room*S["rooms"]/Q,4)}}
json.dump(out, open("results_E433.json","w"), indent=1); print(json.dumps(out, indent=1))
