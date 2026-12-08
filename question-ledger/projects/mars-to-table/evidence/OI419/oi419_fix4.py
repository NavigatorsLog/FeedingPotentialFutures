"""Q-2850 after blind review P219 (one reviewer): E-307's features arguments are already in evidence/E307/RUN.md; next step narrowed to E-294. Chosen by Claude [CL]."""
import json
exec(open("/home/claude/m2t_research/OI419/oi419_fix.py").read().split("NOTE =")[0])
a = cur("Q-2850"); fu = a["follow_up"]
old = fu["next_step"]["action"]; assert "E-307's features script" in old
fu["next_step"]["action"] = "Record the missing arguments for E-294 (classify_e294.py) in a RUN.md (E-307's are already in evidence/E307/RUN.md), archive the BioSim build E-290 to E-292 used (fix10, v0.6.5, E-292 preregistration), and rerun the E-309 audit to see the count rise above 2 of 10."
a["basis"] += " [Follow-up next step corrected after ledger blind review P219 (one reviewer: E-307's arguments are already recorded in evidence/E307/RUN.md); checked against the record; chosen by Claude [CL].]"
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_OI419_4.jsonl", "w") as f: f.write(json.dumps(a, ensure_ascii=False) + "\n")
