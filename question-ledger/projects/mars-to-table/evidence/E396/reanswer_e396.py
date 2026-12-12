"""E-396: re-answer the seven queued answers after checking each reviewer reason against the record's content (prereg_E396.md)."""
import json
P = "projects/mars-to-table"; N = "Re-answered in E-396 after review"
STAMP = ("release", "answered_by", "date", "evidence_hashes", "fact_values", "review", "review_voided", "carried_from", "carried_on")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k not in STAMP and v is not None}
out = []
a = cur("Q-0038"); a["fix"] = "OI-494"; a["evidence"] = ["E-219", "E-221", "E-362", "E-364", "OI-494"]
a["basis"] = ("~~Historical figures found by the E-219 and E-221 checks are now labelled, but the blind review found unlabelled P9 figures after E-219, so a full sweep is still needed.~~ "
              "Figures found by the E-219 and E-221 checks are labelled, but later scans still found earlier-plan values shown as current (E-362: 10 real stale values; E-364: 9 more). "
              "A machine-made report run before each release (OI-494) is the open fix. "
              f"[{N} P299: fix changed from OI-274 (release reconciliation) to OI-494, and the basis updated with E-362 and E-364; checked against the record; chosen by Claude [CL].]"); out.append(a)
a = cur("Q-1956"); fu = a["follow_up"]
fu["why_not"]["text"] = "A failed structural connection is not analysed because joints, welds and load cases are beyond concept (OI-289); the shell material is set (DR-40), but rack anchoring, ring frames and floor structure are held (HOLD 60, OI-102)."
fu["next_step"]["action"] = "Pick the connection already tied to a hold, the saddle and anchor design of the Earth chamber (HOLD 116, OI-243), and write what happens to the vessel and the nearest crew volume if one fails [CL]."
fu["links"] = [l for l in fu["links"] if l["id"] not in ("HOLD 115", "HOLD 60")] + [{"id": "HOLD 116", "why": "chamber saddle and anchor"}, {"id": "HOLD 60", "why": "rack anchoring, ring frames, floor structure"}, {"id": "DR-40", "why": "shell material set"}]
a["basis"] += f" [{N} P300: answer and fix unchanged; the follow-up mislabelled HOLD 60 (it is rack anchoring, ring frames and floor structure; the shell material is set by DR-40) and HOLD 115 (saddle and anchor is HOLD 116); corrected; checked against D-003; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-1150"); a["fix"] = "OI-351"; a["evidence"] = sorted(set(a.get("evidence", []) + ["OI-351"]))
a["basis"] += f" [{N} P300: fix changed from OI-288 (feasibility gates) to OI-351 (trade study standard scoring the baseline against alternatives by one method); checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0561"); a["answer"] = "No"; a["codes"] = ["MI"]; a["fix"] = "OI-297"; a["evidence"] = ["DR-09", "DR-107", "E-285", "OI-297", "OI-88", "OI-412"]
for k in ("maturity", "reopen_if"): a.pop(k, None)
a["basis"] = ("~~Startup inventory is included: 0.5 t Earth food bridge (DR-09, E-047).~~ Only in part: the Earth food carried is set and run in the full-stay BioSim runs (DR-107's pre-planting start replaced DR-09's plant-on-arrival; E-285 reports Earth food left), "
              "but the startup water, nutrient solution (OI-88), seed (OI-412) and gases are not set in one account; the closed account with stored inventory is open (OI-297). "
              f"[{N} P301: changed from Yes; both blind reviewers found the Yes overclaimed and rested on superseded records; checked against the record; chosen by Claude [CL].]"); out.append(a)
a = cur("Q-0172"); a["fix"] = "OI-369"; a["evidence"] = sorted(set(a.get("evidence", []) + ["OI-369"]))
if a.get("follow_up"): a["follow_up"]["links"] = [l for l in a["follow_up"]["links"] if l["id"] != "OI-273"] + [{"id": "OI-273", "why": "code and qualification paths for the human packet"}]
a["basis"] += f" [{N} P301: fix changed from OI-273 (code and qualification paths) to OI-369 (find and name qualified reviewers, including DR-25's safety reviewer); checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0923")
a["basis"] = ("~~Most sources are marked primary or secondary, but 24 (SRC-133 to SRC-156) are not.~~ Just over half of the sources are marked primary or secondary: in the Sources table 80 of 179 verification notes contain neither word "
              "(not checked yet, mirror, vendor, extract-flagged, abstract-only and similar notes), not 24 as first stated. Marking each source is open (OI-283). "
              f"[{N} P302: answer and fix unchanged; the count corrected after a blind reviewer counted 78; checked by a text search of the catalog (80); chosen by Claude [CL].]"); out.append(a)
a = cur("Q-0131"); fu = a["follow_up"]
a["evidence"] = sorted(set(a.get("evidence", []) + ["E-281", "E-285", "E-289", "OI-297"]))
a["basis"] = ("~~Food runs day by day on P10 over the stay (E-220) and CO2 with a 500-day import (E-190); water, O2 and nutrients are not closed over the full duration.~~ "
              "The BioSim full-stay runs on P10 (E-281, E-285, E-289; 513.75 days) carry oxygen, CO2, water and food together, with E-289's ledgers closing within 0.998 to 1.000; "
              "nitrogen, phosphorus and trace nutrients, heat and stored inventory are not in one closed account over the stay (OI-297). E-220 is a food reserve over a gap, not a full-stay balance. "
              f"[{N} P303: answer and fix unchanged; basis and follow-up corrected after a blind reviewer showed the full-stay runs already carry oxygen, CO2 and water; checked against the record; chosen by Claude [CL].]")
fu["why_not"]["text"] = "Oxygen, CO2, water and food are carried over the full stay in the BioSim runs (E-281, E-285, E-289), but nutrients, heat and stored inventory are not in one closed account, and OI-297 is open."
fu["to_yes"] = "One account over the full stay carries water, O2, CO2, nitrogen, phosphorus and trace nutrients, heat and stored inventory together and ends within a stated tolerance of closure."
fu["next_step"]["action"] = "Add nitrogen, phosphorus and trace-nutrient ledgers to the E-289 full-stay setup (or a desk ledger on the P10 crops) and report closure over 513.75 days against a tolerance fixed in advance [CL]."
fu["links"] = [l for l in fu["links"] if l["id"] not in ("E-220",)] + [{"id": "E-220", "why": "food reserve over a gap"}, {"id": "E-289", "why": "full-stay ledgers for O2, CO2 and water"}, {"id": "E-281", "why": "habitat O2 over the stay"}]
fu["recheck_when"] = "OI-297's account is published or the full-stay run gains nutrient ledgers."
out.append(a)
open("/home/claude/m2t_research/E396/reanswer_E396.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
