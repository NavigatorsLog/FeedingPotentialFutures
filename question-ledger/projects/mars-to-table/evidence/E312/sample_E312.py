"""E-312 sample: Q-0006, Q-0007 plus 40 No answers at release 2026-12-06-RevEG-E-311, seed 312."""
import json, glob, random, os, sys
L = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
Q = {}
for l in open("/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl"):
    d = json.loads(l); Q[d["id"]] = d.get("q") or d.get("text", "")
nos = sorted(os.path.basename(f)[:-5] for f in glob.glob(f"{L}/*.json") if json.load(open(f))["history"][-1]["answer"] == "No")
pool = [q for q in nos if q not in ("Q-0006", "Q-0007") and q in Q]
pick = ["Q-0006", "Q-0007"] + random.Random(312).sample(pool, 40)
out = []
for q in pick:
    h = json.load(open(f"{L}/{q}.json"))["history"][-1]
    out.append({"qid": q, "question": Q.get(q, ""), "answer": h["answer"], "basis": h["basis"], "codes": h.get("codes"), "fix": h.get("fix"), "evidence": h.get("evidence")})
json.dump(out, open("sample_E312.json", "w"), indent=1, ensure_ascii=False)
print(len(out), len(nos), "No answers in the pool")
