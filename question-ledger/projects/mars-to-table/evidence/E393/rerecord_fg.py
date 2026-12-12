"""E-393: re-record answers whose cited records changed in Rev FG (D-001 revision table; D-003 hold register now shows HOLD 84 resolved)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFG-E-393"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if", "follow_up")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
D001 = "D-001's revision table now lists Rev FG"
WHY = {"Q-0023": D001, "Q-1855": D001, "Q-0056": D001 + "; the answer names no revision letter",
       "Q-0296": "D-003's hold register now shows HOLD 84 (Earth standby generator) resolved by DR-128; the register still carries the unresolved holds with the release"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
open("/home/claude/m2t_research/E393/rerecord_FG.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
