"""E-366: re-record 4 answers made stale only by D-001's revision index (Rev ET) and re-answer Q-0438, whose basis lists the coolant as earlier-plan."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevET-E-366"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
out = []
for q, why in [("Q-0023", "D-001's revision table now lists Rev ET"), ("Q-1855", "D-001's revision table now lists Rev ET"),
               ("Q-0359", "the HOLD 155 record changed only because D-001's revision table, which shows recent revisions, now lists Rev ET; HOLD 155 is still resolved"),
               ("Q-1072", "the HOLD 155 record changed only because D-001's revision table, which shows recent revisions, now lists Rev ET; HOLD 155 is still resolved")]:
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0438"); a["qid"] = "Q-0438"
old = "D-005 keeps room air, coolant, water, harvest cells, galley, residue loop and heater gas on the earlier basis (HOLDs 152 to 154 and 156 to 159)."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ D-005 keeps room air, water, harvest cells, galley, residue loop and heater gas on the earlier basis (HOLDs 152, 154 and 156 to 159), and each of those sheets says so under its heading; the module coolant loops are now re-sized on the bigger plan (HOLD 153 resolved, E-366, D-320, D-321).")
a["evidence"] = list(a["evidence"]) + [e for e in ("E-366", "D-320", "D-321") if e not in a["evidence"]]
a["basis"] += f" [Re-answered for release {REL}: HOLD 153 (coolant) resolved by E-366, so coolant is struck from the earlier-basis list; the other re-size holds remain, so the No stands; chosen by Claude [CL].]"
out.append(a)
open("/home/claude/m2t_research/E366/rerecord_ET.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
