"""E-314: check writer output and build the answer batch. Usage: python3 stage_check.py <batch numbers>"""
import json, sys, re, os
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
EV = json.load(open(f"{L}/evidence_index.json"))["ids"]; R = "/home/claude/feedingpotentialfutures"
import importlib.util as _iu; sys.argv, _a = [sys.argv[0], L], sys.argv
_s = _iu.spec_from_file_location("cl", "/home/claude/feedingpotentialfutures/question-ledger/tools/check_ledger.py"); cl = _iu.module_from_spec(_s); _s.loader.exec_module(cl); sys.argv = _a
FACTS = set(cl.FACTS)
# stage 2: proof tests P1..Pn (defined in site/reports/TP-V7.html) and report-page ids in reports.json also resolve
_r = json.load(open(f"{R}/site/assets/data/reports.json")); REP = {x.get("id") for x in (_r if isinstance(_r, list) else _r.get("reports", []))}; TPV7 = open(f"{R}/site/reports/TP-V7.html").read()
KINDS = {"not done yet", "blocked by another item", "cannot be done at this stage", "outside scope"}
def link_ok(i):
    return i in EV or i in FACTS or re.fullmatch(r"(C?Q)-\d{2,4}", i) and os.path.exists(f"{L}/answers/{i}.json") or os.path.exists(os.path.join(R, i)) or re.fullmatch(r"(HOLD \d+|TP-\d+|D-\d{3})", i) or i in REP or os.path.exists(f"{R}/site/reports/{i}.html") or (re.fullmatch(r"P\d{1,2}", i) and re.search(r"\b" + i + r"\b", TPV7))
for b in map(int, sys.argv[1:]):
    d = f"/tmp/e314/B{b:02d}"; items = json.load(open(f"{d}/items.json")); W = json.load(open(f"{d}/followups.json"))
    F = W["items"]; prob = []; out = []
    for it in items:
        q = it["qid"]; f = F.get(q)
        if not f: prob.append((q, "missing")); continue
        if not isinstance(f.get("why_not"), dict) or f["why_not"].get("kind") not in KINDS: prob.append((q, "why_not kind"))
        for k in ("to_yes", "recheck_when"):
            if not isinstance(f.get(k), str) or len(f[k].split()) < 3: prob.append((q, k))
        ns = f.get("next_step") or {}
        if not ns.get("action") or ns.get("costs_money") not in ("yes", "no", "unknown"): prob.append((q, "next_step"))
        bad = [l.get("id") for l in f.get("links", []) if not link_ok(str(l.get("id", "")))]
        if bad: prob.append((q, "links " + ",".join(map(str, bad))))
        h = json.load(open(f"{L}/answers/{q}.json"))["history"][-1]
        a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
        for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
            if h.get(k) is not None: a[k] = h[k]
        a["follow_up"] = {k: f[k] for k in ("why_not", "to_yes", "next_step", "links", "recheck_when") if k in f}
        out.append(a)
    json.dump({"problems": prob, "basis_errors": W.get("basis_errors", [])}, open(f"{d}/check.json", "w"), indent=1, ensure_ascii=False)
    open(f"{L}/batches/b_E314_B{b:02d}.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
    print(f"B{b:02d}: {len(out)} written, {len(prob)} problems, {len(W.get('basis_errors', []))} basis errors flagged", prob[:5])
