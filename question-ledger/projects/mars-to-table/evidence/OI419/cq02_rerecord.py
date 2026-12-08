"""CQ-02 went stale in release 2026-12-08-RevEG-E-324: count_dispositions.json gained the 89-experiment subset entries (OI-419) and glossary.html gained the XO prefix (E-324). Re-recorded; answer unchanged; chosen by Claude [CL]."""
import json
exec(open("/home/claude/m2t_research/OI419/oi419_fix.py").read().split("NOTE =")[0])
a = cur("CQ-02")
a["basis"] += " [Re-recorded 2026-12-08: count_dispositions.json now also lists the subset count '89 experiments' from E-220 to E-322 that keep scripts in the repository (OI-419), and the glossary adds the XO prefix (E-324); the answer is unchanged; chosen by Claude [CL].]"
open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_CQ02.jsonl", "w").write(json.dumps(a, ensure_ascii=False) + "\n")
print(a["answer"])
