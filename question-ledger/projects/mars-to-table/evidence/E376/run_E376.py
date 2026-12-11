"""E-376: control and current-room legs of six older scripts (unchanged); only sizing_e059.json differs between legs."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"
HASH = {"E060/e060_checks.py": "58f938d5491890a3", "E061/e061_options.py": "40bcc31321338375", "E062/e062_calc.py": "c3eb31f78e657b1e",
        "E068/e068_egress.py": "2cc65c5c5619e086", "E068/e068_freeze.py": "a3a87cf074506fc9", "E071/e071_safety.py": "e7bd9a34ec739cf7"}
for f, h in HASH.items(): assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h, f
FILES = ["E048/E048_results.json", "E049/E049_results.json", "E057/limits_e057.json", "E058/peaks_e058.json", "E062/peaks_e058.json", "E068/sources_e068.json", "E068/e064_out.json",
         "E071/sources_e071.json"] + list(HASH)
SIZ = ["E059/sizing_e059.json", "E062/sizing_e059.json", "E068/sizing_e059.json", "E071/sizing_e059.json"]
RUNS = [("E060", ["e060_checks.py", "e060_out.json"]), ("E061", ["e061_options.py", "e061_out.json"]), ("E062", ["e062_calc.py", "e062_out.json"]),
        ("E068", ["e068_egress.py", "e068_egress_out.json"]), ("E068", ["e068_freeze.py", "e068_freeze_out.json"]), ("E071", ["e071_safety.py", "e071_safety_out.json"])]
def leg(name, sizing):
    shutil.rmtree(name, ignore_errors=True)
    for f in FILES: os.makedirs(os.path.dirname(f"{name}/{f}"), exist_ok=True); shutil.copy(f"{R}/{f}", f"{name}/{f}")
    for f in SIZ: os.makedirs(os.path.dirname(f"{name}/{f}"), exist_ok=True); shutil.copy(sizing, f"{name}/{f}")
    for d, args in RUNS:
        r = subprocess.run(["python3"] + args, cwd=f"{name}/{d}", capture_output=True, text=True)
        if r.returncode: print(name, d, args[0], "ERR", r.stderr[-300:])
leg("ctrl", f"{R}/E059/sizing_e059.json"); leg("G", f"{R}/E071/sizing_dr88.json")
same = lambda a, b: os.path.exists(a) and json.dumps(json.load(open(a)), sort_keys=True) == json.dumps(json.load(open(b)), sort_keys=True)
print(json.dumps({f"{d}/{a[1]}": same(f"ctrl/{d}/{a[1]}", f"{R}/{d}/{a[1]}") for d, a in RUNS}))
