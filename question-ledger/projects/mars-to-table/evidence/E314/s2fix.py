"""E-314 stage 2: answers sent back by ledger blind review P204 to P207, corrected after checking each reviewer claim against the record."""
import json, copy
A = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
def cur(q):
    h = json.load(open(f"{A}/{q}.json"))["history"][-1]
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix", "follow_up"):
        if h.get(k) is not None: a[k] = copy.deepcopy(h[k])
    return a
OUT = []
def link_swap(fu, new, old, why_new, why_old):
    L = [l for l in fu["links"] if l["id"] not in (new, old)]
    fu["links"] = [{"id": new, "why": why_new}] + ([{"id": old, "why": why_old}] if why_old else []) + L
def move(q, new, pk, who, why_new, why_old, wtext=None, recheck=None, extra=None):
    a = cur(q); old = a["fix"]; a["fix"] = new
    a["basis"] += f" [Fix changed from {old} to {new} after ledger blind review {pk} ({who}: {old} does not name this gap; {new} does); chosen by Claude [CL].]"
    fu = a["follow_up"]; link_swap(fu, new, old, why_new, why_old)
    if wtext: fu["why_not"]["text"] = wtext
    if recheck: fu["recheck_when"] = recheck
    if extra: extra(a)
    OUT.append(a)
def note(a, pk, who, what):
    a["basis"] += f" [{what} after ledger blind review {pk} ({who}); chosen by Claude [CL].]"

# --- fix pointer moves (both reviewers unless marked) ---
move("Q-1575", "OI-373", "P204", "both reviewers", "outside falsification review and unknown-unknowns workshop", "code and qualification human packet",
     wtext="No independent human challenge exists (human_reviews.json is empty); OI-373 asks an outside reviewer to name the evidence most likely to reverse a major decision, and OI-369 has not yet named any qualified reviewer.",
     recheck="human_reviews.json gets its first record, or OI-373 changes status.")
def q1517(a):
    a["basis"] = a["basis"].replace("Some procedures state a change then retest (TP-02, TP-04, TP-06);", "~~Some procedures state a change then retest (TP-02, TP-04, TP-06);~~ Some procedures state a change then retest (TP-02, TP-04, TP-08);")
    fu = a["follow_up"]; fu["why_not"]["text"] = "OI-348 is open: TP-02, TP-04 and TP-08 say change then retest, but the common rules in v7 have no rule that a written corrective action comes first."
    fu["links"] = [l if l["id"] != "TP-06" else {"id": "TP-08", "why": "has a change-then-retest Fail line"} for l in fu["links"]]
    note(a, "P204", "both reviewers", "TP-06 replaced by TP-08 in basis and follow-up (TP-06 has no retest line; TP-08 does)")
move("Q-1517", "OI-348", "P204", "both reviewers", "a written rule for when a test is repeated", "test procedures v8: conditions, traceability, failed runs visible", extra=q1517,
     recheck="OI-348 changes status, or test procedures v8 is issued.")
move("Q-2773", "OI-349", "P204", "one reviewer", "name calibration and validation data for each model", "model credibility files",
     wtext="OI-349 is open: E-050 calibrated BioSim constants to E-047 and no separate validation set is held.", recheck="OI-349 changes status, or a held-out validation case is run.")
move("Q-2043", "OI-372", "P205", "both reviewers", "cap every public claim's maturity at its cited evidence", "separate public ladders",
     recheck="OI-372 changes status, or the checker covers all claims.")
move("Q-2252", "OI-360", "P206", "both reviewers", "tolerance stack and material variability", "structures and materials beyond concept",
     wtext="Manufacturing and assembly deviations are not evaluated; OI-360 asks for a tolerance stack with material variability and has not started.")
move("Q-2653", "OI-378", "P206", "one reviewer", "one survival duration across food, water, O2 and power", "resource closure over the full stay",
     wtext="The first limiting resource under long resupply delay is not identified across resources; each model covers one resource (food E-220, water E-201, O2 E-199) and OI-378 is open.",
     recheck="OI-378 changes status, or a cross-resource table is added.")
def q2334(a):
    fu = a["follow_up"]
    fu["why_not"] = {"kind": "not done yet", "text": "No record shows a switch-over to stored water when the recovery system's output is contaminated, or how contamination would be found and kept out of the reserve; OI-383 is open."}
    fu["to_yes"] = "A record shows how the crew switches to stored water when recovery output is contaminated, that the stored water stays clean and reachable, and how long it lasts."
    fu["next_step"] = {"action": "Map the water contamination pathways OI-383 asks for, starting with recovery output into the shared reserve: list the valves on the drawings that could isolate the reserve, and write 'none drawn' where there is none [CL].", "who": "Claude (desk)", "costs_money": "no"}
    fu["links"] = [{"id": "OI-383", "why": "independent supply and contamination pathways"}, {"id": "OI-285", "why": "detect, isolate and repair times"}, {"id": "E-201", "why": "reserve days by case"}, {"id": "DR-79", "why": "standby pump and shutoff for one room"}, {"id": "OI-362", "why": "water shortage priority order"}]
    fu["recheck_when"] = "OI-383 changes status, or a contamination switch-over is drawn."
    note(a, "P206", "both reviewers", "Follow-up rewritten to the contamination case (it had drifted to the W2 condensate-pump case)")
move("Q-2334", "OI-383", "P206", "both reviewers", "", "", extra=q2334)
move("Q-2311", "OI-288", "P207", "both reviewers", "names the minimum viable configuration", "operating states",
     wtext="OI-288 is open: D-201 survival loads and the last load-shed tier set a minimum power case but not a minimum configuration of crew, crop and processing functions.",
     recheck="OI-288 changes status, or the minimum operating configuration is recorded.")
move("Q-2693", "OI-382", "P207", "both reviewers", "thermal survival and backup cooling, time to unacceptable temperature", "resource closure and heat rejection",
     wtext="The time to the cold limit after heat loss is calculated (E-196) but the time to the hot limit after cooling loss is not; OI-382 asks for it.")
move("Q-1911", "OI-368", "P207", "one reviewer", "necessity check, trace, design baselines out of the requirements", "requirements verification matrix",
     wtext="OI-368 is open: some requirement rows are design baselines, such as REQ-028, which E-222 marked as not a mission requirement.", recheck="OI-368 changes status, or the requirement rows are tagged.")
def q2095(a):
    a["follow_up"]["why_not"]["text"] = "Seed supply, viability and replacement seed are not planned anywhere; OI-293 lists cultivars and strains but not seed stock, so OI-412 now asks for it."
    a["follow_up"]["next_step"]["action"] = "Start OI-412's table for the nine crops named in TP-20: seed carried, storage life, replacement route; fill only from sourced germination and storage data, and write 'not in the record' where no source is read [CL]."
move("Q-2095", "OI-412", "P204", "one reviewer", "seed stock, viability and replacement seed", "crop specification and biology, no seed line", extra=q2095, recheck="OI-412 changes status, or a crop plan changes the crop list.")
def q3118(a):
    a["follow_up"]["why_not"]["text"] = "TP-01 runs NASA-STD-6001B Test 1 at 56.5 kPa and 37% O2 but no record argues the standard's pass rule fits that atmosphere; OI-413 now asks for it."
move("Q-3118", "OI-413", "P207", "one reviewer", "fire standard fit to the cabin atmosphere", "standards register", extra=q3118, recheck="OI-413 changes status, or TP-01 is run.")

# --- follow-up or basis content errors ---
a = cur("Q-1409"); fu = a["follow_up"]
fu["why_not"] = {"kind": "not done yet", "text": "No calculation of expansion and contraction allowances exists; OI-289 is open. The vessel shell is set (DR-40: Al-Li 2195), so the calculation can start."}
fu["next_step"] = {"action": "Using DR-40's alloy, compute the length change of the module and spine runs between the coldest and warmest site temperatures and compare with the drawn clearances (the 0.15 m clearance appears in OI-360); the spine cover shell is still open [CL].", "who": "Claude (desk)", "costs_money": "no"}
fu["links"] = [l for l in fu["links"] if l["id"] != "HOLD 60"] + [{"id": "DR-40", "why": "vessel shell alloy set"}]
fu["recheck_when"] = "OI-289 changes status, or an expansion allowance calculation is recorded."
note(a, "P204", "one reviewer", "Follow-up corrected: HOLD 60 is rack anchoring and floor structure on the drawings page, and DR-40 already set the vessel shell; the safety page's OH-06 row also cites HOLD 60 for the spine cover shell, a record inconsistency logged for the stale hunter (OI-411)")
OUT.append(a)
a = cur("Q-1762"); fu = a["follow_up"]
fu["why_not"]["text"] = fu["why_not"]["text"].replace("(E-133)", "(E-132)")
fu["links"] = [l for l in fu["links"] if l["id"] != "E-133"]
fu["links"] = [l if l["id"] != "E-132" else {"id": "E-132", "why": "robotic harvesting; pruning and pollination not modelled"} for l in fu["links"]]
note(a, "P204", "both reviewers", "Follow-up corrected: pruning and pollination are named as not modelled in E-132, not E-133")
OUT.append(a)
a = cur("Q-1884"); fu = a["follow_up"]
fu["next_step"]["action"] = "Run the first stage-1 test from E-307 that needs only a lab or bench; [CL] TP-25 (accredited lab assay, crop lots from TP-20), TP-26 (ordinary-air benches) and TP-24 (tasting panel, needs ethics review) each have a written control and decoy."
fu["links"].insert(4, {"id": "TP-26", "why": "ordinary-air benches with control and decoy"})
note(a, "P205", "one reviewer", "Follow-up corrected: TP-26 also has a written control and decoy; TP-25's crop lots come from TP-20")
OUT.append(a)
a = cur("Q-0897")
a["basis"] = a["basis"].replace("Identifiers share prefixes across kinds (SF-, P-, G),", "~~Identifiers share prefixes across kinds (SF-, P-, G),~~ Identifiers share prefixes across kinds (P-, G; SF- is now only the drawings' safety functions since standing facts became FACT-),")
a["follow_up"]["links"] = [l for l in a["follow_up"]["links"] if l["id"] != "FACT-10"]
note(a, "P207", "one reviewer", "Basis corrected (SF- no longer collides) and the FACT-10 link removed (FACT-10 is about decision records naming who decided)")
OUT.append(a)
a = cur("Q-1739")
a["basis"] += " The catch record before E-246 probably flatters the reviewers (OI-320: the decoy sat beside the real answer), and reviewer independence is still being evaluated (OI-316)."
a["follow_up"]["why_not"]["text"] = "This question is phrased so No is the good answer [CL]: the blind AI packets catch planted wrong answers, but the early catch record probably flatters the reviewers (OI-320), independence is still being evaluated (OI-316), and human reviews have no such check yet and none exist."
note(a, "P207", "one reviewer", "Basis and follow-up given the OI-320 and OI-316 caveats (the answer overclaimed)")
OUT.append(a)
a = cur("Q-1667")
a["basis"] = a["basis"].replace("and the startup share is not rerun for P10.", "~~and the startup share is not rerun for P10.~~ The startup share was rerun on P10 (E-258: 42.35% grown over the whole stay).")
a["evidence"] = list(dict.fromkeys(a["evidence"] + ["E-258"]))
fu = a["follow_up"]; fu["why_not"]["text"] = "OI-261 is open: DR-46's room size still rests on the stale E-096."
fu["to_yes"] = "E-096 is rerun and DR-46 is restated on the new values."
fu["links"] = [l if l["id"] != "E-047" else {"id": "E-258", "why": "startup share rerun on P10"} for l in fu["links"]]
note(a, "P207", "one reviewer", "Basis and follow-up corrected: E-258 reran the startup share on P10")
OUT.append(a)
a = cur("Q-2195")
a["basis"] = "~~Independent monitoring of backup channels is not designed.~~ Some backup channels are watched: paired O2 and CO2 analyzers alarm when a pair disagrees (D-310, D-600), SIS-01 has its own sensors and watchdogs (D-600), and protection relays self-test with loss-of-health alarms (D-002); no record checks every backup channel this way or shows how a hidden failure is found before demand [CL]. [Basis corrected after ledger blind review P204 (one reviewer: the answer overstated the absence); fix changed from OI-292 to OI-389, which asks how hidden failures are found; chosen by Claude [CL].]"
a["evidence"] = list(dict.fromkeys((a.get("evidence") or []) + ["D-310", "D-600", "D-002"])); a["fix"] = "OI-389"
fu = a["follow_up"]; fu["why_not"]["text"] = "Some monitoring of backup channels is drawn (paired analyzers, SIS-01 watchdogs, relay self-test), but no record goes channel by channel; OI-389 is open."
fu["links"] = [{"id": "OI-389", "why": "proof testing of latent safeguards"}] + [l for l in fu["links"] if l["id"] != "OI-389"] + [{"id": "D-310", "why": "paired analyzers alarm on disagreement"}]
OUT.append(a)
a = cur("Q-1920")
a["basis"] = a["basis"].replace("Calories, protein, fat, micronutrients, fiber and acceptability are accounted (E-043, E-215; DR-06, DR-07),", "~~Calories, protein, fat, micronutrients, fiber and acceptability are accounted (E-043, E-215; DR-06, DR-07),~~ Calories, protein, fat, micronutrients and fiber are accounted (E-043, E-215; DR-06, DR-07), acceptability is untested (E-043; the tasting panel TP-24 has not run, OI-75),")
fu = a["follow_up"]; fu["why_not"]["text"] = "Calories, protein, fat, micronutrients and fiber are accounted (E-043, E-215), but acceptability is untested (E-043) and essential amino acids were left unmodelled in E-024."
fu["links"] += [{"id": "OI-75", "why": "meal plan acceptability"}, {"id": "TP-24", "why": "tasting panel"}]
note(a, "P204", "one reviewer", "Basis corrected: E-043 records acceptability as untested")
OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_E314_S2fix.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT), sorted(x["qid"] for x in OUT))
