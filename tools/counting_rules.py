"""E-297 (OI-274; CQ-02): the written counting rule for every public count. Used by the release gate (release.json
counting_rules) and the glossary page. tools/check_counts.py recomputes the same counts independently and checks the pages."""
import json, os
RULES = [
 ("experiments", "rows in the catalog Experiments table, E-001 to the latest; none skipped; corrected and withdrawn results stay in the count", lambda d: len(d["cat"]["Experiments"]["rows"])),
 ("claims", "rows in the catalog Claims table, struck claims included (the 20 public claims on claims.html are a separate set, PC-01 to PC-20)", lambda d: len(d["cat"]["Claims"]["rows"])),
 ("open items", "rows in the catalog OpenItems table, closed and addressed ones included; 'still open' is a separate figure", lambda d: len(d["cat"]["OpenItems"]["rows"])),
 ("sources", "rows in the catalog Sources table", lambda d: len(d["cat"]["Sources"]["rows"])),
 ("requirements", "rows in the catalog Requirements table", lambda d: len(d["cat"]["Requirements"]["rows"])),
 ("data values", "rows in the catalog DataValues table", lambda d: len(d["cat"]["DataValues"]["rows"])),
 ("decisions (decision records)", "entries in decisions.json, superseded ones included", lambda d: len(d["dec"])),
 ("questions", "entries in questions.json (the question ledger), added questions included", lambda d: len(d["q"])),
 ("answers", "questions with a current answer (Yes, No or N/A) for the release", lambda d: sum(1 for x in d["q"] if x.get("a"))),
 ("drawing sheets", "sheets in the current drawing package", lambda d: d["rel"].get("drawing_sheets")),
 ("holds", "numbered holds, HOLD 1 to the last, resolved ones included; 'open' and 'resolved' are separate figures", lambda d: d["rel"].get("holds", {}).get("numbered")),
 ("documents", "files listed in release.json documents (every file served except machine files and page assets, E-295)", lambda d: len(d["rel"].get("documents", []))),
 ("drawing questions", "entries in files/drawing_questions.json, the drawing question bank (DR-103), DQ-001 to the last; a separate set from the question ledger's questions, so pages name it as drawing questions or the drawing question bank (2026-12-08)", lambda d: len(d["dq"]["questions"]) if d.get("dq") else None),
]
DESIGN = "Design figures (crew of 15, 500 sols or 513.75 days on Mars, 36 dishes, a 14-sol menu) are design choices, not counts of records."
def compute(site, rel=None):
    J = lambda p: json.load(open(os.path.join(site, p), encoding="utf-8"))
    q = J("assets/data/questions.json"); q = q["questions"] if isinstance(q, dict) and "questions" in q else q
    if rel is None:
        rel = J("release.json") if os.path.exists(os.path.join(site, "release.json")) else {}
    d = dict(cat=J("assets/data/catalog.json"), dec=J("assets/data/decisions.json"), q=q, rel=rel,
             dq=J("files/drawing_questions.json") if os.path.exists(os.path.join(site, "files/drawing_questions.json")) else None)
    return [dict(count=n, rule=r, value=f(d)) for n, r, f in RULES]
