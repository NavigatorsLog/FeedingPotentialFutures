"""Q-1851 and Q-2850 went stale when OI-419's status changed to Done (2026-12-08). Re-recorded with a note; content unchanged; chosen by Claude [CL]."""
import json
exec(open("/home/claude/m2t_research/OI419/oi419_fix.py").read().split("NOTE =")[0])
OUT = []
for q in ("Q-1851", "Q-2850"):
    a = cur(q); a["basis"] += " [Re-recorded 2026-12-08: cited OI-419 is now Done (FACT-11 corrected); the answer is unchanged; chosen by Claude [CL].]"; OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_OI419_3.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
