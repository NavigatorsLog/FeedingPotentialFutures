"""E-314: build writer input for batch numbers given. Usage: python3 stage_prep.py 1 2  -> /tmp/e314/Bnn/items.json and writer prompts."""
import json, sys, os
L = "/home/claude/feedingpotentialfutures/question-ledger"
O = json.load(open("order_E314.json")); batches = O["batches"] + [["Q-0751"]]   # batch 29: amendment
Q = {}
for l in open(f"{L}/ledger/questions.jsonl"):
    d = json.loads(l); Q[d["id"]] = d.get("q", "")
for x in json.load(open(f"{L}/ledger/core_questions.json")) if isinstance(json.load(open(f"{L}/ledger/core_questions.json")), list) else json.load(open(f"{L}/ledger/core_questions.json")).get("questions", []):
    if isinstance(x, dict) and "id" in x: Q.setdefault(x["id"], x.get("q", ""))
tpl = open("writer_template.md").read()
for b in map(int, sys.argv[1:]):
    d = f"/tmp/e314/B{b:02d}"; os.makedirs(d, exist_ok=True); items = []
    for q in batches[b - 1]:
        h = json.load(open(f"{L}/projects/mars-to-table/answers/{q}.json"))["history"][-1]
        if h["answer"] != "No": continue
        items.append({"qid": q, "question": Q.get(q, ""), "basis": h["basis"], "codes": h.get("codes"), "fix": h.get("fix"), "evidence": h.get("evidence")})
    json.dump(items, open(f"{d}/items.json", "w"), indent=1, ensure_ascii=False)
    open(f"{d}/WRITER.md", "w").write(tpl.replace("{ITEMS}", f"{d}/items.json").replace("{REPO}", "/tmp/rt_W").replace("{OUT}", f"{d}/followups.json"))
    print(f"B{b:02d}", len(items))
