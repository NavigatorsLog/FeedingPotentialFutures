"""E-363: re-record the 25 answers whose cited sheet or hold records changed in Rev ER. None quotes the changed text (checked one by one)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevER-E-363"
S = json.load(open("/home/claude/m2t_research/E363/stale_25.json"))
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
WHAT = {"D-100": "D-100's light-schedule note now labels 0.036 kg/h as the peak O2 to remove, net of crew use and residue oxidation, and gives the light start times as 06:00 and 18:00",
        "D-310": "D-310's oxygen note now gives the bigger-plan crop O2 (15.56 kg/d) in place of the earlier-plan 14.76",
        "D-001": "D-001's revision table now lists Rev ER",
        "D-005": "D-005's register now lists D-300 against HOLD 154",
        "HOLD 36": "D-300's water schedule title, which cites HOLD 36, now also marks the schedule as earlier plan (HOLD 154)",
        "HOLD 155": "D-001's revision table no longer shows the Rev EQ line that named HOLD 155"}
out = []
for q, v in S.items():
    a = {k: x for k, x in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and x is not None}; a["qid"] = q
    why = "; ".join(WHAT[c] for c in v["changed"])
    a["basis"] += f" [Re-recorded for release {REL}: {why} (Rev ER); this answer does not rest on the changed wording, so it is unchanged; checked against the record; chosen by Claude [CL].]"
    # fields kept exactly as last accepted (Q-1855 is a Yes to a gap question, with a fix code and no reopen condition)
    out.append(a)
assert len(out) == 25
with open("/home/claude/m2t_research/E363/rerecord_ER.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
