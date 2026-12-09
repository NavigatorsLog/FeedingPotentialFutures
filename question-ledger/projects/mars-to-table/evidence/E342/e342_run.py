"""E-342: re-total MDP-01 with E-177's commons feeder (OI-439). Uses E-150's own brk() and inputs; reruns E-151 layout C at the new main load."""
import json, os, re, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; E = f"{R}/E342"
src = open(f"{R}/E150/e150_run.py").read()
ns = {}; exec(src.split("def feeder")[0].split("I = ")[0], ns)   # imports only
I = json.load(open(f"{R}/E150/inputs_frozen.json")); ns["I"] = I
exec("def brk" + src.split("def brk")[1].split("def feeder")[0], ns); brk = ns["brk"]
def retotal(e150, c1_new):
    old = e150["MDP01"]["kW"]; c1_old = e150["converters_kW"]["C1"]
    tot = old - c1_old + c1_new; Im = tot * 1000 / I["V_min"]
    try: b, need = brk(Im)
    except StopIteration: b, need = "no standard rating fits", I["cont_factor"] * Im / I["k_breaker"]
    return dict(kW=round(tot, 1), A=round(Im), main_breaker_A=b, need_A=round(need), c1_used=round(c1_new, 2), c1_E150=c1_old, E150_kW=old)
out = {}
for plan, f150, f177 in (("P10", f"{R}/E340/results_E150_P10_al.json", f"{R}/E340/results_E177_P10.json"), ("P9", f"{R}/E150/sens_al160.json", f"{R}/E177/results_E177.json")):
    e150 = json.load(open(f150)); c177 = json.load(open(f177))["R2"]["E-C1-01"]["kW"]
    c1 = retotal(e150, e150["converters_kW"]["C1"])
    out[plan] = dict(retotal=retotal(e150, c177), C1_identity=(c1["kW"], c1["A"], c1["main_breaker_A"]) == (e150["MDP01"]["kW"], e150["MDP01"]["A"], e150["MDP01"]["main_breaker_A"]),
                     D1_decoy_breaker=retotal(e150, c177 + 400)["main_breaker_A"])
# E-151 layout C main cable at the new load (bigger plan)
def e151(main_kW, tag):
    w = f"/tmp/e342_{tag}"; shutil.rmtree(w, ignore_errors=True); os.makedirs(f"{w}/E151/asdrawn")
    shutil.copy(f"{R}/E151/asdrawn/e151_run.py", f"{w}/E151/asdrawn/")
    Ip = json.load(open(f"{R}/E340/e151_inputs_P10.json")); Ip["main_kW"] = main_kW
    json.dump(Ip, open(f"{w}/E151/asdrawn/inputs_frozen.json", "w"), indent=1)
    r = subprocess.run(["python3", "e151_run.py", "o.json"], cwd=f"{w}/E151/asdrawn", capture_output=True, text=True); assert r.returncode == 0, r.stderr[-500:]
    o = json.load(open(f"{w}/E151/asdrawn/o.json")); shutil.rmtree(w); return o, Ip
o_ctl, _ = e151(json.load(open(f"{R}/E340/e151_inputs_P10.json"))["main_kW"], "ctl")
out["C2_e151_reproduces"] = o_ctl == json.load(open(f"{R}/E340/asdrawn_C_P10.json"))
o_new, Ip = e151(out["P10"]["retotal"]["kW"], "new")
json.dump(Ip, open(f"{E}/e151_inputs_P10_E342.json", "w"), indent=1); json.dump(o_new, open(f"{E}/asdrawn_C_P10_E342.json", "w"), indent=1)
a = o_ctl["options"]["C_as_drawn"]; b = o_new["options"]["C_as_drawn"]
out["main_run_before"] = a["runs"]["main PWR-HAB to MDP-01"]; out["main_run_after"] = b["runs"]["main PWR-HAB to MDP-01"]
out["other_runs_changed"] = [k for k in b["runs"] if k != "main PWR-HAB to MDP-01" and a["runs"][k] != b["runs"][k]]
out["R1_after"] = b["R1"]; out["R2_after"] = b["R2"]["pass_"]; out["R4_kg_before_after"] = (a["R4_kg"], b["R4_kg"])
out["PASS_controls"] = out["P10"]["C1_identity"] and out["P9"]["C1_identity"] and out["C2_e151_reproduces"] and out["P10"]["D1_decoy_breaker"] != out["P10"]["retotal"]["main_breaker_A"]
json.dump(out, open(f"{E}/results_E342.json", "w"), indent=1)
print(json.dumps(out, indent=1))
