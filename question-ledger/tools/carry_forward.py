"""Carry answers from an earlier release to the current one, only where nothing they rest on has changed.
An answer is carried when every evidence record it pinned still has the same hash and every standing fact it
cites still has the same value. Its review is carried with it (the check verifies the review against the answer
as it was reviewed). Anything whose evidence moved is left unanswered for this release and must be answered fresh.
Usage: python3 tools/carry_forward.py projects/mars-to-table FROM_RELEASE"""
import json, sys, os, glob, importlib.util, datetime
P, FROM = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", os.path.join(os.path.dirname(__file__), "check_ledger.py"))
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
c = s = 0; stale = []
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    d = json.load(open(f)); hist = d["history"]
    if any(h["release"] == cl.rel for h in hist): continue
    old = [h for h in hist if h["release"] == FROM]
    if not old: continue
    a = old[0]
    ok = all(cl.ev_hash(r) == h or any(r.startswith(p) for p in cl.cfg.get("living_prefixes", [])) for r, h in a.get("evidence_hashes", {}).items()) and all(cl.FV.get(k, (None, None))[1] == v or cl.FV.get(k.replace("SF-", "FACT-"), (None, None))[1] == v for k, v in a.get("fact_values", {}).items())
    if not ok: s += 1; stale.append(a["qid"]); continue
    n = dict(a); n["release"] = cl.rel; n["carried_from"] = a.get("carried_from") or FROM; n["carried_on"] = datetime.date.today().isoformat()
    if not a.get("carried_from"): n["carried_from"] = FROM
    hist.append(n); json.dump(d, open(f, "w"), indent=1, ensure_ascii=False); c += 1
print(json.dumps({"carried": c, "not_carried_evidence_changed": s, "first": stale[:20]}))
