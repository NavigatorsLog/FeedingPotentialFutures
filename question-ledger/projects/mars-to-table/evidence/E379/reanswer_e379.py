"""E-379: re-answer the two answers both reviewers disagreed with in P293 (Q-3187, Q-2321); reasons checked against the record first."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevFB-E-378"
last = lambda q: json.load(open(f"{P}/answers/{q}.json"))["history"][-1]
out = []
h = last("Q-3187"); old = h["basis"]
assert old.startswith("No for the survival supply") and h["answer"] == "No"
out.append({"qid": "Q-3187", "answer": "Yes",
 "basis": f"~~{old}~~ Yes, at the source. D-210 draws ESB-01 and ESB-02 each with its own transfer switch, breaker and ride-through battery, but both are fed from the same two sources, MDP-01 and BKP-HAB; DR-16 gives each bus its own switch, not its own source. E-065 checked single failures only (0 of 43 break a module), and each ride-through battery carries its bus for about 1 h (E-154), so a fault that takes out MDP-01 and BKP-HAB together, or one shared upstream fault, is not ruled out. OI-128 asks that BKP-HAB not be lost with the same reactor or bus fault, and OI-267 asks for the shared-power common-cause review; both are open. [Re-answered for release {REL}: after blind review P293 (both reviewers: D-210 shows both buses fed from MDP-01 and BKP-HAB, and E-065 checked single failures only); checked against D-210, DR-16, E-065 and E-154 and agreed; the earlier answer's own reopen condition (the two buses sharing a source) is met; answer changed from No to Yes; fix OI-128; chosen by Claude [CL].]",
 "evidence": ["D-210", "DR-16", "E-065", "E-154", "OI-128", "OI-267"], "facts": [], "codes": ["SF", "UN"], "fix": "OI-128"})
h = last("Q-2321"); old = h["basis"]
assert old == "Not ruled out: reserve composition and storage needs are not specified." and h["fix"] == "OI-296"
out.append({"qid": "Q-2321", "answer": "Yes",
 "basis": f"~~{old}~~ Not ruled out, though not planned. The reserve is about 2.0 t of Earth food (DR-36), and E-099 found a 20% rotation at each crew handover workable for foods with a 3-year shelf life, which points to shelf-stable food. No record sets the storage temperature or conditions for the reserve, so a need for cooling is not ruled out. OI-301 asks for the reserve's sufficiency, shelf life and storage conditions. [Re-answered for release {REL}: after blind review P293 (both reviewers: OI-296 is about rebuilding the reserve after a failure, not how it is stored; OI-301 fits); checked and agreed; evidence added (DR-36, E-099); fix changed from OI-296 to OI-301; the Yes stands; chosen by Claude [CL].]",
 "evidence": ["DR-36", "E-099", "OI-301"], "facts": [], "codes": ["MI"], "fix": "OI-301"})
open("/home/claude/m2t_research/E379/reanswer_e379.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n")
R = json.load(open(f"{P}/reviews/reopen.json")); n = 0
for x in R:
    if not x.get("closed") and x.get("qid") in {"Q-3187", "Q-2321"}: x["closed"] = {"date": "2026-12-10", "by": "re-answered in E-379; goes to blind review"}; n += 1
json.dump(R, open(f"{P}/reviews/reopen.json", "w"), indent=1, ensure_ascii=False); print(len(out), "closed", n)
