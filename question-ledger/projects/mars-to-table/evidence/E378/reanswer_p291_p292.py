"""E-378: re-answer the three first-look answers both reviewers disagreed with in P291 and P292 (reasons checked against the record)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevFB-E-378"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
out = []
for q, pk in (("Q-2108", "P291"), ("Q-2467", "P292")):
    a = cur(q); a["qid"] = q; assert a["fix"] == "OI-269"; a["fix"] = "OI-292"
    a["evidence"] = [e for e in a["evidence"] if e != "OI-269"] + (["OI-292"] if "OI-292" not in a["evidence"] else [])
    a["basis"] += f" [Re-answered for release {REL}: after blind review {pk} (both reviewers: OI-269 is the Earth-twin representativeness matrix); checked: OI-292 covers safe states, sensor and controller failure and hardware-in-the-loop tests, and the matching answer Q-2424 already names it; fix changed from OI-269 to OI-292; the No stands; chosen by Claude [CL].]"
    out.append(a)
a = cur("Q-2786"); a["qid"] = "Q-2786"; assert a["fix"] == "OI-494"
old = "OI-494 asks for a report, before each release, of every drawn or published value and its basis."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, f"~~{old}~~ OI-324 asks for one register of every project script with its version or hash, inputs and the decisions that rest on it, which would let a value be traced to the model that made it.", 1)
a["fix"] = "OI-324"; a["evidence"] = [e for e in a["evidence"] if e != "OI-494"] + ["OI-324"]
a["basis"] += f" [Re-answered for release {REL}: after blind review P292 (both reviewers: OI-494 covers only values from an earlier plan or revision, not provenance to a model); checked and agreed; fix changed from OI-494 to OI-324; the No stands; chosen by Claude [CL].]"
out.append(a)
open("/home/claude/m2t_research/E378/reanswer_p291_p292.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n")
R = json.load(open(f"{P}/reviews/reopen.json")); n = 0
for x in R:
    if not x.get("closed") and x.get("qid") in {"Q-2108", "Q-2467", "Q-2786"}: x["closed"] = {"date": "2026-12-10", "by": "re-answered in E-378; goes to blind review"}; n += 1
json.dump(R, open(f"{P}/reviews/reopen.json", "w"), indent=1, ensure_ascii=False); print(len(out), "closed", n)
