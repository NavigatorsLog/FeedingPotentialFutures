"""E-314 stage 3: two answers that passed review but carry the duplicated-id slip from Claude's own pre-review correction (s3fix.py), found by Claude after P211 to P214."""
import json, importlib.util as u
s = u.spec_from_file_location("r", "/home/claude/m2t_research/E314/s3rev.py")
exec(open("/home/claude/m2t_research/E314/s3rev.py").read().split("OUT = []")[0])
OUT = []
for q, old, new in [("Q-0919", "OI-385 attaches conditions and OI-385 is about source quality.", "OI-385 asks for conditions on each datum and is open."),
                    ("Q-2734", "OI-386 and OI-386 are open.", "OI-386 is open.")]:
    a = cur(q); fu = a["follow_up"]; assert old in fu["why_not"]["text"], q
    fu["why_not"]["text"] = fu["why_not"]["text"].replace(old, new)
    a["basis"] += " [Follow-up text corrected by Claude after ledger blind review P211 to P214: Claude's own stage 3 pre-review fix replacement had left the same open item named twice; chosen by Claude [CL].]"
    OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_E314_S3rev2.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
