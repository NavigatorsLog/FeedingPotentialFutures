"""Record answers. Input: a JSONL batch, one answer per line:
 {"qid","answer","basis","evidence":[...],"facts":[...],"maturity","codes":[...],"stage","fix","reopen_if"}
The tool stamps release, date, answerer, and the hash of every cited evidence item and fact,
so a later change to that evidence marks the answer STALE. Earlier answers are kept in history.
Usage: python3 tools/answer.py projects/mars-to-table batch.jsonl [--answered-by NAME]"""
import json, sys, os, re, datetime, importlib.util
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
    if re.fullmatch(r"OI-\d+", a.get("fix") or "") and a["fix"] not in a["evidence_hashes"]:   # E-341 (OI-440): pin the fix target too, so a change to it marks the answer stale
        a["evidence_hashes"][a["fix"]] = cl.ev_hash(a["fix"])
    a["fact_values"] = {f: cl.FV[f][1] for f in a.get("facts", []) if f in cl.FV}
    f = f"{P}/answers/{a['qid']}.json"
    d = json.load(open(f)) if os.path.exists(f) else {"qid": a["qid"], "history": []}
    prev = [h for h in d["history"] if h.get("release") == cl.rel]
    if prev and prev[0].get("review"):
        p = prev[0]
        same = cl.answer_hash(p) == cl.answer_hash(a) and all(p.get("evidence_hashes", {}).get(r) == h for r, h in a["evidence_hashes"].items())
        if same: a["review"] = p["review"]              # nothing changed: the review still applies
        else: a["review_voided"] = {"date": a["date"], "why": "answer or its pinned evidence changed after review", "old_review": p["review"]}
    d["history"] = [h for h in d["history"] if h.get("release") != cl.rel] + [a]
    json.dump(d, open(f, "w"), indent=1, ensure_ascii=False); n += 1
print("recorded", n, "answers for", cl.rel)
