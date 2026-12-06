"""E-311: re-answers for the split and disagree items from ledger packets P171 to P180 (plus Q-0244 found while
checking CQ-26). Each builds on the current record and appends a bracketed note. Choices by Claude [CL]."""
import json
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table"
def cur(q): return json.load(open(f"{L}/answers/{q}.json"))["history"][-1]
def base(q):
    h = cur(q); a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix"):
        if h.get(k) is not None: a[k] = h[k]
    return h, a
out = []
def fixswap(q, new, pk, why):
    h, a = base(q); a["fix"] = new
    a["basis"] = h["basis"] + f" [Fix changed from {h['fix']} to {new} after ledger blind review {pk} ({why}); chosen by Claude [CL].]"
    out.append(a)
def rebasis(q, old, new, pk, why, ev=None, **kw):
    h, a = base(q); assert old in h["basis"], q
    a["basis"] = h["basis"].replace(old, f"~~{old}~~ {new}", 1) + f" [Basis corrected after ledger blind review {pk}: {why}.]"
    if ev is not None: a["evidence"] = ev
    a.update(kw); out.append(a)
fixswap("Q-1444", "OI-355", "P172", "both reviewers: OI-291 does not name review by an independent person; OI-355 does")
fixswap("Q-1999", "OI-368", "P175", "both reviewers: OI-368 adds a necessity check per requirement")
fixswap("Q-0354", "OI-375", "P175", "OI-375 compares whole alternative food systems, which the question asks")
fixswap("Q-2621", "OI-392", "P178", "OI-392 covers spares and tool access after a compartment is isolated")
fixswap("Q-0228", "OI-358", "P180", "OI-358 is the Earth twin site study of ground, climate, utilities and access")
fixswap("Q-2629", "OI-295", "P172", "OI-295 includes a crew-time rerun on the P10 crops")
rebasis("Q-1544", "Fundamentally different architectures (for example algae or microbial protein as the main source) were looked at only for protein, not as whole architectures.",
        "No comparison of fundamentally different food systems (for example algae or microbial protein as the main source) against the crop-based concept exists.", "P172",
        "both reviewers: OI-27 concerns Earth protein, not algae or microbial protein, so the old evidence did not support the sentence", ev=[], fix="OI-375")
out[-1]["basis"] += " [Fix changed from OI-344 to OI-375 (both reviewers: OI-344 compares modular and integrated layouts only).]"
rebasis("Q-3123", "The effect of enrichment on the dust basis is not assessed.",
        "Mill dust is in the hazard register (G042), but the dust basis has not been tested at the enriched oxygen level; no test procedure has a recorded run (tp_runs.json is empty).", "P171",
        "the hazard register treats the dust case on paper, so 'not assessed' overstated the gap; the gap is no test", ev=["G042"])
rebasis("Q-2878", "; D-610 CO2 analysers at crew height", "", "P171",
        "D-610 does not show the CO2 analysers at crew height; the claim is removed", ev=["question-ledger/projects/mars-to-table/evidence/Earth_twin_test_procedures_v7.md"])
rebasis("Q-1672", "Read as: does the project have a documented answer for any item? [CL]", "Read as: is the possible design change stated for each planned test? [CL]", "P172",
        "under the old reading the stated sentence would be a Yes, so the reading contradicted the answer; the reading now matches the No")
rebasis("Q-2599", "Cooling restart at survival power is not shown.", "Cooling restart and its capacity at survival power are not shown.", "P175",
        "wording tightened; fix moved to the survival thermal item", fix="OI-382")
out[-1]["basis"] += " [Fix changed from OI-302 to OI-382 (both reviewers: OI-302 is electrical transients).]"
rebasis("Q-0952", "(CC BY 4.0 and MIT, DR-08, OI-96)", "(DR-97, 2026-12-06: CC BY 4.0 for documents and drawings, Apache-2.0 for code)", "P175",
        "the cited licence was stale; DR-97 replaced it", ev=["DR-97"])
rebasis("Q-2654", "Cascading depletion during recovery is not analysed.",
        "Late resupply combined with reactor outage and crop loss is modelled (E-228, E-229) and double failures are covered (E-201), but resources running down one after another during a recovery are not traced.", "P180",
        "the old sentence ignored E-228, E-229 and E-201", ev=["E-228", "E-229", "E-201"])
rebasis("Q-2400", "The survival supply has an independent second essential bus (DR-16, E-065).",
        "The survival supply has a split second essential bus (DR-16, E-065), but its backup source BKP-HAB is by others and its capacity is held, so an independent source is not shown.", "P180",
        "the Yes overclaimed; the second bus is shown, an independent source is not", answer="No", codes=["ME"], fix="OI-128", maturity=None)
out[-1].pop("maturity", None)
rebasis("Q-0244", "0.15 m clearance (E-198).", "0.15 m clearance (E-198, desk analysis).", "P180 (CQ-26 check)",
        "CQ-26 asks that every vehicle-fit statement be labelled desk analysis; this answer was the remaining unlabelled one")
rebasis("CQ-26", "Vehicle fit is labelled desk analysis on the adopt page, but the drawings page states the 0.15 m and twelve flights with only the E-198 reference.",
        "Every vehicle-fit statement is labelled desk analysis: the adopt page, the drawings page (label added by E-224) and the ledger answer Q-0244.", "P180",
        "both reviewers: the drawings page now carries the label", answer="Yes", maturity="E2", codes=[], fix=None, reopen_if="If a vehicle-fit statement appears without the label.")
for k in ("codes", "fix"): 
    if out[-1].get(k) in ([], None): out[-1].pop(k, None)
open(f"{L}/batches/b_E311_RV1.jsonl", "w").write("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in out))
print(len(out), "re-answers")
