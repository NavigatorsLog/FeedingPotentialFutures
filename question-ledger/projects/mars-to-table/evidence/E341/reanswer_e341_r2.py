"""E-341 round 2: re-answer the four first-look splits from P252 and P253 (all raised by the opus reviewer). Old basis struck."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEM-E-341"
def cur(q): return [x for x in json.load(open(f"{P}/answers/{q}.json"))["history"] if x.get("release") == REL][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
def rec(q, pk, why, new, **chg):
    a = {k: v for k, v in cur(q).items() if k in K and v is not None}; a["qid"] = q
    a["basis"] = "~~" + a["basis"] + "~~ " + new + f" [Re-answered for release {REL} after blind review {pk} (split): {why}; chosen by Claude [CL].]"
    a.update(chg)
    if a["answer"] == "Yes": a.pop("codes", None); a.pop("fix", None); assert a.get("reopen_if")
    else: a.pop("reopen_if", None); a.pop("maturity", None) if chg.get("answer") == "No" else None; assert a.get("codes") and a.get("fix")
    out.append(a)
rec("Q-1061", "P252", "the reviewer was right that a Yes contradicts Q-0359 in the same sweep",
    "No: every power total now states what it covers (E-340) and the mass register marks each line inside or outside its boundary (register v1.6), but D-205 draws the commons feeder's edge two ways (15.2 kW in the main bus total, 17.5 kW in its row; OI-439), so subsystem edges are not yet clearly defined.",
    answer="No", codes=["CT"], fix="OI-439", evidence=["E-340", "E-237", "OI-439"])
rec("Q-0117", "P253", "the reviewer was right that the claim about other models was uncited",
    "No: the power roll-up now states each total's boundary and operating state (E-340) and the mass register marks each line's boundary (register v1.6), but no sweep has checked that every other model states its boundary conditions (OI-442).",
    answer="No", codes=["MI"], fix="OI-442", evidence=["E-340", "E-237", "OI-442"])
rec("Q-1690", "P253", "the reviewer was right: files under site/ are pinned to the release, not hashed, and 379 evidence IDs carry a placeholder instead of a hash",
    "No: evidence files are hashed when an answer cites them, and since E-341 so is the item an answer names as its fix, but files under site/ are pinned to the release instead of hashed, and 379 evidence IDs (drawing sheets, holds, claims, hazard groups) carry the placeholder 'present' instead of a hash (OI-318).",
    answer="No", codes=["ND"], fix="OI-318", evidence=["question-ledger/tools/answer.py", "OI-318"])
rec("Q-0515", "P253", "the reviewer was right that E-178 does separate startup and transient loads, on the earlier plan",
    "No: average, design peak, staggered schedule peak, harvest peaks and the survival load are distinguished (E-136, E-200, E-340), and E-178 separated motor start (at most 175 A per feeder), whole-bus restart (644 A) and the heater step, but on the earlier crop plan and outside the power roll-up; OI-263 holds transients open.",
    codes=["ND"], fix="OI-263", evidence=["E-136", "E-178", "E-340", "OI-263"])
with open("/home/claude/m2t_research/E341/reanswer_E341_r2.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
