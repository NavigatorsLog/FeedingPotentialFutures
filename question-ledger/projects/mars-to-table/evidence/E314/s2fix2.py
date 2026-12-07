"""E-314 stage 2: answers sent back by ledger blind review P208, corrected after checking each claim against the record."""
import json, copy, importlib.util as u
s = u.spec_from_file_location("f", "/home/claude/m2t_research/E314/s2fix.py")
A = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers"
def cur(q):
    h = json.load(open(f"{A}/{q}.json"))["history"][-1]
    a = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts")}
    for k in ("codes", "maturity", "stage", "reopen_if", "fix", "follow_up"):
        if h.get(k) is not None: a[k] = copy.deepcopy(h[k])
    return a
OUT = []
a = cur("Q-1667"); old = "but DR-46 room size still rests on the stale E-096 (OI-261)"
assert old in a["basis"]
a["basis"] = a["basis"].replace(old, f"~~{old}~~ but E-096's community room result (131 people) is stale because it used the room before DR-46 shortened it, and it is not rerun (OI-261), and no record lists which decisions cite a stale computation (OI-274 impact list);")
a["basis"] += " [Basis and follow-up corrected after ledger blind review P208 (one reviewer: the dependency was backwards; DR-46 does not rest on E-096, E-096 is stale against DR-46); chosen by Claude [CL].]"
fu = a["follow_up"]; fu["why_not"]["text"] = "OI-261 is open: E-096's community room result predates DR-46's shorter rooms and is not rerun, and no impact list shows what cites it."
fu["to_yes"] = "E-096 is rerun on the DR-46 room size, and a list names every decision or claim that cited the old result, each restated or confirmed."
fu["next_step"]["action"] = "Rerun E-096 on the DR-46 room size as OI-261 states, then search the site and catalog for its 131-person result and list each place that cites it [CL]."
OUT.append(a)
a = cur("Q-2693"); old = "Time to the cold limit after heat loss is calculated (E-196); time to the hot limit after cooling loss is not."
assert old in a["basis"]
a["basis"] = a["basis"].replace(old, f"~~{old}~~ Time to the cold limit after heat loss is calculated (E-196), and the spine's air-only warm-up to 40 degC after habitat cooling loss is about 34 min (E-169 R2); time to the hot limit after cooling loss is not calculated for the growth rooms or every space.")
a["evidence"] = list(dict.fromkeys(a["evidence"] + ["E-169"]))
a["basis"] += " [Basis and follow-up corrected after ledger blind review P208 (both reviewers: E-169 R2 computes the spine warm-up); chosen by Claude [CL].]"
fu = a["follow_up"]; fu["why_not"]["text"] = "The time to the cold limit is calculated (E-196) and the spine's warm-up is computed (E-169 R2: about 34 min to 40 degC), but no hot-limit time exists for the growth rooms or every space; OI-382 asks for it."
fu["links"].insert(2, {"id": "E-169", "why": "spine warm-up after cooling loss"})
OUT.append(a)
a = cur("Q-1884"); oldfix = a["fix"]; a["fix"] = "OI-347"
a["basis"] += f" [Fix changed from {oldfix} to OI-347 after ledger blind review P208 (one reviewer: {oldfix} is the Earth-twin capability plan, while the first tests need no twin; OI-347 asks to run the first tests); chosen by Claude [CL].]"
fu = a["follow_up"]; fu["links"] = [{"id": "OI-347", "why": "test priority and first runs"}] + [l for l in fu["links"] if l["id"] != "OI-347"]
fu["recheck_when"] = "The first record is added to tp_runs.json or hardware_built.json, or OI-347 changes status."
OUT.append(a)
a = cur("Q-1739")
_b = a["basis"].split(" [", 1); a["basis"] = "~~" + _b[0] + "~~ " + ("[" + _b[1] + " " if len(_b) > 1 else "") + "Yes, not ruled out: each blind packet carries planted wrong answers and is accepted only if both reviewers catch every one, but the early catch record probably flatters the reviewers (OI-320), reviewers have shared a session and a verdict folder so one could copy another (OI-320 item 4), reviewer independence is not yet evaluated (OI-316), and human reviews have no such check. [Answer changed from No to Yes after ledger blind review P208 (both reviewers: for this question No means ruled out, and the record does not rule it out); chosen by Claude [CL].]"
a["answer"] = "Yes"; a["codes"] = ["ME"]; a["fix"] = "OI-316"
for k in ("maturity", "reopen_if", "follow_up"): a.pop(k, None)
OUT.append(a)
with open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/batches/b_E314_S2fix2.jsonl", "w") as f:
    for x in OUT: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(OUT))
