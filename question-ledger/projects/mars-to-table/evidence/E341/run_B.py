"""E-341 Part B tests on two scratch copies: /tmp/sc341 (old tools, no pins) and /tmp/sc341b (new tools, backfilled pins).
B4: the backfill alone leaves the check result unchanged. B2: editing an untouched item (OI-01) flags nothing.
B1: editing OI-295's status flags its 136 fix-only answers in the new copy only; the old copy flags only answers citing it as evidence.
B3: carry-forward to a test release does not carry answers whose fix target changed (new copy) but does carry them (old copy)."""
import json, subprocess, os, shutil
T = json.load(open("/home/claude/m2t_research/E341/B_targets.json"))
def check(root):
    s = subprocess.run(["python3", "tools/check_ledger.py", "projects/mars-to-table"], cwd=f"{root}/question-ledger", capture_output=True, text=True).stdout
    d = json.loads(s[s.index("{"):])
    return d
def stale_set(root):
    # every answer failing L7 in the current release, recomputed from the module so the full list (not only "first") is known
    code = ("import json,sys,io,contextlib,importlib.util;sys.argv=['x','projects/mars-to-table'];"
            "spec=importlib.util.spec_from_file_location('cl','tools/check_ledger.py');cl=importlib.util.module_from_spec(spec);"
            "f=io.StringIO();\nwith contextlib.redirect_stdout(f): spec.loader.exec_module(cl)\n"
            "import glob;out=[]\nfor p in glob.glob('projects/mars-to-table/answers/*.json'):\n"
            " d=json.load(open(p));h=[x for x in d['history'] if x.get('release')==cl.rel]\n"
            " if h and any(cl.ev_hash(r)!=v for r,v in h[0].get('evidence_hashes',{}).items() if not any(r.startswith(q) for q in cl.cfg.get('living_prefixes',[]))): out.append(d['qid'])\n"
            "print(json.dumps(sorted(out)))")
    return json.loads(subprocess.run(["python3", "-c", code], cwd=f"{root}/question-ledger", capture_output=True, text=True).stdout)
def edit(root, oi, tag):
    p = f"{root}/site/assets/data/catalog.json"; c = json.load(open(p))
    for r in c["OpenItems"]["rows"]:
        if r[0] == oi: r[3] = r[3] + tag
    json.dump(c, open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run(["python3", "tools/build_evidence_index.py", "projects/mars-to-table"], cwd=f"{root}/question-ledger", capture_output=True)
R = {}
for name, root in (("old", "/tmp/sc341"), ("new", "/tmp/sc341b")):
    shutil.copy(f"{root}/site/assets/data/catalog.json", f"/tmp/cat_{name}.json")
    subprocess.run(["python3", "tools/build_evidence_index.py", "projects/mars-to-table"], cwd=f"{root}/question-ledger", capture_output=True)
    base = stale_set(root); R[f"{name}_base_stale"] = base; R[f"{name}_base_check"] = {k: check(root)[k] for k in ("failing", "by_answer", "verdict")}
    edit(root, T["B2_decoy"], " [E-341 B2 decoy edit]"); R[f"{name}_B2_new_stale"] = sorted(set(stale_set(root)) - set(base))
    shutil.copy(f"/tmp/cat_{name}.json", f"{root}/site/assets/data/catalog.json")
    edit(root, T["B1_target"], " [E-341 B1 test edit]"); R[f"{name}_B1_new_stale"] = sorted(set(stale_set(root)) - set(base))
    # B3: carry forward to a test release
    rf = f"{root}/site/release.json"; rel = json.load(open(rf)); old_rel = rel["release"]; rel["release"] = "TEST-E341"; json.dump(rel, open(rf, "w"))
    s = subprocess.run(["python3", "tools/carry_forward.py", "projects/mars-to-table", old_rel], cwd=f"{root}/question-ledger", capture_output=True, text=True).stdout
    cf = json.loads(s.strip().splitlines()[-1]); R[f"{name}_B3_carry"] = {k: cf[k] for k in ("carried", "not_carried_evidence_changed")}
    import glob
    carried_b1 = []
    for q in T["B1_fix_only"]:
        d = json.load(open(f"{root}/question-ledger/projects/mars-to-table/answers/{q}.json"))
        if any(h.get("release") == "TEST-E341" for h in d["history"]): carried_b1.append(q)
    R[f"{name}_B3_B1answers_carried"] = len(carried_b1)
exp = sorted(T["B1_fix_only"] + T["B1_cited_as_evidence"])
R["verdicts"] = {
    "B4_backfill_no_change": R["old_base_check"] == R["new_base_check"] and R["old_base_stale"] == R["new_base_stale"],
    "B2_decoy_flags_nothing": R["old_B2_new_stale"] == [] and R["new_B2_new_stale"] == [],
    "B1_new_flags_exactly_fix_only_plus_cited": R["new_B1_new_stale"] == exp,
    "B1_old_flags_only_cited": R["old_B1_new_stale"] == sorted(T["B1_cited_as_evidence"]),
    "B3_new_does_not_carry_changed_fix": R["new_B3_B1answers_carried"] == 0,
    "B3_old_carried_them": R["old_B3_B1answers_carried"] == len(T["B1_fix_only"])}
R["PASS"] = all(R["verdicts"].values())
json.dump(R, open("/home/claude/m2t_research/E341/B_results_E341.json", "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if "stale" not in k or len(json.dumps(v)) < 200}, indent=1)[:3000])
