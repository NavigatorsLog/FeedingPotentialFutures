"""E-390: re-answer the six queued answers after checking each reviewer reason against the record (prereg_E390.md)."""
import json
P = "projects/mars-to-table"; REL_NOTE = "Re-answered in E-390 after review"
STAMP = ("release", "answered_by", "date", "evidence_hashes", "fact_values", "review", "review_voided", "carried_from", "carried_on")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k not in STAMP and v is not None}
out = []
a = cur("Q-2435"); a["fix"] = "OI-378"; a["evidence"] = ["E-201", "OI-378"]
a["basis"] += f" [{REL_NOTE} P294: fix changed from OI-258 (operating states) to OI-378, which asks for one survival duration across food, water, oxygen and power; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-2462"); a["fix"] = "OI-383"; a["evidence"] = sorted(set(a.get("evidence", []) + ["E-201", "OI-383"]))
a["basis"] += f" [{REL_NOTE} P295: fix changed from OI-285 (recovery times) to OI-383, which asks for an independent water supply when recovery is down; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-1313"); a["answer"] = "No"; a["codes"] = ["MI"]; a["fix"] = "OI-442"; a["evidence"] = ["site/assets/data/catalog.json", "OI-442", "E-341"]; a.pop("reopen_if", None); a.pop("maturity", None)
a["basis"] = ("~~Key quantities are defined with units in the DataValues table and frozen inputs.~~ Not all: 55 of the 201 DataValues rows have no units field "
              "(some carry units inside the value text, some are not quantities), and no sweep has checked every published number for its unit, condition and context (OI-442, from E-341). "
              f"[{REL_NOTE} P295: changed from Yes; a blind reviewer found the Yes overclaimed 'all'; checked against the catalog; chosen by Claude [CL].]"); out.append(a)
a = cur("Q-2689"); fu = a["follow_up"]
fu["why_not"]["text"] = "Battery energy is sized at end of life (E-154) and the ten-string pack holds 64.2 kWh usable against 43.25 kWh needed (E-348, DR-106), but deliverable energy is not derated across the bay temperature range or with a failed string (OI-302)."
fu["next_step"]["action"] = "Derate E-348's 64.2 kWh usable at the coldest and hottest bay temperatures and with one string out, and recheck the 1 h duty against E-386's itemized survival load (47.7 kW Mars worst) [CL]."
fu["links"] = [l for l in fu["links"] if l["id"] not in ("DR-63", "E-161")] + [{"id": "DR-106", "why": "ten strings"}, {"id": "E-348", "why": "ten-string energy check"}, {"id": "E-386", "why": "itemized survival load and hours"}]
a["evidence"] = sorted(set(a.get("evidence", []) + ["E-348", "DR-106", "E-386"]))
a["basis"] += f" [{REL_NOTE} P295: answer and fix unchanged; the follow-up now points to DR-106's ten strings, E-348's energy check and E-386's hours instead of DR-63 and E-161; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-1233"); a["answer"] = "No"; a["codes"] = ["MI"]; a["fix"] = "OI-304"; a["evidence"] = ["site/assets/data/decisions.json", "OI-304", "OI-375"]; a["facts"] = []; a.pop("reopen_if", None); a.pop("maturity", None)
a["basis"] = ("~~Decision records give reasons for rejecting alternatives.~~ Only in part: decision records have no field for rejected options; 87 of the 125 decision texts mention an alternative, "
              "but none of DR-01 to DR-27 does, and backfilling them is open (OI-304); whole-system alternatives are also not compared (OI-375). "
              f"[{REL_NOTE} P297: changed from Yes; both blind reviewers found the Yes overclaimed; checked against decisions.json; chosen by Claude [CL].]"); out.append(a)
a = cur("Q-0767"); a["answer"] = "Yes"; a["evidence"] = ["E-218", "site/assets/data/catalog.json"]; a["maturity"] = "E2"; a["reopen_if"] = "An experiment or drawing revision is recorded without a written decision rule."
for k in ("codes", "fix", "stage"): a.pop(k, None)
a["basis"] = ("~~Almost every experiment has its decision rule written before it ran, but E-218 (a drawing build) had none, which its report discloses.~~ Within the recorded work (scope: the 389 catalogued experiments and the drawing revisions): "
              "every experiment row carries a written decision rule, and drawing builds such as E-218 pass only if the frozen checker's D1 to D20 all pass. "
              "A few rules were amended or had post hoc steps, which their rows disclose; E-359 (a batch of attacks on the drawing checker) records a tally with no pass mark, a probe rather than an improvement. "
              f"[{REL_NOTE} P297: changed from No; a blind reviewer showed E-218's row gives a measurable rule; checked against the catalog; chosen by Claude [CL].]"); out.append(a)
open("/home/claude/m2t_research/E390/reanswer_E390.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
