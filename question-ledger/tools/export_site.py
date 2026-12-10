"""Export every question with its current answer for the public quality-control page.

Usage (run from question-ledger/):  python3 tools/export_site.py projects/mars-to-table <site_dir>
Writes <site_dir>/assets/data/questions.json and <site_dir>/files/question_ledger_questions_and_answers.csv.

Only the questions, the current answers and their review status leave the ledger. Planted decoy answers, review keys,
verdict files and packets are never read here. Run it on every release, after check_ledger.py.
AI safety gate not yet passed; human review required (DR-25)."""
import collections, csv, datetime, glob, json, os, sys

proj, site = sys.argv[1], sys.argv[2]
Q = [json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")]
status = json.load(open(os.path.join(proj, "ledger_status.json")))
release = status.get("release")

SOURCES = {  # [CL] plain names for the source texts the questions were taken from
    "DN-174028": "Engineering review checklist and iteration reviews (notes in Drive)",
    "CG-EVAL1": "Website analysis evaluation, part 1 (external AI review conversation)",
    "CG-EVAL2": "Website analysis evaluation, part 2 (external AI review conversation)",
    "DN-174939": "Engineering assurance platform, iteration 8: model assurance (notes in Drive)",
    "DN-174526": "Engineering assurance platform: execution and validation layer (notes in Drive)",
    "R05-CORE": "R-05 external review: core questions written for Mars to Table",
    "ADDED": "Added during the work, when an experiment or review found a question the list did not ask",
}
CODES = {"ND": "not defined", "MI": "missing information", "ME": "missing evidence", "CT": "contradiction", "MO": "model uncertainty",
         "MF": "model failure", "TF": "test failure", "NT": "not tested", "IN": "integration", "IF": "interface", "SF": "safety",
         "MA": "material", "PR": "production", "CO": "cost", "TI": "time", "RC": "regulatory or code", "CF": "configuration",
         "OP": "operational", "CY": "cyber or data", "UN": "unresolved"}
dash = lambda s: (s or "").replace("—", "–")

OI = {}
for p in (os.path.join(site, "assets/data/catalog.json"),):
    if os.path.exists(p):
        for r in json.load(open(p, encoding="utf-8"))["OpenItems"]["rows"]: OI[r[0]] = r[1]
reports = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(site, "reports/*.html"))}

rows, n_ans, n_rev, fixes, by_src = [], collections.Counter(), 0, collections.Counter(), collections.Counter()
for q in Q:
    p = os.path.join(proj, "answers", q["id"] + ".json")
    hist = json.load(open(p, encoding="utf-8"))["history"] if os.path.exists(p) else []
    cur = [h for h in hist if h.get("release") == release]
    h = cur[-1] if cur else None
    rv = h.get("review") if h else None
    ok = bool(rv and rv.get("verdict") == "agree")
    n_rev += ok
    if h: n_ans[h["answer"]] += 1
    if h and (h.get("fix") or "").startswith("OI-"): fixes[h["fix"]] += 1   # E-351: fix may be recorded as null on a Yes; this crash stopped publishing from E-346 to E-350
    by_src[q["src"]] += 1
    rec = {"id": q["id"], "q": dash(q["q"]), "src": q["src"], "h": dash(" › ".join(q.get("headings", [])[-2:]))}
    if q.get("added"): rec["add"] = q["added"]
    if h:
        rec.update({"a": h["answer"], "b": dash(h.get("basis", "")), "e": h.get("evidence", []), "n": len(hist)})
        if h["answer"] == "Yes": rec.update({"m": h.get("maturity", ""), "r": dash(h.get("reopen_if", ""))})
        else: rec.update({"c": h.get("codes", []), "f": h.get("fix", "")})
        fu = h.get("follow_up")   # E-314 (DR-100): the follow-up branch on a No answer
        if fu:
            ns = fu.get("next_step") or {}; wn = fu.get("why_not") or {}
            rec["fu"] = {"k": wn.get("kind", ""), "w": dash(wn.get("text", "")), "y": dash(fu.get("to_yes", "")), "s": dash(ns.get("action", "")), "o": dash(ns.get("who", "")),
                         "$": ns.get("costs_money", ""), "l": [l.get("id") for l in fu.get("links", []) if l.get("id")], "t": dash(fu.get("recheck_when", ""))}
        rec["rv"] = {"p": rv.get("packet"), "d": rv.get("date")} if ok else None
    rows.append(rec)

dec = [json.load(open(f)) for f in glob.glob(os.path.join(proj, "reviews/log/P*.json"))]  # counts only; no keys or decoy text
# 2026-12-03 (E-246): a two-model log lists each reviewer; every reviewer's reading of a decoy counts as one trial.
def _dk(d):
    if "reviewers" in d: return sum(r.get("decoys", 0) for r in d["reviewers"]), sum(r.get("caught", 0) for r in d["reviewers"])
    return d.get("decoys", 0), d.get("decoys_caught", 0)
DECOYS = {"planted": sum(_dk(d)[0] for d in dec), "caught": sum(_dk(d)[1] for d in dec), "packets": len(dec)}
_runs = sorted(glob.glob(os.path.join(proj, "reviews/runs/*.json")))
_looks = json.load(open(os.path.join(proj, "reviews/looks.json"))) if os.path.exists(os.path.join(proj, "reviews/looks.json")) else {}
_reopen = json.load(open(os.path.join(proj, "reviews/reopen.json"))) if os.path.exists(os.path.join(proj, "reviews/reopen.json")) else []
AUTO = {"runs": len(_runs), "last_run": os.path.basename(_runs[-1])[:-5] if _runs else None,
        "second_looks": sum(len(v) for v in _looks.values()), "answers_with_second_look": len(_looks),
        "reopened_open": sum(1 for x in _reopen if not x.get("closed"))}
used_oi = {r.get("f") for r in rows if r.get("f", "").startswith("OI-")} | {e for r in rows for e in r.get("e", []) if e.startswith("OI-")}
data = {"release": release, "exported": datetime.date.today().isoformat(), "check": status.get("verdict"),
        "counts": {"questions": len(Q), "answered": sum(n_ans.values()), "yes": n_ans["Yes"], "no": n_ans["No"], "na": n_ans["N/A"],
                   "reviewed": n_rev, "added": by_src["ADDED"]},
        "by_source": dict(by_src), "decoys": DECOYS, "automation": AUTO, "sources": SOURCES, "codes": CODES,
        "top_fixes": [[k, v] for k, v in fixes.most_common(15)], "all_fixes": [[k, v] for k, v in fixes.most_common()],
        "oi": {k: dash(OI[k]) for k in sorted(used_oi) if k in OI}, "reports": sorted(r for r in reports if r.startswith(("E-", "TP-", "DR-"))),
        "questions": rows}
os.makedirs(os.path.join(site, "assets/data"), exist_ok=True); os.makedirs(os.path.join(site, "files"), exist_ok=True)
json.dump(data, open(os.path.join(site, "assets/data/questions.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
with open(os.path.join(site, "files/question_ledger_questions_and_answers.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["# AI safety gate not yet passed; human review required (DR-25). Release " + str(release) + ". Answers by Claude; reviews by independent AI reviewers only."])
    w.writerow(["id", "question", "source", "context", "answer", "basis", "codes", "fix", "maturity", "reopen_if", "evidence", "blind_review_packet", "releases_on_record", "added_from", "why_still_no", "becomes_yes_when", "next_step", "look_again_when", "linked"])
    for r in rows:
        w.writerow([r["id"], r["q"], r["src"], r["h"], r.get("a", ""), r.get("b", ""), " ".join(r.get("c", [])), r.get("f", ""), r.get("m", ""), r.get("r", ""),
                    " ".join(r.get("e", [])), (r.get("rv") or {}).get("p", ""), r.get("n", 0), (r.get("add") or {}).get("origin", ""),
                    (r.get("fu") or {}).get("w", ""), (r.get("fu") or {}).get("y", ""), (r.get("fu") or {}).get("s", ""), (r.get("fu") or {}).get("t", ""), " ".join((r.get("fu") or {}).get("l", []))])
print("exported", len(rows), "questions;", data["counts"])
