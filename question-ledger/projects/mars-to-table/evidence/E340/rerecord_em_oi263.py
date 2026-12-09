"""E-340: re-record the answers citing OI-263 after its status was corrected to partly addressed (blind review P249). Old wording struck."""
import json, re
P = "projects/mars-to-table"; REL = "2026-12-08-RevEM-E-340"
def cur(q): return [h for h in json.load(open(f"{P}/answers/{q}.json"))["history"] if h.get("release") == REL][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
for q in ["Q-0018", "Q-0063", "Q-0123", "Q-0307", "Q-1072", "Q-1606", "Q-1645"]:
    a = {k: v for k, v in cur(q).items() if k in K and v is not None}; a["qid"] = q
    b = a["basis"]
    b = b.replace("OI-263 addressed", "~~OI-263 addressed~~ OI-263 partly addressed")
    b = b.replace("OI-263 is now addressed by E-340", "~~OI-263 is now addressed by E-340~~ OI-263 is now partly addressed by E-340")
    a["basis"] = b + f" [Re-recorded for release {REL} after blind review P249: OI-263 corrected from addressed to partly addressed (equipment breakdown, transient peaks and losses still open); this answer rests only on the totals' definitions and states, which E-340 does give, so the answer is unchanged; chosen by Claude [CL].]"
    out.append(a)
with open("/home/claude/m2t_research/E340/rerecord_EM_oi263.jsonl", "w") as f:
    for x in out: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("wrote", len(out))
