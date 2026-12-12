"""E-395: re-record answers whose cited records changed in Rev FI (D-001 revision table; D-409 now names the standby chiller)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFI-E-395"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if", "follow_up")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
D001 = "D-001's revision table now lists Rev FI"
WHY = {"Q-0023": D001, "Q-1855": D001, "Q-0056": D001 + "; the answer names no revision letter",
       "Q-1498": "D-409 now names CH-E-01 as the standby chiller fed from the standby ac panel on D-202 (E-395), and D-202 now draws the ac-to-dc conversion (E-394); a full interface control set is still missing"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
open("/home/claude/m2t_research/E395/rerecord_FI.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
