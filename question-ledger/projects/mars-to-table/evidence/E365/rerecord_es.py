"""E-365: re-record the 22 answers whose cited sheet records changed in Rev ES. None rests on the changed content (checked one by one)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevES-E-365"
S = json.load(open("/home/claude/m2t_research/E365/stale.json"))
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
WHAT = {"D-610": "D-610 gains an oxygen balance table (bigger crop plan, from E-217 and E-340); its requirements, set points and voting are unchanged",
        "D-500": "D-500 gains one line under its heading saying its values stay on the earlier crop plan until HOLD 158 is done (as D-005 already said)",
        "D-001": "D-001's revision table now lists Rev ES"}
out = []
for q, v in S.items():
    a = {k: x for k, x in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and x is not None}; a["qid"] = q
    a["basis"] += f" [Re-recorded for release {REL}: " + "; ".join(WHAT[c] for c in v["changed"]) + " (Rev ES); this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"
    out.append(a)
assert len(out) == 22
with open("/home/claude/m2t_research/E365/rerecord_ES.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
