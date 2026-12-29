"""E-514: does the corrected package cut the supply and leave the crew asking? Usage: python3 test_pkg_E514.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, shutil
H = os.path.dirname(os.path.abspath(__file__)); W = "/tmp/e514/pkgtest"; shutil.rmtree(W, ignore_errors=True); os.makedirs(W); shutil.copytree(f"{H}/pkg", f"{W}/pkg"); shutil.copy("/home/claude/biosim_rebuild/biosim_fix10.jar", W)
shutil.copy("/home/claude/feedingpotentialfutures/evidence/E289/server.py", W); os.chdir(W); sys.path[:0] = [W, f"{W}/pkg"]
import server; from m2t_biosim import client, scenarios, biosim_runner, config
P = json.load(open("pkg/params_p10.json")); S = {s["name"]: s for s in scenarios.build(3)}; out = {}
for name in ("B0_nominal", "B2_no_water_7d"):
    srv = server.start(port=8441, log=f"{name}.log", arrival_tick=0, food_scale=0.8665)
    try:
        c = client.BioSimClient("http://127.0.0.1:8441"); xml = config.build(P, S[name]); r = biosim_runner.run(c, P, S[name], max_ticks=9 * 24, sample_every=1, modules=("Potable_Water_Store", "Mars_Water_Allowance_Store")); sim = r["simId"]
        cp = c.module(sim, "Crew_Group")["properties"]["crewPeople"]; tr = r["trace"]; al = [x["Mars_Water_Allowance_Store"] for x in tr]
        out[name] = dict(alive_day_9=sum(1 for x in cp if x["currentActivity"]["name"] != "dead"), supply_used_L=round(al[0] - al[-1], 1), label=xml[xml.index("<comment>") + 9:xml.index("</comment>")])
    finally: srv.terminate(); srv.wait()
out["PASS"] = out["B2_no_water_7d"]["alive_day_9"] == out["B0_nominal"]["alive_day_9"] == 15 and out["B2_no_water_7d"]["supply_used_L"] < .4 * out["B0_nominal"]["supply_used_L"]; json.dump(out, open(f"{H}/results_test_pkg.json", "w"), indent=1); print(json.dumps(out, indent=1))
