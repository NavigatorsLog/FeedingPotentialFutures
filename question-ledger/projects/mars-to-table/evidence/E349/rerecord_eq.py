"""E-349: re-record the 33 answers made stale by OI-262's status note (HOLD 155 resolved). Old basis text is struck, never deleted."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEQ-E-349"
def cur(q):
    d = json.load(open(f"{P}/answers/{q}.json")); return d["history"][-1]
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
def rec(q, note, strike=None, add_ev=()):
    a = {k: v for k, v in cur(q).items() if k in KEEP and v is not None}; a["qid"] = q
    if strike:
        old, new = strike; assert a["basis"].count(old) == 1, (q, old[:50]); a["basis"] = a["basis"].replace(old, f"~~{old}~~ {new}")
    a["evidence"] = list(a.get("evidence", [])) + [e for e in add_ev if e not in a.get("evidence", [])]
    a["basis"] += f" [Re-recorded for release {REL}: {note}; checked against the record; chosen by Claude [CL].]"
    if a["answer"] == "Yes": a.pop("codes", None); a.pop("fix", None); assert a.get("reopen_if")
    else: a.pop("reopen_if", None); assert a.get("codes")
    out.append(a)
U = "OI-262 now also records HOLD 155 (feeders, panels and the electrical mass roll-up) resolved by E-349 (Rev EQ); this answer does not rest on HOLD 155, so it is unchanged"
ALL = ['CQ-03', 'CQ-05', 'CQ-20', 'Q-0067', 'Q-0088', 'Q-0139', 'Q-0359', 'Q-0382', 'Q-0388', 'Q-0905', 'Q-1071', 'Q-1299', 'Q-1308', 'Q-1380', 'Q-1599', 'Q-1641', 'Q-1665', 'Q-1721', 'Q-2050', 'Q-2222', 'Q-2505', 'Q-2521', 'Q-2637', 'Q-2704', 'Q-2802', 'Q-2837', 'Q-2946', 'Q-3090', 'Q-3231', 'Q-3232', 'Q-3235', 'Q-3236', 'Q-3237']
for q in ALL:
    if q == "Q-0088":
        rec(q, "HOLD 155 is now resolved too (E-349), while holds 152 to 154 and 156 to 159 stay open, so the No holds", add_ev=["E-349"],
            strike=("(OI-262; holds 151, 160 and 164 since resolved, holds 152 to 159 still open)", "(OI-262; holds 151, 155, 160 and 164 since resolved, holds 152 to 154 and 156 to 159 still open)"))
    elif q == "Q-0388":
        rec(q, "feeders and panels are now re-sized (HOLD 155 resolved, E-349), but the other equipment holds remain, so the No holds", add_ev=["E-349"],
            strike=("while room air, coolant, water, feeders and panels, harvest, galley, residue and heater holds (152 to 159, tracked under OI-262) remain.",
                    "while room air, coolant, water, harvest, galley, residue and heater holds (152 to 154 and 156 to 159, tracked under OI-262) remain; feeders and panels are re-sized (HOLD 155 resolved, E-349)."))
    elif q == "Q-0905":
        rec(q, "feeders and panels are now re-sized (HOLD 155 resolved, E-349), but other per-room equipment holds remain, so the No holds", add_ev=["E-349"],
            strike=("but per-room equipment is still on the earlier basis (holds 152 to 159).", "but per-room equipment is still on the earlier basis (holds 152 to 154 and 156 to 159; feeders and panels re-sized, HOLD 155 resolved, E-349)."))
    else: rec(q, U)
assert len(out) == 33
with open("/home/claude/m2t_research/E349/rerecord_EQ.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
