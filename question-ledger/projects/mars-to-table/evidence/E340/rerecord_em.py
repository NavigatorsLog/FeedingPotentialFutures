"""E-340: re-record the 27 answers made stale by the OI-262 and OI-263 catalog updates. Old basis text is struck, never deleted."""
import json
P = "projects/mars-to-table"; REL = "2026-12-08-RevEM-E-340"
def cur(q):
    d = json.load(open(f"{P}/answers/{q}.json")); return [h for h in d["history"] if h.get("release") == REL][0]
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
def rec(q, note, strike=None, add_ev=(), **chg):
    a = {k: v for k, v in cur(q).items() if k in KEEP and v is not None}; a["qid"] = q
    if strike:
        old, new = strike; assert a["basis"].count(old) == 1, (q, old[:50]); a["basis"] = a["basis"].replace(old, f"~~{old}~~ {new}")
    a["evidence"] = list(a.get("evidence", [])) + [e for e in add_ev if e not in a.get("evidence", [])]
    a.update(chg); a["basis"] += f" [Re-recorded for release {REL}: {note}; checked against the record; chosen by Claude [CL].]"
    if a["answer"] == "Yes": a.pop("codes", None); a.pop("fix", None); assert a.get("reopen_if")
    else: a.pop("reopen_if", None); assert a.get("codes")
    out.append(a)
U = "OI-262 now records HOLD 151 resolved by E-340 (Rev EM), with holds 152 to 159 still open, so the answer is unchanged"
for q in ["CQ-05", "Q-0067", "Q-0139", "Q-0382", "Q-1071", "Q-1299", "Q-1308", "Q-1380", "Q-1665", "Q-1721", "Q-2050", "Q-2802", "Q-2837", "Q-3231", "Q-3232", "Q-3235", "Q-3236", "Q-3237"]: rec(q, U)
rec("Q-0088", U, strike=("(OI-262, holds 151 to 160)", "(OI-262; holds 151, 160 and 164 since resolved, holds 152 to 159 still open)"))
rec("Q-0388", "HOLD 151 is now resolved, but the equipment re-size holds remain, so the No holds", add_ev=["E-340"],
    strike=("but per-room re-sizing (HOLD 151, tracked under OI-262) is not done.", "but per-room equipment re-sizing is not done: the room loads are now on the bigger crop plan (HOLD 151 resolved, E-340), while room air, coolant, water, feeders and panels, harvest, galley, residue and heater holds (152 to 159, tracked under OI-262) remain."))
R = "OI-263 is now addressed by E-340: all 11 reported power totals are in one table for both crop plans, each with its definition, operating state and what it sizes, and one gap was opened as OI-439"
rec("Q-0018", R + "; the power boundary is now stated, but the interface control sheets are still missing, so the No holds", add_ev=["E-340"],
    strike=("but the power-total boundary is not defined (OI-263) and there are no interface control sheets (OI-278).", "and each power total now states what it covers (E-340 roll-up, OI-263 addressed), but there are no interface control sheets (OI-278)."), codes=["IF"])
rec("Q-0063", R + "; that gap is flagged as OI-439, so the Yes holds", add_ev=["E-340", "OI-439"])
rec("Q-0123", R + "; the power boundary was the only reason for the No, so the answer moves to Yes after one look (maturity gate: E1, two blind reviews required)", add_ev=["E-340"],
    strike=("but the power-total boundary is still undefined (OI-263).", "and each reported power total now states what it covers: rooms, commons, harvest peaks, galley at cap, operating state (E-340 roll-up, OI-263 addressed)."),
    answer="Yes", maturity="E1", reopen_if="A reported power or mass total is found whose boundary the E-340 roll-up or the mass register does not state, or OI-439's re-total changes what MDP-01 covers without the roll-up being updated.")
rec("Q-1072", R + "; the roll-up reconciles each total with the subsystem loads except the D-205 gap, so the No holds with its fix moved to OI-439", add_ev=["E-340", "OI-439"],
    strike=("but the power total is not reconciled with subsystem loads (OI-263).", "and the power totals are now reconciled with the subsystem loads by one code path for both crop plans (E-340), except that D-205's feeder rows exceed its printed main bus total by about 2.3 kW (OI-439)."), fix="OI-439")
rec("Q-0307", R + "; the disclosure gap this answer names is unchanged, so the No holds", add_ev=["E-340", "OI-439"])
rec("Q-1606", R + "; E-340 itself released with OI-439 open and disclosed, so the No holds", add_ev=["OI-439"])
rec("Q-1645", R + "; the four totals are now explained as different quantities, but D-205 still disagrees with itself (OI-439), so the No holds", add_ev=["E-340", "OI-439"],
    strike=("but four power totals still disagree (317, 337, 316.7 and 283.4 kW) and are not reconciled (OI-263).", "and the four power totals (317, 337, 316.7 and 283.4 kW) are now shown to be different quantities in one table (E-340, OI-263 addressed), but D-205's feeder rows still exceed its main bus total by about 2.3 kW (OI-439)."))
assert len(out) == 27, len(out)
with open("/home/claude/m2t_research/E340/rerecord_EM_stale.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
