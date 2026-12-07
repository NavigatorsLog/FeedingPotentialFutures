"""E-314 stage 3: 15 answers sent back by ledger blind review P211 to P214, each claim checked against the record, corrected."""
import json, copy
A = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
def cur(q):
    h = json.load(open(f"{A}/{q}.json"))["history"][-1]
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix", "follow_up"):
        if h.get(k) is not None: a[k] = copy.deepcopy(h[k])
    return a
def note(a, pk, who, why, own=False):
    o = " The error came from Claude's own pre-review correction in stage 3, which changed the named fix or basis but left text that described the old one." if own else ""
    a["basis"] += f" [Follow-up corrected after ledger blind review {pk} ({who}: {why}); checked against the record; chosen by Claude [CL].{o}]"
def setfix(a, new, why):
    old = a["fix"]; a["fix"] = new
    a["basis"] += f" [Fix changed from {old} to {new} after ledger blind review ({why}); chosen by Claude [CL].]"
    fu = a["follow_up"]; fu["links"] = [{"id": new, "why": "the open item for this gap"}] + [l for l in fu["links"] if l["id"] != new]
OUT = []
def W(q): a = cur(q); OUT.append(a); return a, a["follow_up"]

a, fu = W("Q-1985"); note(a, "P211", "one reviewer", "TP-20 already reports yield as a 95% lower confidence bound")
fu["why_not"]["text"] = "Variability is planned through repeats in TP-20 (which already reports yield as a 95% lower confidence bound from resampling cohorts within crops) and TP-26, but no general rule says how it is carried into the models; OI-293 lists batch variability and is open."
fu["next_step"]["action"] = "Write TP-20's interval rule (95% lower bound from resampling cohorts within crops, at least 3 cycles) into TP-26, and state how that interval carries into the yield and margin figures [CL]."

a, fu = W("Q-1481"); note(a, "P211", "one reviewer", "OI-295 names no lighting requirement; OI-147 is the lighting item")
setfix(a, "OI-147", "OI-295 names no lighting or visibility work; OI-147 is the lighting and task light item")
fu["recheck_when"] = "OI-147 adds task light levels for each crew task."

a, fu = W("Q-2785"); note(a, "P211", "one reviewer", "E-212 planted decoys on the claims check and E-295 ran orphan-page and changed-file controls on the release gate")
fu["why_not"]["text"] = "Planted faults have been used on the drawing checker's number test (E-245, E-247), the claims check (E-212 decoys) and the release gate (E-295 orphan-page and changed-file controls), but no checker has been run against a full fault list for each kind of fault; OI-271 is open."
fu["next_step"]["action"] = "Run the OI-271 fault list on the claims check (missing file, bad hash, right hash on the wrong file, stale manifest, omitted value), which E-212 tested with only a few decoys, using E-247's planting method, and report misses as E-247 did [CL]."
fu["links"].insert(3, {"id": "E-295", "why": "release gate controls"})

a, fu = W("Q-0599"); note(a, "P212", "both reviewers", "since Rev AE D-600 credits engineered arc-fault legs only")
fu["next_step"]["action"] = "Write that rule as OI-267's six checks with a pass line, and apply it to one pair first, such as the arc-fault legs on D-600 (branch arc detection AFD-Gn-BR and its second engineered leg, credited since Rev AE) [CL]."

a, fu = W("Q-2850"); note(a, "P212", "one reviewer", "E-290 to E-292 need the fix10 BioSim build, v0.6.5, not E-052's version")
fu["next_step"]["action"] = "Record the missing arguments for E-294 (classify_e294.py) and E-307's features script in RUN.md files, archive the BioSim build E-290 to E-292 used (fix10, v0.6.5, E-292 preregistration), and rerun the E-309 audit to see the count rise above 2 of 10."

a, fu = W("Q-2488"); note(a, "P212", "both reviewers", "LCV-Gn-205 is an automatic shutoff closed by CTL-Gn (DR-79, SF-13), not a manual control")
fu["why_not"]["text"] = "Automatic shutoffs are drawn (for example LCV-Gn-205, which CTL-Gn closes when condensate return is lost; DR-79, SF-13), but no record lists which controls the crew must work by hand in an emergency or checks that they can reach them, for example with a compartment isolated."
fu["next_step"]["action"] = "List the controls the crew is expected to work by hand (the manual workarounds OI-295 names: S8 hand mode, hand harvest), place each on D-700's escape routes, and time the walk using TP-23's method [CL]."
for l in fu["links"]:
    if l["id"] == "DR-79": l["why"] = "an automatic shutoff, for contrast"

a, fu = W("Q-2011"); note(a, "P212", "one reviewer", "OI-344 compares modular and integrated architectures only; OI-375 covers whole-system alternatives")
setfix(a, "OI-375", "OI-344 compares modular and integrated architectures only; OI-375 asks for whole-system alternatives against the crop-based concept")
fu["recheck_when"] = "OI-375 or OI-367 produces a comparison."

a, fu = W("Q-2295"); note(a, "P212", "one reviewer", "the follow-up still said thermal events are not worked after the basis credited E-069's 100 h hold", own=True)
fu["why_not"]["text"] = "Power events are worked for food (E-216, E-220) and a 100 h no-power hold at 10 degC is designed (E-069), but other thermal events and the survival of crops other than wheat seedlings (OI-83) are not; OI-280 is open."

a, fu = W("Q-1945"); note(a, "P213", "one reviewer", "E-193 and E-194 size the loop on 6.88 kg dry matter a day")
fu["why_not"]["text"] = fu["why_not"]["text"].replace("(E-194, 8.5 kg dry matter a day on earlier crop plans)", "(E-193 and E-194: 6.88 kg dry matter a day on earlier crop plans)")
assert "6.88" in fu["why_not"]["text"]

a, fu = W("Q-3146"); note(a, "P213", "one reviewer", "OI-310 names separate permissions for construction, testing, occupancy and operation; OI-269 is the twin's status ladder")
setfix(a, "OI-310", "OI-310 names separate permissions for construction, testing, occupancy and operation; OI-269 is the twin's status ladder without approvals")
fu["why_not"]["text"] = "The five twin stages (proposed, built, commissioned, tested, accepted) have no definitions or evidence rules (OI-269), and no separate approvals for construction, commissioning, research and occupancy are defined; DR-25 only requires human review before use, and OI-310 is open."
fu["recheck_when"] = "OI-310's safety basis or OI-269's staged plan is published."

a, fu = W("Q-0698"); note(a, "P213", "both reviewers", "the follow-up described OI-287, not OI-422", own=True)
fu["why_not"]["text"] = "OI-287 lists the standards and OI-422 asks for the design to be checked against them; that check has not been done, so no record shows where the design falls short of a named standard."
fu["recheck_when"] = "OI-422 produces the gap list, OI-287 the standards register, or OI-413 is answered."

a, fu = W("Q-1506"); note(a, "P213", "both reviewers", "the follow-up described OI-273, not OI-356", own=True)
fu["why_not"]["text"] = "No record names who independently assesses the hazards of each test facility; OI-356 asks for the independent review each test needs and is open (OI-273 covers vessel and electrical qualification, not test-facility hazards)."

a, fu = W("Q-1102"); note(a, "P213", "both reviewers", "the follow-up described OI-284, not OI-350", own=True)
fu["why_not"]["text"] = "35 procedures exist (TP-01 to TP-28, P1 to P7) but no ranked list of the important uncertainties shows which ones have none; OI-350 asks for that register and is open (OI-284 covers requirements, not uncertainties)."

a, fu = W("Q-1434"); note(a, "P214", "one reviewer", "G002's 0.5 point error is superseded by the paramagnetic 0.1 point analyzers (D-612, DR-75; OI-321)")
fu["next_step"]["action"] = "Set the O2 analyzer calibration interval as a number, taking the paramagnetic analyzers' 0.1 point accuracy (D-612, DR-75) as the error budget inside the 35.0% trip; G002 still gives the superseded 0.5 point (OI-321). The maker's drift rate is not in the record, so the first step is to look it up and cite it [CL]."
fu["links"].append({"id": "OI-321", "why": "G002 text superseded"})

a, fu = W("Q-1445"); note(a, "P214", "both reviewers", "E-228 to E-231, E-258 and others also keep scripts with frozen inputs (OI-419)")
fu["next_step"]["action"] = "Add range and unit checks to e220_sim.py, one of the scripts already in the repository with frozen inputs (others include E-228 to E-231 and E-258; OI-419), and show a deliberately out-of-range input is refused; reuse the pattern for later scripts [CL]."
fu["links"].append({"id": "OI-419", "why": "which scripts are in the repository"})

with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_E314_S3rev.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
