"""E-378: re-record 23 answers whose cited records changed only in wording or figures they do not rest on (Rev FB, E-377/E-378 rows, OI-517 closed); re-answer Q-0388 and Q-0438."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevFB-E-378"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
WHY = {"Q-0023": "D-001's revision table now lists Rev FB", "Q-1855": "D-001's revision table now lists Rev FB", "Q-0056": "D-001's revision table now lists Rev FB; every sheet of the set now carries Rev FB dated 2026-12-10",
       "Q-1484": "D-700's escape-set ratios now use the current room's 23.7 min route (E-378); the alarm classes and crew actions are unchanged"}
out = []
for q in "Q-0023 Q-0056 Q-0601 Q-0645 Q-1065 Q-1066 Q-1067 Q-1068 Q-1465 Q-1466 Q-1484 Q-1827 Q-1855 Q-1976 Q-2108 Q-2112 Q-2207 Q-2424 Q-2467 Q-2887 Q-3176 Q-3199 Q-3202".split():
    why = WHY.get(q, "D-610's escape-set ratios now use the current room's 23.7 min route (E-378: 2.27 and 1.94 times, was 2.24 and 1.91)")
    a = cur(q); a["qid"] = q; a["basis"] += f" [Re-recorded for release {REL}: {why}; this answer does not rest on the change, so it is unchanged; checked against the record; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0438"); a["qid"] = "Q-0438"
old = "but E-375 found that six older experiments (E-060, E-061, E-062, E-068, E-071, E-105) still read the pre-DR-46 room geometry (OI-517);"
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ the older models that read the pre-DR-46 room are now re-run on the current room (OI-517 closed, E-376, E-378);", 1)
a["evidence"] = list(a["evidence"]) + [e for e in ("E-376", "E-378") if e not in a["evidence"]]
a["basis"] += f" [Re-answered for release {REL}: OI-517 closed by E-376 and E-378; the No stands on OI-261 and D-100's notes; chosen by Claude [CL].]"
out.append(a)
a = cur("Q-0388"); a["qid"] = "Q-0388"
old = "but dimensions are still not synchronized everywhere: E-375 found the early pre-DR-46 room (radius 4.2 m, 15.5 m long) still read by E-060, E-061, E-062, E-068, E-071 and E-105, whose results reach drawings such as D-100's radiator note (OI-517);"
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ and the older models are now on the current room too (OI-517 closed, E-376, E-378); but one dimension is still not synchronized: D-100's radiator area, about 767 to 1,390 m2, is still scaled from E-060 at the earlier 297.5 kW peak and is not rescaled to the bigger plan (OI-101);", 1)
assert a["fix"] == "OI-517"; a["fix"] = "OI-101"
a["evidence"] = list(a["evidence"]) + [e for e in ("E-376", "E-378", "OI-101", "D-100") if e not in a["evidence"]]
a["basis"] += f" [Re-answered for release {REL}: OI-517 closed by E-376 and E-378, so that reason is struck; the No stands on D-100's unrescaled radiator area; fix changed from OI-517 to OI-101 (heat rejection and radiator capacity); chosen by Claude [CL].]"
out.append(a)
open("/home/claude/m2t_research/E378/rerecord_FB.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"); print(len(out))
