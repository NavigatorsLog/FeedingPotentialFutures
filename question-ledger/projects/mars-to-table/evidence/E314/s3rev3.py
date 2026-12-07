"""E-314 stage 3: link labels left stale by Claude's own fix changes in s3rev.py (P215 review, one reviewer, Q-2011; Q-1481 found by Claude)."""
import json
exec(open("/home/claude/m2t_research/E314/s3rev.py").read().split("OUT = []")[0])
OUT = []
L = {"Q-2011": {"OI-344": "modular versus integrated only, so not this gap", "Q-1997": "related question: redesign trigger (fix OI-288)"},
     "Q-1481": {"Q-2089": "related question: undocumented knowledge (fix OI-295)"}}
for q, m in L.items():
    a = cur(q)
    for l in a["follow_up"]["links"]:
        if l["id"] in m: l["why"] = m[l["id"]]
    a["basis"] += " [Follow-up link labels corrected after ledger blind review P215 (one reviewer, Q-2011: an old link still called the replaced item the open item for this gap; Q-1481's sibling label found by Claude). Claude's own fix change in s3rev.py prepended the new link without relabelling the old ones; chosen by Claude [CL].]"
    OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_E314_S3rev3.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
