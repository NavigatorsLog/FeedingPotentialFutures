"""E-343: re-record the 10 answers stopped because E-342's row and OI-439 were corrected; re-answer Q-0359 without the false claim."""
import json
P = "projects/mars-to-table"; REL = "2026-12-09-RevEN-E-343"; PREV = "2026-12-09-RevEN-E-342"
def prev(q): return [x for x in json.load(open(f"{P}/answers/{q}.json"))["history"] if x.get("release") == PREV][0]
K = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
out = []
for q in ["CQ-24", "Q-0063", "Q-0307", "Q-0316", "Q-1061", "Q-1072", "Q-1372", "Q-1606", "Q-1645"]:
    a = {k: v for k, v in prev(q).items() if k in K and v is not None}; a["qid"] = q
    a["basis"] += f" [Re-recorded for release {REL}: E-343 corrected a false claim in E-342's row and OI-439 (the commons panel converter is not drawn at 15.3 kW; D-205 shows 17.51 kW). This answer does not rest on that claim, so it is unchanged; chosen by Claude [CL].]"
    out.append(a)
a = {k: v for k, v in prev("Q-0359").items() if k in K and v is not None}; a["qid"] = "Q-0359"
old = "but the commons panel converter is still rated 15.3 kW against a feeder carrying 17.6 kW (HOLD 155, tracked under OI-262), so an omitted load is not yet ruled out."
assert a["basis"].count(old) == 1
a["basis"] = a["basis"].replace(old, "~~" + old + "~~ and D-205's panel converter table already carries that same commons load (PNL-C1 17.51 kW, DR-69), so no omitted or double-counted load is known. The converters are still sized on the earlier crop plan (HOLD 155), which is a re-size, not a boundary gap.")
a["basis"] += f" [Re-answered for release {REL} in E-343: my claim that the commons converter is rated 15.3 kW was false (E-150's converter-load output read as the drawn rating; D-205 prints 17.5 kW); without it the No had no remaining reason; matches Q-1061; chosen by Claude [CL].]"
a.update(answer="Yes", maturity="E1", reopen_if="A load is found counted in two subsystems or in none, or a published total is found whose rows and total disagree.")
a.pop("codes", None); a.pop("fix", None); a["evidence"] = list(dict.fromkeys(a["evidence"] + ["E-343"]))
out.append(a)
with open("/home/claude/m2t_research/E343/reanswer_E343.jsonl", "w") as f:
    for x in out: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("wrote", len(out))
