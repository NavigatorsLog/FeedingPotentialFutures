"""E-342: re-answer the 10 answers stopped at carry-forward because OI-439 (cited or named as fix) changed. Old wording struck."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEN-E-342"; PREV = "2026-12-09-RevEM-E-341"
def prev(q): return [x for x in json.load(open(f"{P}/answers/{q}.json"))["history"] if x.get("release") == PREV][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
def rec(q, why, strike=None, add=None, add_ev=(), **chg):
    a = {k: v for k, v in prev(q).items() if k in K and v is not None}; a["qid"] = q
    if strike:
        old, new = strike; assert a["basis"].count(old) == 1, (q, old[:50]); a["basis"] = a["basis"].replace(old, f"~~{old}~~ {new}")
    if add: a["basis"] += " " + add
    a["basis"] += f" [Re-answered for release {REL}: OI-439 fixed by E-342 (MDP-01 re-totalled with the E-177 commons feeder, Rev EN); {why}; chosen by Claude [CL].]"
    a["evidence"] = list(dict.fromkeys(list(a.get("evidence", [])) + ["E-342"] + list(add_ev)))
    a.update(chg)
    if a["answer"] == "Yes": a.pop("codes", None); a.pop("fix", None); assert a.get("reopen_if")
    else: a.pop("reopen_if", None); a.pop("maturity", None) if chg.get("answer") == "No" else None; assert a.get("codes") and a.get("fix")
    out.append(a)
rec("CQ-24", "the one disagreement it named is fixed, so the Yes stands", strike=("one total's rows disagree with it (OI-439).", "D-205's main bus now counts the E-177 commons feeder (357.0 kW on the bigger plan, 339.3 kW on the earlier one; E-342)."))
rec("Q-0063", "a flagged conflict is now resolved, so the Yes stands")
rec("Q-0307", "one disclosed inconsistency is resolved; disclosure is still incomplete, so the No stands")
rec("Q-0316", "the D-205 disagreement is fixed; no person has checked a model, so the No stands", strike=("but D-205 still disagrees with itself (OI-439) and no qualified person", "~~but D-205 still disagrees with itself (OI-439) and~~ but no qualified person"))
rec("Q-0359", "the double count it named is fixed, but the commons panel converter is still sized below its feeder, a load left out of a sizing", 
    strike=("but D-205 counts the commons feeder at 15.2 kW in its main bus total and at 17.5 kW in its rows (OI-439), so double counting is not yet ruled out.",
            "and D-205's main bus now counts the commons feeder once, at its E-177 value (E-342), but the commons panel converter is still rated 15.3 kW against a feeder carrying 17.6 kW (HOLD 155, tracked under OI-262), so an omitted load is not yet ruled out."),
    add_ev=["OI-262", "HOLD 155"], fix="OI-262")
rec("Q-1061", "the only conflict the No rested on is fixed",
    strike=("but D-205 draws the commons feeder's edge two ways (15.2 kW in the main bus total, 17.5 kW in its row; OI-439), so subsystem edges are not yet clearly defined.",
            "and D-205 now draws the commons feeder's edge one way, at its E-177 value (E-342), so each subsystem's edge is stated once."),
    answer="Yes", maturity="E1", reopen_if="A subsystem is found whose boundary neither the power roll-up nor the mass register states, or a load is found counted in two subsystems or in neither.")
rec("Q-1072", "the D-205 gap is fixed; the other unreconciled items remain, so the No stands",
    strike=("D-205's feeder rows exceed its printed main bus total by about 2.3 kW (OI-439); ", "~~D-205's feeder rows exceed its printed main bus total by about 2.3 kW (OI-439);~~ "))
rec("Q-1372", "the D-205 gap is fixed; losses are still outside the budget, so the No stands",
    strike=("and D-205's rows exceed its own main bus total (OI-439).", "and D-205's main bus now agrees with its rows (E-342)."))
rec("Q-1606", "OI-439 was released disclosed and is now resolved; the practice the answer describes is unchanged, so the No stands")
rec("Q-1645", "the last known disagreement is fixed, but no sweep shows the numbers agree across every publication, and reviewers keep finding stale values (Q-1835)",
    strike=("but D-205's feeder rows still exceed its main bus total by about 2.3 kW (OI-439).", "and D-205's main bus now agrees with its rows (E-342), but no sweep has shown the important numbers agree across every publication, and reviewers keep finding stale values (Q-1835)."),
    add_ev=["OI-274"], codes=["MI"], fix="OI-274")
with open("/home/claude/m2t_research/E342/reanswer_E342.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
