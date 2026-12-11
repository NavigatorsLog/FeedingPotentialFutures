"""E-390 round 2: Q-0767 re-answered after review P298 found the Yes overclaimed (E-314, E-361 and others carry no pass mark)."""
import json
P = "projects/mars-to-table"
STAMP = ("release", "answered_by", "date", "evidence_hashes", "fact_values", "review", "review_voided", "carried_from", "carried_on")
h = json.load(open(f"{P}/answers/Q-0767.json"))["history"]
prev = [x for x in h if x["release"] != h[-1]["release"]][-1]   # the answer before E-390, kept as the base
a = {k: v for k, v in prev.items() if k not in STAMP and v is not None}
a["answer"] = "No"; a["codes"] = ["ND"]; a["fix"] = "OI-525"; a["evidence"] = ["E-218", "E-314", "E-311", "E-359", "E-361", "E-063", "OI-525"]
for k in ("maturity", "reopen_if"): a.pop(k, None)
a["basis"] = ("~~Almost every experiment has its decision rule written before it ran, but E-218 (a drawing build) had none, which its report discloses.~~ "
              "Most experiments carry a measurable decision rule (drawing builds such as E-218 pass only if the frozen checker's D1 to D20 all pass), "
              "but some recorded work has no pass mark by design: E-314 (follow-ups rolled out to every No answer, a major process change), E-311 (a census), "
              "E-359 and E-361 (checker attack tallies) and E-063's voltage options. Setting a criterion for process changes, or recording why none is needed, is open (OI-525). "
              "[Re-answered in E-390 round 2: the earlier basis misstated E-218, and the Yes tried in E-390 round 1 overclaimed; both blind reviewers in P298 found E-314 and E-361 without a pass mark; checked against the catalog; chosen by Claude [CL].]")
open("/home/claude/m2t_research/E390/reanswer_E390_r2.jsonl", "w").write(json.dumps(a, ensure_ascii=False) + "\n"); print(a["answer"], a["fix"])
