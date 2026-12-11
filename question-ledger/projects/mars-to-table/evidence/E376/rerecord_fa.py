"""E-376: re-record 4 answers whose cited sheets changed only in values they do not rest on (Rev FA)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevFA-E-376"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
out = []
for q, why in [("Q-0023", "D-001's revision table now lists Rev FA"), ("Q-1855", "D-001's revision table now lists Rev FA"),
               ("Q-0510", "D-400's freeze note now gives the hold times for the current room (E-376); the vessels, design case and relief valves it identifies are unchanged"),
               ("Q-1484", "D-700's egress table, longest route and refuge figures now use the current room (E-376); the alarm classes, priorities and crew actions are unchanged")]:
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
open("/home/claude/m2t_research/E376/rerecord_FA.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
