"""E-470 EXPLORATORY (post hoc, written after C1 showed 4 of 5 sampled reruns failing): scan class-A scripts for
dependencies the frozen scan could not see. Not part of the preregistered result. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, sys, os, glob
r = json.load(open("results_E470.json"))
REPO = "/home/claude/feedingpotentialfutures"
local_mods = {os.path.splitext(os.path.basename(p))[0] for p in glob.glob(f"{REPO}/question-ledger/projects/mars-to-table/evidence/E*/*.py") + glob.glob(f"{REPO}/evidence/E*/*.py")}
std = set(sys.stdlib_module_names) | {"numpy", "scipy", "pandas", "pypdf", "PIL", "markdown", "matplotlib", "openpyxl", "cairo", "cairocffi"}
flags = {}
for e in r["A_list"]:
    f = "E" + e.split("-")[1]; pys = glob.glob(f"{REPO}/question-ledger/projects/mars-to-table/evidence/{f}/*.py") + glob.glob(f"{REPO}/evidence/{f}/*.py")
    why = set()
    for p in pys:
        s = open(p, encoding="utf-8", errors="replace").read()
        for m in re.findall(r"^\s*(?:from|import)\s+([A-Za-z_][\w]*)", s, flags=re.M):
            if m not in std and m not in local_mods: why.add(f"module {m}")
        if ".jar" in s: why.add("java build (.jar)")
        if "LEDGER_KEYS" in s or "packet_keys" in s: why.add("review keys")
        if re.search(r"subprocess\.(run|call|Popen|check_output)", s): why.add("calls an outside program")
    if why: flags[e] = sorted(why)
kinds = {}
for w in flags.values():
    for k in w: kinds[k.split(" ")[0] if k.startswith("module") else k] = kinds.get(k.split(" ")[0] if k.startswith("module") else k, 0) + 1
mods = {}
for w in flags.values():
    for k in w:
        if k.startswith("module"): mods[k[7:]] = mods.get(k[7:], 0) + 1
out = {"A_total": len(r["A_list"]), "A_with_hidden_dependency": len(flags), "A_clean": len(r["A_list"]) - len(flags), "kinds": kinds, "modules": mods, "flags": flags}
json.dump(out, open("explore_E470.json", "w"), indent=1); print(json.dumps({k: out[k] for k in ("A_total", "A_with_hidden_dependency", "A_clean", "kinds", "modules")}, indent=1))
