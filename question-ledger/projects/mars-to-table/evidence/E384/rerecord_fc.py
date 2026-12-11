"""E-384: re-record answers whose cited sheets changed in Rev FC (D-001 revision table and dates, D-005 hold register, D-210 battery mode note); re-answer Q-0056 (named Rev FA, stale since Rev FB)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-11-RevFC-E-384"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
WHY = {"Q-0023": "D-001's revision table now lists Rev FC", "Q-1855": "D-001's revision table now lists Rev FC",
       "Q-0438": "D-005's hold register now adds HOLD 165 (battery mode switching, DR-124); D-100 and the other cited sheets are unchanged in content",
       "Q-3187": "D-210 now adds the DR-124 battery mode note and HOLD 165; both buses are still fed from MDP-01 and BKP-HAB, so a fault taking out both sources is still not ruled out"}
out = []
for q, why in WHY.items():
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0056"); a["qid"] = "Q-0056"
old = "Yes within the drawing set and release record: release.json names the release 2026-12-10-RevFA-E-376 and drawing revision FA, and every sheet of the set carries Rev FA dated 2026-12-10 in its title block."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ Yes within the drawing set and release record: release.json names the current release and its drawing revision, and every sheet of the set carries that revision letter and one date in its title block (at this release, Rev FC dated 2026-12-11).", 1)
a["basis"] += f" [Re-answered for release {REL}: the struck sentence named Rev FA, stale since Rev FB; reworded so it does not depend on one revision letter; checked against the Rev FC sheet records; chosen by Claude [CL].]"
out.append(a)
open("/home/claude/m2t_research/E384/rerecord_FC.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
