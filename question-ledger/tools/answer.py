"""Record answers. Input: a JSONL batch, one answer per line:
 {"qid","answer","basis","evidence":[...],"facts":[...],"maturity","codes":[...],"stage","fix","reopen_if"}
The tool stamps release, date, answerer, and the hash of every cited evidence item and fact,
so a later change to that evidence marks the answer STALE. Earlier answers are kept in history.
Usage: python3 tools/answer.py projects/mars-to-table batch.jsonl [--answered-by NAME]"""
import json, sys, os, datetime, importlib.util
P, B = sys.argv[1], sys.argv[2]
who = sys.argv[sys.argv.index("--answered-by") + 1] if "--answered-by" in sys.argv else "Claude (answering)"
sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", os.path.join(os.path.dirname(__file__), "check_ledger.py"))
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
n = 0
for line in open(B, encoding="utf-8"):
    if not line.strip(): continue
    a = json.loads(line)
    a.update({"release": cl.rel, "answered_by": who, "date": datetime.date.today().isoformat()})
    a["evidence_hashes"] = {r: cl.ev_hash(r) for r in a.get("evidence", []) if not any(r.startswith(p) for p in cl.cfg.get("living_prefixes", []))}
    a["fact_values"] = {f: cl.FV[f][1] for f in a.get("facts", []) if f in cl.FV}
    f = f"{P}/answers/{a['qid']}.json"
    d = json.load(open(f)) if os.path.exists(f) else {"qid": a["qid"], "history": []}
    d["history"] = [h for h in d["history"] if h.get("release") != cl.rel] + [a]
    json.dump(d, open(f, "w"), indent=1, ensure_ascii=False); n += 1
print("recorded", n, "answers for", cl.rel)
