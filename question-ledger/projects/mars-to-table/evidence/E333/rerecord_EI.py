"""Re-record the two ledger answers that name Rev EH as the current drawing set (found by E-333 R6, e333_consistency.py).
Each statement was checked against the built pages (drawings.html, claims.html via fpf_e212 'current set is Rev {cur}'). Old text struck through."""
import json, copy, sys
sys.path.insert(0, "/home/claude/m2t_research/E314")
A = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
def cur(q):
    h = json.load(open(f"{A}/{q}.json"))["history"][-1]
    a = {k: copy.deepcopy(h[k]) for k in ("qid", "answer", "basis", "evidence", "facts") if k in h}
    a.setdefault("evidence", []); a.setdefault("facts", [])
    for k in ("codes", "maturity", "stage", "reopen_if", "fix", "follow_up"):
        if h.get(k) is not None: a[k] = copy.deepcopy(h[k])
    return a
NOTE = (" [Re-recorded for release 2026-12-08-RevEI-E-336 (drawings Rev EI: HOLD 162 and HOLD 163 added after blind review, "
        "D-400 cost table on the current volume, E-333 to E-336); the answer is unchanged; checked against the built pages; chosen by Claude [CL].]")
def sub(b, old, new):
    assert b.count(old) >= 1, old[:60]
    return b.replace(old, f"~~{old}~~ {new}")
L = []
a = cur("CQ-01"); b = a["basis"]
b = sub(b, "name the current drawing revision (Rev EH),", "name the current drawing revision (Rev EI),")
b = sub(b, "says the current set (Rev EH) is not yet compared", "says the current set (Rev EI) is not yet compared")
b = sub(b, "the pages and package now name Rev EH ;", "the pages and package then named Rev EH;")
a["basis"] = b + NOTE; L.append(a)
a = cur("Q-1100"); b = a["basis"]
b = b.replace("~~the current revision (Rev EG at release 2026-12-06)~~ the current revision (Rev EH at release 2026-12-08)",
              "~~the current revision (Rev EG at release 2026-12-06)~~ ~~the current revision (Rev EH at release 2026-12-08)~~ the current revision (Rev EI at release 2026-12-08)")
assert "(Rev EI at release 2026-12-08)" in b
b = sub(b, "the current revision is now Rev EH;", "the revision was then Rev EH;")
a["basis"] = b + NOTE; L.append(a)
with open("/home/claude/m2t_research/E333/rerecord_EI.jsonl", "w") as f:
    for a in L: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print(len(L), "answers written")
