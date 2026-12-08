"""Q-1225 after the 2026-12-08 builder sync: the repository's tools/release_gate.py had lagged the gate that runs since E-304 (sheet-title check, gate wording); synced, with six missing site-page scripts added. The basis also carried a fixed count of superseded files (79, now 85). Re-recorded; answer unchanged; chosen by Claude [CL]."""
import json
exec(open("/home/claude/m2t_research/OI419/oi419_fix.py").read().split("NOTE =")[0])
a = cur("Q-1225"); b = a["basis"]
old = "files including all 79 superseded ones"
assert old in b
a["basis"] = b.replace(old, "files including ~~all 79 superseded ones~~ every superseded one (listed on files/superseded/index.html)") + " [Re-recorded 2026-12-08: the repository copy of tools/release_gate.py had not been updated since E-304 (it lacked the sheet-title check T1 and the current gate wording); it now matches the gate that builds the site, and six site-page scripts missing from tools/site_pages were added. The fixed count of superseded files (79, now 85) was replaced by the list; the answer is unchanged; chosen by Claude [CL].]"
open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_SYNC1208.jsonl", "w").write(json.dumps(a, ensure_ascii=False) + "\n")
