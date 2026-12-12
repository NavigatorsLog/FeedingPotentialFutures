"""E-396 round 2: Q-0131's basis corrected after P304 (rejected for a missed decoy) showed E-289's 0.998 to 1.000 ledgers cover processor water and residue, not O2, CO2 and water closure."""
import json
P = "projects/mars-to-table"
STAMP = ("release", "answered_by", "date", "evidence_hashes", "fact_values", "review", "review_voided", "carried_from", "carried_on")
a = {k: v for k, v in json.load(open(f"{P}/answers/Q-0131.json"))["history"][-1].items() if k not in STAMP and v is not None}
old = "The BioSim full-stay runs on P10 (E-281, E-285, E-289; 513.75 days) carry oxygen, CO2, water and food together, with E-289's ledgers closing within 0.998 to 1.000; "
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, "The BioSim full-stay runs on P10 (E-281, E-285, E-289; 513.75 days) simulate the oxygen, CO2, water and food stores over the stay, with oxygen and water made up from stores (E-281 holds habitat oxygen at 18.77 to 19.21 kPa; E-289's oxygen balance is -1.83 to -4.21 kg/d, met by make-up); E-289's closing ledgers (0.998 to 1.000) cover only processor water and residue against the inedible harvest; ")
a["basis"] += " [E-396 round 2: the round-1 wording said E-289's ledgers closed oxygen, CO2 and water; they close only processor water and residue (E289_report.md); corrected before re-review; chosen by Claude [CL].]"
fu = a["follow_up"]
fu["why_not"]["text"] = "The full-stay BioSim runs (E-281, E-285, E-289) simulate oxygen, CO2, water and food stores over the stay, with oxygen and water made up from stores, but no account closes water, O2, CO2, nutrients, heat and stored inventory together, and OI-297 is open."
fu["links"] = [l for l in fu["links"] if l["id"] != "E-289"] + [{"id": "E-289", "why": "full-stay run; closing ledgers for processor water and residue only"}]
open("/home/claude/m2t_research/E396/reanswer_E396_r2.jsonl", "w").write(json.dumps(a, ensure_ascii=False) + "\n"); print("ok")
