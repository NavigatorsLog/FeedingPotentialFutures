"""E-397: Q-1499's fix changed to OI-369 (prereg_E397.md)."""
import json
P = "projects/mars-to-table"
STAMP = ("release", "answered_by", "date", "evidence_hashes", "fact_values", "review", "review_voided", "carried_from", "carried_on")
a = {k: v for k, v in json.load(open(f"{P}/answers/Q-1499.json"))["history"][-1].items() if k not in STAMP and v is not None}
a["fix"] = "OI-369"; a["evidence"] = sorted(set(a.get("evidence", []) + ["OI-369", "OI-356", "OI-273"]))
a["basis"] += (" No qualified specialist is assigned to pressure, fire, electrical or mechanical review: the P0 packet lists the reviews by theme with every reviewer cell blank. "
               "OI-273 sets code and qualification paths for pressure vessels, 160 V dc electrical and process safety, but assigns no one and leaves out fire and mechanical; "
               "OI-369 asks to find and name qualified reviewers, with OI-356 setting each discipline's qualifications. "
               "[Re-answered in E-397: fix changed from OI-273 to OI-369, as for Q-0172 in E-396; checked against the open-item texts; chosen by Claude [CL].]")
open("/home/claude/m2t_research/E397/reanswer_E397.jsonl", "w").write(json.dumps(a, ensure_ascii=False) + "\n"); print(a["fix"])
