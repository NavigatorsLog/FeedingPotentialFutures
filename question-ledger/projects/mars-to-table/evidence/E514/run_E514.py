"""E-514: BioSim water cuts at the demand (as the scenario runner writes it) and at the supply. Usage: python3 run_E514.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, shutil, subprocess, sys, re, hashlib
EV = "/home/claude/feedingpotentialfutures/evidence"; HERE = os.path.dirname(os.path.abspath(__file__)); W = "/tmp/e514"; JAR = "/home/claude/biosim_rebuild/biosim_fix10.jar"
CUT = '''        md_h = t - arr
        if md_h in (480, CUT_END) and CUT_ARM != "N":
            v = 0.0 if md_h == 480 else 1.0
            if CUT_ARM == "A":
                c.set_consumer(sim, "Greenhouse_BiomassPS", "potableWater", [P["transp_kg_d"] / 24 * v], ["Potable_Water_Store"]); c.set_consumer(sim, "Crew_Group", "potableWater", [3 * P["crew"] * v], ["Potable_Water_Store"])
            if CUT_ARM in "BC": c.set_consumer(sim, "Mars_Water_Makeup", "potableWater", [2.4917 * v], ["Mars_Water_Allowance_Store"])
            if CUT_ARM == "C": c.set_consumer(sim, "Greenhouse_BiomassPS", "greyWater", [P["transp_kg_d"] / 24 * v], ["Grey_Water_Store"])
        if t >= arr:
            fl = lambda mod, typ: sum(sum(d["rates"]["actualFlowRates"]) for d in c.module(sim, mod).get("consumers", []) if d["type"] == typ and isinstance(d["rates"]["actualFlowRates"], list))
            cp = c.module(sim, "Crew_Group")["properties"]["crewPeople"]
            hourly.append(dict(h=md_h, crop_grey=fl("Greenhouse_BiomassPS", "GreyWater"), crop_pot=fl("Greenhouse_BiomassPS", "PotableWater"), crew_pot=fl("Crew_Group", "PotableWater"), makeup=fl("Mars_Water_Makeup", "PotableWater"), alive=sum(1 for x in cp if x["currentActivity"]["name"] != "dead"),
                               thirsty=sum(1 for x in cp if x.get("thirsty")), potable=c.module(sim, "Potable_Water_Store")["properties"]["currentLevel"], grey=c.module(sim, "Grey_Water_Store")["properties"]["currentLevel"]))
'''
def prep(arm):
    d = f"{W}/{arm}"; shutil.rmtree(d, ignore_errors=True); shutil.copytree(f"{EV}/E289", d); shutil.copy(JAR, d)
    src = open(f"{d}/run_e289.py").read()
    for ref in set(re.findall(r"\.\./(E\d{3})/", src)):
        if not os.path.exists(f"{W}/{ref}"): shutil.copytree(f"{EV}/{ref}", f"{W}/{ref}")
    s = src.replace('"run_e289.py",)', '"run_e289.py", "biosim_fix10.jar")').replace("MISSION_D = 513.75\n", f"MISSION_D = 120.0\nCUT_ARM = {arm!r}; CUT_END = {480 + (2160 if arm == 'B' else 168)}; hourly = []\n")
    a = "    for t in range(hours):\n"; assert s.count(a) == 1; s = s.replace(a, a + CUT)
    b = '    json.dump(r, open(f"run_{label}.json", "w"), default=str)'; assert s.count(b) == 1; s = s.replace(b, b + '; json.dump(hourly, open(f"hourly_{label}.json", "w"))')
    open(f"{d}/run_e289.py", "w").write(s); return d
if __name__ == "__main__":
    os.makedirs(W, exist_ok=True); jobs = [(a, r) for r in (1, 2) for a in "NABC"]; ds = {a: prep(a) for a in "NABC"}
    for k in range(0, len(jobs), 2):
        ps = [subprocess.Popen([sys.executable, "run_e289.py", "worker", f"{a}_r{r}", "pkg/params_p10.json", "132.0", str(8401 + j), "WE", sys.argv[1] if len(sys.argv) > 1 else "0.8665"], cwd=ds[a], stdout=open(f"{W}/{a}_r{r}.out", "w"), stderr=subprocess.STDOUT) for j, (a, r) in enumerate(jobs[k:k + 2])]
        for p in ps: p.wait()
        print(jobs[k:k + 2], [p.returncode for p in ps], flush=True)
