"""E-341 round 3: Q-1690 after blind review P254 (split: the placeholder claim was stale), and re-records of Q-2171 and Q-1693 after OI-318's row was brought up to date."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEM-E-341"
def cur(q): return [x for x in json.load(open(f"{P}/answers/{q}.json"))["history"] if x.get("release") == REL][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
a = {k: v for k, v in cur("Q-1690").items() if k in K and v is not None}; a["qid"] = "Q-1690"
old = "and 379 evidence IDs (drawing sheets, holds, claims, hazard groups) carry the placeholder 'present' instead of a hash (OI-318)."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, "~~" + old + "~~ and that is the only gap: since E-248 all 2,074 evidence IDs carry content hashes, none a placeholder (checked in E-341), so what is left is hashing files under site/ cited by path and the ledger README (OI-384).")
a["basis"] += f" [Re-answered for release {REL} after blind review P254 (split): the reviewer was right that the placeholder claim was stale (E-248); fix moved from OI-318 to OI-384, which names the site/ hashing gap and matches Q-2171 and Q-1693; chosen by Claude [CL].]"
a.update(fix="OI-384", evidence=["question-ledger/tools/answer.py", "E-248", "OI-384"]); out.append(a)
for q in ("Q-2171", "Q-1693"):
    b = {k: v for k, v in cur(q).items() if k in K and v is not None}; b["qid"] = q
    b["basis"] += f" [Re-recorded for release {REL}: OI-318's row now records E-248 (0 placeholders) and keeps only the site/ pinning decision open, which matches this answer, so it is unchanged; chosen by Claude [CL].]"
    out.append(b)
with open("/home/claude/m2t_research/E341/reanswer_E341_r3.jsonl", "w") as f:
    for x in out: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("wrote", len(out))
