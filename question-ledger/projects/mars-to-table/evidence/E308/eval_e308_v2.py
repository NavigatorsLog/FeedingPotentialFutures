"""E-308 frozen evaluation, amendment 1 (2026-12-06, before any run): Christopher chose to publish without an
email address (DR-98 as amended), so R1 no longer requires a mailto link and R4 requires that no personal email
address appears at all. Usage: python3 eval_e308_v2.py <site_dir> <repo_dir> [--decoy]"""
import sys, os, re, glob, hashlib
site, repo = sys.argv[1], sys.argv[2]; decoy = "--decoy" in sys.argv
res = {}
pages = sorted(glob.glob(os.path.join(site, "*.html")))
foot = [p for p in pages if '<footer class="site">' in open(p).read()]
def ok_foot(t):
    f = t[t.find('<footer class="site">'):]
    return all(s in f for s in ("CC BY 4.0", "Apache-2.0", "chnavigator.netlify.app", "github.com/NavigatorsLog/FeedingPotentialFutures/issues", "DR-97", "DR-98"))
bad = [os.path.basename(p) for p in foot if not ok_foot(open(p).read())]
res["R1 every page with the site footer carries the licence, portfolio and issues links (%d pages; bad: %s)" % (len(foot), bad[:5])] = len(foot) > 20 and not bad
ref = hashlib.sha256(open("apache_reference.txt", "rb").read()).hexdigest()
lic = os.path.join(repo, "LICENSE")
res["R2 repository LICENSE is the unaltered Apache-2.0 text"] = os.path.exists(lic) and hashlib.sha256(open(lic, "rb").read()).hexdigest() == ref
ld = os.path.join(repo, "LICENSE-docs")
res["R2b repository LICENSE-docs names CC BY 4.0 and its legal code link"] = os.path.exists(ld) and "creativecommons.org/licenses/by/4.0" in open(ld).read()
idx = open(os.path.join(site, "index.html")).read()
m = re.search(r'<section id="start".*?</section>', idx, re.S)
block = m.group(0) if m else ""
if decoy: block += '<a href="no-such-page.html">x</a>'
links = [h for h in re.findall(r'href="([^"#]+)"', block) if not h.startswith(("http", "mailto"))]
missing = [h for h in links if not os.path.exists(os.path.join(site, h))]
res["R3 home 'Where to start' block names the four audiences and every local link resolves (missing: %s)" % missing[:5]] = bool(block) and all(w in block for w in ("reviewer", "researcher", "sponsor", "adopt")) and len(links) >= 8 and not missing
found = {}
for p in pages + glob.glob(os.path.join(site, "reports", "*.html")):
    for e in re.findall(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}", open(p, errors="ignore").read()):
        if not e.lower().endswith((".png", ".webp", ".jpg", ".svg")): found.setdefault(os.path.basename(p), set()).add(e.split("@")[1])
res["R4 privacy control: no email address appears on any page or report (pages with one, domains only: %s)" % sorted((k, sorted(v)) for k, v in found.items())[:6]] = not found
for k, v in res.items(): print(("PASS " if v else "FAIL ") + k)
print("ALL PASS" if all(res.values()) else "NOT ALL PASS")
