"""E-342 v2 (post hoc, after v1's identity control failed by 1 A on rounding): take E-150's unrounded total and commons term by executing
e150_run.py itself on the same inputs, then apply the same rule. Nothing else changes."""
import json, os, shutil, sys
R = "/home/claude/m2t_research"; E = f"{R}/E342"
sys.path.insert(0, f"{R}/E340"); import mini
def unrounded(swaps):
    F = ["E150/e150_run.py", "E150/inputs_frozen.json", "E049/E049_results.json", "E071/peaks_e058.json", "E071/e062_out.json"]
    mini.make("/tmp/e342v2", F, swaps); cwd = os.getcwd(); os.chdir("/tmp/e342v2/E150")
    ns = {"__name__": "e150"}; sys.argv = ["e150_run.py", "o.json"]
    exec(open("e150_run.py").read(), ns); os.chdir(cwd)
    res = json.load(open("/tmp/e342v2/E150/o.json")); shutil.rmtree("/tmp/e342v2"); return ns, res
out = {}
for plan, swaps, pub, f177 in (
    ("P10", {"E150/inputs_frozen.json": f"{R}/E340/inputs_al160_reconstructed.json", "E049/E049_results.json": f"{R}/E340/E049_results_P10.json", "E071/peaks_e058.json": f"{R}/E340/peaks_P10.json", "E071/e062_out.json": f"{R}/E340/e062_out_P10.json"},
     f"{R}/E340/results_E150_P10_al.json", f"{R}/E340/results_E177_P10.json"),
    ("P9", {"E150/inputs_frozen.json": f"{R}/E340/inputs_al160_reconstructed.json"}, f"{R}/E150/sens_al160.json", f"{R}/E177/results_E177.json")):
    ns, res = unrounded(swaps); I = ns["I"]; brk = ns["brk"]
    same = res == json.load(open(pub))
    def rt(c1_new):
        tot = ns["tot"] - ns["c1"] + c1_new; Im = tot * 1000 / I["V_min"]
        try: b, need = brk(Im)
        except StopIteration: b, need = "no standard rating fits", I["cont_factor"] * Im / I["k_breaker"]
        return dict(kW=round(tot, 1), A=round(Im), main_breaker_A=b, need_A=round(need))
    c177 = json.load(open(f177))["R2"]["E-C1-01"]["kW"]; idn = rt(ns["c1"]); m = res["MDP01"]
    out[plan] = dict(e150_rerun_matches_published=same, c1_unrounded=ns["c1"], tot_unrounded=ns["tot"], retotal=rt(c177),
                     C1_identity=(idn["kW"], idn["A"], idn["main_breaker_A"]) == (m["kW"], m["A"], m["main_breaker_A"]), D1_decoy=rt(c177 + 400)["main_breaker_A"])
out["PASS_controls"] = all(out[p]["C1_identity"] and out[p]["e150_rerun_matches_published"] and out[p]["D1_decoy"] == "no standard rating fits" for p in ("P10", "P9"))
json.dump(out, open(f"{E}/results_E342_v2.json", "w"), indent=1); print(json.dumps(out, indent=1))
