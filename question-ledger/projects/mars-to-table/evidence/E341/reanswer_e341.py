"""E-341 Part C: re-answer the OI-263 fix group, the drifted part of the seed-341 sample, the reopen queue and Q-1690. Old basis struck, never deleted."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEM-E-341"; PREV = "2026-12-08-RevEM-E-340"
def cur(q):
    H = json.load(open(f"{P}/answers/{q}.json"))["history"]
    h = [x for x in H if x.get("release") == REL] or [x for x in H if x.get("release") == PREV]
    return h[0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
TAG = f" [Re-answered for release {REL} in E-341 (fix-target drift sweep after OI-440): {{}}; chosen by Claude [CL].]"
out = []
def rec(q, why, new_basis=None, strike_all=False, add_ev=(), **chg):
    a = {k: v for k, v in cur(q).items() if k in K and v is not None}; a["qid"] = q
    b = a["basis"]
    if strike_all: b = "~~" + b + "~~ " + new_basis
    elif new_basis: b = b + " " + new_basis
    a["basis"] = b + TAG.format(why)
    a["evidence"] = list(dict.fromkeys(list(a.get("evidence", [])) + list(add_ev)))
    a.update(chg)
    if a["answer"] == "Yes": a.pop("codes", None); a.pop("fix", None); assert a.get("reopen_if"), q
    else: a.pop("reopen_if", None); assert a.get("codes") and a.get("fix"), q
    out.append(a)
E340 = ["E-340", "OI-263"]
# group 1: answers naming OI-263 as their fix
rec("CQ-24", "OI-263 is partly addressed: every total's boundary and state is now stated and the three figures reproduced", "Yes: the E-340 roll-up gives every reported power total its boundary (rooms, commons, harvest peaks, galley at cap) and operating state, and reproduces 317 (316.7 peak connected, earlier plan), 337 (MDP-01 main bus, E-150) and 283.4 kW (average design, bigger plan) by one code path for both crop plans, with self-checks passing; one total's rows disagree with it (OI-439).",
    strike_all=True, add_ev=E340 + ["OI-439"], answer="Yes", maturity="E1",
    reopen_if="A reported power total is found that the E-340 roll-up does not define, or a rerun of rollup_oi263.py no longer reproduces 316.7, 337.0 or 283.4 kW.")
rec("Q-0042", "the power example is now fixed, so the remaining claim needs a sweep that has not been done", "No: power totals now carry their boundary and operating state (E-340 roll-up), but no sweep has checked that every other published number has its unit and operating condition beside it (OI-442).",
    strike_all=True, add_ev=["E-340", "OI-442"], codes=["MI"], fix="OI-442")
rec("Q-0117", "with power boundaries now stated and the mass register giving each line's boundary, the reason for the No is gone", "Yes: the power roll-up states what each total covers and its operating state (E-340), and the mass register marks each line inside or outside its boundary with source and owner (E-232 to E-237, register v1.6); other models state their boundary conditions in their reports. Matches Q-0123.",
    strike_all=True, add_ev=E340 + ["E-232", "E-237"], answer="Yes", maturity="E1",
    reopen_if="A model or roll-up used in a decision is found without stated boundary conditions, or the mass register drops a line's boundary.")
rec("Q-0285", "the power example is now fixed, so the remaining claim needs a sweep that has not been done", "No: the power totals now name boundary, state and crop plan (E-340), but no sweep has checked every table and chart for units and context (OI-442).",
    strike_all=True, add_ev=["E-340", "OI-442"], codes=["MI"], fix="OI-442")
rec("Q-0316", "power is now reconciled on definitions; the remaining gaps are OI-439 and that no person has checked the models", "No: power totals now come from one code path with defined boundaries (E-340), and the mass split had an independent second look (E-235, E-236), but D-205 still disagrees with itself (OI-439) and no qualified person has checked any model (OI-369).",
    strike_all=True, add_ev=["E-340", "OI-439", "OI-369"], codes=["MO", "ME"], fix="OI-369")
rec("Q-0359", "the boundaries are now stated, but D-205 counts the commons feeder two different ways, which is the double-counting risk the question asks about", "No: power totals now state what they cover (E-340) and mass lines are marked inside or outside the boundary (register v1.6), but D-205 counts the commons feeder at 15.2 kW in its main bus total and at 17.5 kW in its rows (OI-439), so double counting is not yet ruled out.",
    strike_all=True, add_ev=["E-340", "OI-439"], codes=["CT"], fix="OI-439")
rec("Q-0515", "average, peak and staggered peak are now distinguished; startup and transient are not, and those stay open in OI-263", "No: average, design peak, staggered schedule peak, harvest peaks and the survival load are now distinguished (E-136, E-200, E-340), but startup and transient loads are not, and OI-263 still holds transients open.",
    strike_all=True, add_ev=["E-136", "E-340", "OI-263"], codes=["ND"], fix="OI-263")
rec("Q-0555", "the totals now have defined boundaries; losses and storage are still open in OI-263", "No: power totals now sit on defined boundaries (E-340), but conversion losses and storage are not reconciled with them; OI-263 still holds losses open.",
    strike_all=True, add_ev=["E-340", "OI-263"], codes=["ND"], fix="OI-263")
rec("Q-1061", "power and mass boundaries are now both stated, the reason for the No is gone", "Yes: the food system's boundary is set at concept level, every power total states what it covers (E-340) and the mass register marks each line inside or outside its boundary (register v1.6). Interface control sheets are a separate gap (OI-278, Q-0018). Matches Q-0123.",
    strike_all=True, add_ev=E340 + ["E-237"], answer="Yes", maturity="E1",
    reopen_if="A subsystem is found whose boundary neither the power roll-up nor the mass register states, or two subsystems are found claiming the same equipment.")
rec("Q-1372", "the totals are now reconciled on definitions, but losses are not in the budget and D-205 disagrees with itself", "No: the energy budget covers lighting and the listed loads and its totals are now defined on one basis (E-340), but conversion losses are not in it (OI-263) and D-205's rows exceed its own main bus total (OI-439).",
    strike_all=True, add_ev=["E-340", "OI-263", "OI-439"], codes=["ND"], fix="OI-263")
rec("Q-1876", "the roll-up can now be rebuilt from published files", "Yes: rollup_oi263.py rebuilds all 11 reported power totals for both crop plans from the published result files, with self-checks against the published figures passing (E-340).",
    strike_all=True, add_ev=E340, answer="Yes", maturity="E1",
    reopen_if="rollup_oi263.py no longer reproduces the published totals, or a reported total is found outside its table.")
rec("Q-2019", "the totals are now compared on identical definitions and states", "Yes: the E-340 roll-up computes every power total for both crop plans by the same code and the same definitions, so each comparison is between the same quantity under the same operating state.",
    strike_all=True, add_ev=E340, answer="Yes", maturity="E1",
    reopen_if="A published comparison of power loads is found that mixes totals with different definitions or operating states.")
rec("Q-2637", "power is now on one basis, but heat is still on the earlier crop plan under the re-size holds", "No: food and gases balance on the bigger crop plan (E-215, E-217) and the power totals are on one basis (E-340), but heat rejection is still sized on the earlier plan (holds 152 to 154, OI-262).",
    strike_all=True, add_ev=["E-217", "E-340", "OI-262"], codes=["CT"], fix="OI-262")
# reopen queue
rec("Q-0090", "both P249 reviewers: OI-267 is a common-cause review; OI-376 asks for the complete single-point-failure list", None, fix="OI-376", add_ev=["OI-376"])
rec("Q-2946", "the reviewer was right: this question sits in the superseded-change block, not the test-run block, so the test-run N/A answered the wrong context", "No: when a design change supersedes earlier work, there is no standing step that checks whether it creates a new dependency; changes are traced case by case (OI-262 for the bigger crop plan), and the impact list is still open (OI-274). Matches Q-1721.",
    strike_all=True, add_ev=["OI-262", "OI-274"], answer="No", codes=["ND"], fix="OI-274")
rec("Q-1631", "the reviewer was right: the dashboard has no withdrawn status, so exclusion cannot be shown", "No: the claims dashboard has no withdrawn or superseded status; struck text is kept inline beside the current text, so withdrawn claims are not shown to be excluded from current summaries (OI-443).",
    strike_all=True, add_ev=["OI-443"], answer="No", codes=["ND"], fix="OI-443")
rec("Q-2812", "both P251 reviewers: OI-291 never names an owner; OI-324 asks for each script and tool's owner", None, fix="OI-324", add_ev=["OI-324"])
rec("Q-1990", "the P246 reviewer: OI-270 does not name spares as its remaining scope in the way OI-392 does (redo spares for the current design)", None, fix="OI-392", add_ev=["OI-392"])
rec("Q-1690", "answer.py changed in E-341 and now also pins each answer's named fix", "Evidence files are hashed when an answer cites them, and since E-341 the open item an answer names as its fix is hashed too, so a change to either marks the answer stale.",
    add_ev=[])
# drifted part of the seed-341 sample
rec("Q-0905", "HOLD 151 is now resolved, so the basis is updated; the No stands", "Since E-340 the per-room loads are on the bigger plan (HOLD 151 resolved), but per-room equipment is still on the earlier basis (holds 152 to 159).", add_ev=["E-340"])
rec("Q-1227", "every tracked file is hashed per release and release.json lists the 520 published documents", "Yes: each release's manifest hashes every tracked file, datasets included (docs/archive/MANIFEST_SHA256.txt, E-309), and release.json lists the 520 published documents with their hashes, data files included (E-295).",
    strike_all=True, add_ev=["E-295", "E-309", "site/release.json"], answer="Yes", maturity="E1",
    reopen_if="A dataset used by a published claim is found that neither the release manifest nor release.json lists.")
rec("Q-1599", "the manifest now ties every file to each release; the real remaining gap is calculations still on the earlier crop plan", "No: every calculation file is hashed in each release's manifest (E-309), but some calculations are not synchronized with the release's design: thermal, air and water sizing stay on the earlier crop plan (holds 152 to 154, OI-262).",
    strike_all=True, add_ev=["E-309", "OI-262"], codes=["ND"], fix="OI-262")
rec("Q-1814", "the register now gives each line an uncertainty basis, so the basis is updated; many are not quantified, so the No stands", "Since register v1.7 each mass line names its uncertainty basis, but many are 'not quantified', a scaling assumption or a bookkeeping split [CL], not documented estimates.", add_ev=["E-237"])
with open("/home/claude/m2t_research/E341/reanswer_E341.jsonl", "w") as f:
    for a in out: f.write(json.dumps(a, ensure_ascii=False) + "\n")
print("wrote", len(out))
