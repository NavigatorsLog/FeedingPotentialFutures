"""E-297 (OI-274 counting rule; ledger CQ-02, Q-1717). Computes each registry count from the data files and lists every
stated count on top-level pages that differs. Rule: m2t_research/E297/prereg_E297.md. Usage: check_counts.py SITE [--json OUT]"""
import re, glob, html, json, os, sys
S = sys.argv[1]
def J(p): return json.load(open(os.path.join(S, p), encoding="utf-8"))
cat = J("assets/data/catalog.json"); q = J("assets/data/questions.json"); qq = q["questions"] if isinstance(q, dict) and "questions" in q else q
rel = J("release.json")
TOT = {
 "experiment": len(cat["Experiments"]["rows"]), "claim": len(cat["Claims"]["rows"]), "open item": len(cat["OpenItems"]["rows"]),
 "source": len(cat["Sources"]["rows"]), "requirement": len(cat["Requirements"]["rows"]), "data value": len(cat["DataValues"]["rows"]),
 "decision": len(J("assets/data/decisions.json")), "decision record": len(J("assets/data/decisions.json")),
 "question": len(qq), "answer": sum(1 for x in qq if x.get("a")), "drawing sheet": rel["drawing_sheets"], "sheet": rel["drawing_sheets"],
 "hold": rel["holds"]["numbered"], "engineering drawing": rel["drawing_sheets"], "engineering sheet": rel["drawing_sheets"], "engineering drawing sheet": rel["drawing_sheets"], "document": len(rel.get("documents", [])),
}
NOUN = r"(experiments?|claims?|open items?|sources?|requirements?|data values?|decision records?|decisions?|questions?|answers?|engineering drawing sheets?|engineering drawings?|engineering sheets?|drawing sheets?|sheets?|holds?|documents?)"
def text(f):
    raw = open(f, encoding="utf-8").read()
    # blind review P399 (2026-12-29): "All 29 engineering drawings" stood in a page description and on the site map, unseen
    raw = re.sub(r'<meta name="description" content="([^"]*)">', r" \1 ", raw); raw = re.sub(r"\b(\d+)-sheet drawing package", r"\1 sheets, drawing package", raw)
    raw = re.sub(r"<style.*?</style>|<script.*?</script>|<s>.*?</s>|<del>.*?</del>", " ", raw, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw)).split())
out = []
for f in sorted(glob.glob(os.path.join(S, "*.html"))):
    t = text(f)
    for m in re.finditer(r"(?<![\w.,-])(\d{1,3}(?:,\d{3})+|\d+)\s+" + NOUN + r"\b", t):
        n = int(m.group(1).replace(",", "")); noun = m.group(2)
        key = re.sub(r"s$", "", noun) if not noun.endswith("ss") else noun
        if TOT.get(key) == n: continue
        out.append(dict(page=os.path.basename(f), n=n, noun=key, total=TOT.get(key), ctx=t[max(0, m.start() - 90):m.end() + 50]))
res = dict(totals=TOT, listed=len(out), items=out)
print(json.dumps(dict(totals=TOT, listed=len(out)), indent=1))
if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1, ensure_ascii=False)
