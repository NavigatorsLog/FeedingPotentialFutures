"""E-369: run E-132 (+A1), E-134, E-141, E-143 (+variants) unchanged in a sandbox. Usage: run_sandbox.py NAME P10|ORIG"""
import json, os, shutil, subprocess, sys
R = "/home/claude/m2t_research"; name, mode = sys.argv[1:3]; sb = os.path.abspath(name); shutil.rmtree(sb, ignore_errors=True)
def put(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(src, dst)
put(f"{R}/E340/E049_results_P10.json" if mode == "P10" else f"{R}/E049/E049_results.json", f"{sb}/E049/E049_results.json")
put(f"{R}/E071/sizing_dr88.json" if mode == "P10" else f"{R}/E071/sizing_dr46.json", f"{sb}/E071/sizing_dr46.json")
put(f"{R}/E084/inputs_frozen.json", f"{sb}/E084/inputs_frozen.json"); put(f"{R}/E128/run_D46/E084_results.json", f"{sb}/E128/run_D46/E084_results.json")
for e, files in {"E132": ["e132_run.py", "e132_a1.py", "research_notes_E132.md", "E132_preregistration.md"], "E134": ["e134_run.py", "inputs_frozen.json"], "E141": ["e141_run.py", "inputs_frozen.json"], "E143": ["e143_run.py", "e143_variants.py", "inputs_frozen.json"]}.items():
    for f in files:
        if os.path.exists(f"{R}/{e}/{f}"): put(f"{R}/{e}/{f}", f"{sb}/{e}/{f}")
for e, cmds in (("E132", ["e132_run.py", "e132_a1.py"]), ("E134", ["e134_run.py"]), ("E141", ["e141_run.py"]), ("E143", ["e143_run.py", "e143_variants.py"])):
    for c in cmds:
        p = subprocess.run(["python3", c], cwd=f"{sb}/{e}", capture_output=True, text=True)
        if p.returncode: print(e, c, "FAILED", p.stderr[-400:]); sys.exit(1)
print("ran", name, mode)
