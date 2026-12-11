"""OI-332 glossary completeness check (rule: m2t_research/GLOSS/rule_GLOSS.md). Recomputes the token inventory from the
built site and compares it with the data-tok rows of glossary.html. Independent of gloss_data.py: it reads only the page.
Usage: check_gloss.py SITE_DIR [--json out]"""
import re, glob, html, sys, json, os, collections
S = sys.argv[1]
def text(f):
    raw = open(f, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"<style.*?</style>|<script.*?</script>", " ", raw, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw)).split())
pre, acr = collections.Counter(), collections.Counter()
for f in glob.glob(os.path.join(S, "**", "*.html"), recursive=True):
    if os.path.basename(f) == "glossary.html": continue
    t = text(f)
    for m in re.findall(r"\b([A-Z]{1,5})-\d+", t): pre[m] += 1
    for m in re.findall(r"\b([A-Z][A-Z0-9&]{1,6})\b", t):
        if re.match(r"^[A-Z]\d+$", m): continue
        acr[m] += 1
g = open(os.path.join(S, "glossary.html"), encoding="utf-8").read()
rows = re.findall(r'<tr data-tok="([^"]*)" data-kind="(\w+)"', g)
P = {html.unescape(t) for t, k in rows if k == "prefix"}
A = {html.unescape(t) for t, k in rows if k == "abbr"}
X = {w for t, k in rows if k == "excluded" for w in html.unescape(t).split()}
miss_p = sorted(p for p, c in pre.items() if c >= 2 and p not in P)
miss_a = sorted(a for a, c in acr.items() if c >= 2 and a not in A and a not in X and a not in P)
res = dict(prefixes_used=sum(1 for c in pre.values() if c >= 2), tokens_used=sum(1 for c in acr.values() if c >= 2),
           missing_prefixes=miss_p, missing_tokens=miss_a, verdict="PASS" if not (miss_p or miss_a) else "FAIL")
print(json.dumps(res, indent=1))
if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
