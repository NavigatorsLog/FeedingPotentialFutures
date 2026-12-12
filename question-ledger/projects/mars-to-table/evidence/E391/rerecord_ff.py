"""E-391: re-record answers whose cited D-001 revision table changed in Rev FF."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFF-E-391"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
D001 = "D-001's revision table now lists Rev FF"
D201 = "D-201's survival load row now prints the itemized Moon range, 35 to 43 kW (E-386), in place of 32 to 43 kW (C-253); the Earth twin sheet D-202 reads 'not itemized' (OI-523)"
WHY = {"Q-0023": D001, "Q-1855": D001, "Q-0056": D001 + "; the answer names no revision letter"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
open("/home/claude/m2t_research/E391/rerecord_FF.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
