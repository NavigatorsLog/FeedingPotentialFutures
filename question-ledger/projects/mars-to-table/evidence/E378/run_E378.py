"""E-378: E-073 and E-071 on the current room's longest escape route."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; J = lambda p: json.load(open(p))
assert hashlib.sha256(open(f"{R}/E073/e073_escape_gas.py", "rb").read()).hexdigest()[:16] == "366e5770e8d8e794"
route = round(J(f"{R}/E376/G/E068/e068_egress_out.json")["longest_conservative_min_of_shortest"], 1)
for leg, rt in (("ctrl", 24.0), ("new", route)):
    shutil.rmtree(leg, ignore_errors=True); os.makedirs(f"{leg}/E073")
    s = open(f"{R}/E073/e073_escape_gas.py").read(); old = "V, ROUTE, RATED_FLOW, ATM = 80.0, 24.0, 40.0, 101.325"; assert s.count(old) == 1
    open(f"{leg}/E073/e073_escape_gas.py", "w").write(s.replace(old, f"V, ROUTE, RATED_FLOW, ATM = 80.0, {rt}, 40.0, 101.325"))
    subprocess.run(["python3", "e073_escape_gas.py"], cwd=f"{leg}/E073", check=True, stdout=subprocess.DEVNULL)
    shutil.copytree(f"{R}/E376/G", f"{leg}/sb"); I = J(f"{leg}/sb/E071/sources_e071.json"); assert I["route_min"]["value"] == 24.0
    I["route_min"]["value"] = rt; json.dump(I, open(f"{leg}/sb/E071/sources_e071.json", "w"), indent=1)
    subprocess.run(["python3", "e071_safety.py", "e071_safety_out.json"], cwd=f"{leg}/sb/E071", check=True, stdout=subprocess.DEVNULL)
same = lambda a, b: json.dumps(J(a), sort_keys=True) == json.dumps(J(b), sort_keys=True)
print(json.dumps({"route": route, "ctrl_E073": same("ctrl/E073/e073_escape_gas_out.json", f"{R}/E073/e073_escape_gas_out.json"), "ctrl_E071": same("ctrl/sb/E071/e071_safety_out.json", f"{R}/E376/G/E071/e071_safety_out.json"),
                  "hash_new_E073": hashlib.sha256(open("new/E073/e073_escape_gas.py", "rb").read()).hexdigest()[:16]}))
