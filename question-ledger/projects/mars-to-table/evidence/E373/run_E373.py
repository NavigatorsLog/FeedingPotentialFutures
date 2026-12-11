"""E-373: control and bigger-plan legs of E-193 and E-194 (scripts unchanged)."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; J = lambda p: json.load(open(p)); W = lambda p, d: json.dump(d, open(p, "w"), indent=1)
for f, h in (("E193/e193_run.py", "bb6fe9e7f5291f71"), ("E194/e194_run.py", "829c4072b5ca5ffb")): assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h
def setup(leg):
    for e in ("E193", "E194"):
        os.makedirs(f"{leg}/{e}", exist_ok=True); shutil.copy(f"{R}/{e}/{e.lower()}_run.py", f"{leg}/{e}"); shutil.copy(f"{R}/{e}/inputs_frozen.json", f"{leg}/{e}")
run = lambda leg, e: subprocess.run(["python3", f"{e.lower()}_run.py"], cwd=f"{leg}/{e}", check=True, stdout=subprocess.DEVNULL)
setup("ctrl"); run("ctrl", "E193"); run("ctrl", "E194")
setup("p10")
I = J("p10/E193/inputs_frozen.json"); I["feed_dry_kg_d"] = J(f"{R}/E372/water/E186/results_E186.json")["C1"]["total"]; I["src_feed"] = "E-373: E-372 water leg E-186 C1 total (bigger crop plan)"
o2 = J(f"{R}/E340/E049_results_P10.json")["rules"]["R2"]["totals"]["o2_kg_d"]; I["crop_o2_kg_d"] = o2; I["src_o2"] = "E-373: E-340 E049_results_P10 crop O2; C-120 crew O2"; W("p10/E193/inputs_frozen.json", I)
run("p10", "E193"); r = J("p10/E193/results_E193.json"); A = r["routes"]["A"]
I4 = J("p10/E194/inputs_frozen.json"); F = I4["from_E193"]
F.update(feed_dry=round(I["feed_dry_kg_d"], 2), C_kg_d=round(r["feed"]["C_kg_d"], 2), N_g_d=float(round(r["feed"]["N_g_d"])), K_g_d=float(round(r["feed"]["K_g_d"])), C_gas_frac=round(A["design"]["C_to_gas_frac"], 3),
         ch4_m3_d_STP={"design": round(A["design"]["ch4_m3_d_STP"], 2), "high": round(A["high"]["ch4_m3_d_STP"], 2)}, biogas_m3_h={"design": round(A["design"]["biogas_m3_h_cabin"], 3), "high": round(A["high"]["biogas_m3_h_cabin"], 3)},
         q_ext_high=round(A["high"]["q_ext_m3_h"], 1), fresh_kg_d=round(I["feed_dry_kg_d"] / (1 - I["moisture"]), 1))
I4["nutrient"]["crop_N_g_d"] = float(round(13.2 * (o2 / 14.755255955996645) * 0.025 * 1000)); I4["nutrient"]["src_cropN"] = "E-373: 13.2 kg/d (E-190) scaled by crop O2 15.5635/14.7553 (E-340), at 2.5% N [CL]"
W("p10/E194/inputs_frozen.json", I4); run("p10", "E194")
print(json.dumps({"from_E193": F, "crop_N_g_d": I4["nutrient"]["crop_N_g_d"]}))
