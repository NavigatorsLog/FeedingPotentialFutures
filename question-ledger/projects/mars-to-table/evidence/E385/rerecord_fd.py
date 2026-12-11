"""E-385: re-record answers whose cited sheets changed in Rev FD (D-001 revision table, D-005 hold register, D-210 battery mode switching); re-answer Q-0056 to drop the revision letter entirely."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFD-E-385"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
WHY = {"Q-0023": "D-001's revision table now lists Rev FD", "Q-1855": "D-001's revision table now lists Rev FD",
       "Q-0438": "D-005's hold register now shows HOLD 165 resolved (E-385); D-100 and the other cited sheets are unchanged in content",
       "Q-3187": "D-210 now draws the battery mode contactors K-BM-Gn (E-385); both buses are still fed from MDP-01 and BKP-HAB, so a fault taking out both sources is still not ruled out"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0056"); a["qid"] = "Q-0056"
old = "(at this release, Rev FC dated 2026-12-11)."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ (release.json gives the current letter and date).", 1)
a["basis"] += f" [Re-answered for release {REL}: the struck clause named Rev FC, stale at Rev FD; the answer now names no revision letter; chosen by Claude [CL].]"
out.append(a)
open("/home/claude/m2t_research/E385/rerecord_FD.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
