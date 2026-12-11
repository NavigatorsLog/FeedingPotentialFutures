"""E-372: control, rev5-portioned and P10-portioned galley models; e144_run and e146_rerun_v4 (path only) on each."""
import json, os, shutil, subprocess, hashlib
R = "/home/claude/m2t_research"; H = os.getcwd()
for f, h in (("E144/e144_run.py", "e260889161764261"), ("E148/e146_rerun_v4.py", "3cd4a49545b15f58"), ("E148/make_food_model_e148.py", "8f7df4950545a3f9")):
    assert hashlib.sha256(open(f"{R}/{f}", "rb").read()).hexdigest()[:16] == h, f
src = open(f"{R}/E148/make_food_model_e148.py").read()
OLD = '    R = json.load(open("/home/claude/m2t_research/E046/menu_design_rev5.json"))\n'
assert src.count(OLD) == 1
def builder(arm, menu_results):
    s = src if menu_results is None else src.replace(OLD, OLD + f'''    _IT = json.load(open("{menu_results}"))["items"]   # E-372: mean solved grams per serving over the 14-sol plan
    _acc = {{}}
    for _it in _IT:
        _a = _acc.setdefault(_it["recipe"], {{}}); [_a.setdefault(k, []).append(v) for k, v in _it["ingredients"].items()]
    for _rid, _a in _acc.items():
        if _rid in R["recipes"]: R["recipes"][_rid]["ingredients"] = {{k: sum(v) / len(v) for k, v in _a.items()}}
''')
    s = s.replace('json.dump(m, open("food_process_model_v4.json", "w"), indent=1)', f'json.dump(m, open("{H}/{arm}/model.json", "w"), indent=1)')
    os.makedirs(arm, exist_ok=True); open(f"{arm}/make_model.py", "w").write(s)
    subprocess.run(["python3", "make_model.py"], cwd=arm, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["python3", f"{R}/E144/e144_run.py", f"{H}/{arm}/model.json", f"{H}/{arm}/results_model.json"], cwd=arm, check=True, stdout=subprocess.DEVNULL)
    t = open(f"{R}/E148/e146_rerun_v4.py").read(); assert t.count('"../E148/food_process_model_v4.json"') == 1
    open(f"{R}/E146/_e372_{arm}.py", "w").write(t.replace('"../E148/food_process_model_v4.json"', f'"{H}/{arm}/model.json"'))
    subprocess.run(["python3", f"_e372_{arm}.py", f"{H}/{arm}/timing.json"], cwd=f"{R}/E146", check=True, stdout=subprocess.DEVNULL); os.remove(f"{R}/E146/_e372_{arm}.py")
builder("ctrl", None)
builder("rev5p", f"{R}/E046/E046_menu_results_rev5.json")
builder("p10p", f"{R}/E215/E046_menu_results_P10.json")
same = lambda a, b: json.dumps(json.load(open(a)), sort_keys=True) == json.dumps(json.load(open(b)), sort_keys=True)
print(json.dumps({"ctrl_model": same("ctrl/model.json", f"{R}/E148/food_process_model_v4.json"), "ctrl_results": same("ctrl/results_model.json", f"{R}/E148/results_E148_model.json"),
                  "ctrl_timing": same("ctrl/timing.json", f"{R}/E148/sens_E146_on_v4.json")}))
