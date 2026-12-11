"""E-377: re-answer the six answers in the reopen queue on their merits (blind-review reasons treated as data, each checked against the record)."""
import json
P = "projects/mars-to-table"; REL = "2026-12-10-RevFA-E-376"
KEEP = ("qid", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")
cur = lambda q: {k: v for k, v in json.load(open(f"{P}/answers/{q}.json"))["history"][-1].items() if k in KEEP and v is not None}
out = []
a = cur("Q-2105"); a["qid"] = "Q-2105"; assert a["fix"] == "OI-273"; a["fix"] = "OI-388"
a["evidence"] = list(a["evidence"]) + ["OI-388"]
a["basis"] += f" [Re-answered for release {REL} (E-377): after blind review P280 (both reviewers: OI-273 is the human code-and-qualification packet); checked: OI-388 closes relay setting holds 129 to 131 and verifies protection coordination by test, the gap named here; fix changed from OI-273 to OI-388; the No stands; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-1185"); a["qid"] = "Q-1185"; assert a["fix"] == "OI-260"; a["fix"] = "OI-249"
a["evidence"] = list(a["evidence"]) + [e for e in ("OI-249", "OI-251") if e not in a["evidence"]]
a["basis"] += f" [Re-answered for release {REL} (E-377): after blind review P283 (one reviewer: OI-260 is mostly done and is about writing tests); checked: OI-249 (timed trial of all 36 dishes to replace the assumed crew minutes) is the open item that measures task times, with OI-251 for the harvest tray carry; fix changed from OI-260 to OI-249; the No stands; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-1551"); a["qid"] = "Q-1551"; a["answer"] = "No"; a["codes"] = ["MI"]; a["fix"] = "OI-518"; a.pop("maturity", None); a.pop("reopen_if", None)
a["basis"] = (f"~~{a['basis']}~~ No study has evaluated deferring or removing nonessential capabilities. E-213 chose how much grown area to add to restore the grown-food margin (options at 52.5% and 51.5%), which adds capability rather than removing it, and OI-27 was the protein route decision, done as E-024, not a deferral. The load-shed tiers shed loads in a power loss; they are not a descoping study. OI-518 is opened for the study. "
              f"[Re-answered for release {REL} (E-377): after blind review P286 (both reviewers: the cited records do not show the evaluation claimed); checked and agreed; Yes changed to No; chosen by Claude [CL].]")
a["evidence"] = ["E-213", "OI-27", "OI-518"]; out.append(a)
a = cur("Q-3060"); a["qid"] = "Q-3060"; assert a["fix"] == "OI-285"; a["fix"] = "OI-380"
a["evidence"] = list(a["evidence"]) + ["OI-380"]
a["basis"] += f" [Re-answered for release {REL} (E-377): after blind review P287 (both reviewers: OI-285 is recovery times); checked: OI-380 asks to show O2, CO2 and pressure stay within limits in single and double failures, the gap named here; fix changed from OI-285 to OI-380; the No stands; chosen by Claude [CL].]"; out.append(a)
a = cur("Q-0056"); a["qid"] = "Q-0056"
a["basis"] = (f"~~{a['basis']}~~ Yes within the drawing set and release record: release.json names the release 2026-12-10-RevFA-E-376 and drawing revision FA, and every sheet of the set carries Rev FA dated 2026-12-10 in its title block. Two things a reader may take as different dates: D-450, the marked review decoy that is not part of the set, keeps its own 2026-11-24 date by design; and release.json's build time is given in UTC (built_utc), which can fall on the next calendar day. "
              f"[Re-answered for release {REL} (E-377): after blind review P288 (both reviewers: the date 2026-12-01 in the basis was stale); checked against the Rev FA sheet records and release.json; chosen by Claude [CL].]")
a["evidence"] = ["site/release.json", "site/drawings.html", "D-001", "D-450"]; out.append(a)
a = cur("Q-2786"); a["qid"] = "Q-2786"; a["answer"] = "No"; a["codes"] = ["MI"]; a["fix"] = "OI-494"; a.pop("maturity", None); a.pop("reopen_if", None)
a["basis"] = (f"~~{a['basis']}~~ Not for every value. Values drawn on the sheets are checked against a registry that names the result file and experiment each came from (E-331 checker, D10), and each experiment's scripts are frozen by hash. But of the catalog's 201 data values, 131 cite a literature source, 50 an experiment, 6 another record and 14 none, and an experiment number names the study, not the specific model or script version that produced the number; values on site pages are not traced at all. OI-494 asks for a report, before each release, of every drawn or published value and its basis. "
              f"[Re-answered for release {REL} (E-377): after blind review P288 (both reviewers: 'each catalog value names its experiment' is untrue); counts checked against the catalog; Yes changed to No; chosen by Claude [CL].]")
a["evidence"] = ["site/assets/data/catalog.json", "E-331", "OI-494"]; out.append(a)
open("/home/claude/m2t_research/E377/reanswer_queue.jsonl", "w").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n")
R = json.load(open(f"{P}/reviews/reopen.json")); n = 0
for x in R:
    if not x.get("closed") and x.get("qid") in {"Q-2105", "Q-1185", "Q-1551", "Q-3060", "Q-0056", "Q-2786"}: x["closed"] = {"date": "2026-12-10", "by": "re-answered in E-377; goes to blind review"}; n += 1
json.dump(R, open(f"{P}/reviews/reopen.json", "w"), indent=1, ensure_ascii=False); print(len(out), "closed", n)
