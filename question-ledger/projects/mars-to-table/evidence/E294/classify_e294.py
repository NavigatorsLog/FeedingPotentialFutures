"""E-294 Part B classifier (prereg_E294.md). Usage: classify_e294.py ITEMS.json SITE_DIR OUT.json"""
import json, re, sys, os, html, glob
items_f, S, out_f = sys.argv[1:4]
items = json.load(open(items_f)); items = items["D10S"]["items"] if isinstance(items, dict) else items
def strip(t): return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>|<script.*?</script>", " ", t, flags=re.S))).split())
TXT = {}
for f in glob.glob(os.path.join(S, "reports", "*.html")):
    TXT[os.path.basename(f)[:-5]] = strip(open(f, encoding="utf-8").read())
for d in json.load(open(os.path.join(S, "assets/data/decisions.json"))):
    TXT[d["id"]] = " ".join(str(d.get(k, "")) for k in ("title", "text", "basis_note"))
cat = json.load(open(os.path.join(S, "assets/data/catalog.json")))
for t in cat.values():
    for r in t["rows"]: TXT.setdefault(str(r[0]), " ".join(map(str, r)))
NUM = re.compile(r"(?<![\w.])\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.])\d+(?:\.\d+)?")
def nums(t): return {float(m.replace(",", "")) for m in NUM.findall(t)}
NS = {k: nums(v) for k, v in TXT.items()}
def val(tok): return float(tok.replace(",", ""))
res = []
for it in items:
    v = val(it["tok"]); srcs = it.get("src") or []
    hit = [s for s in srcs if s in NS and v in NS[s]]
    if hit: cls, where = "A1", hit
    else:
        other = sorted(k for k, ns in NS.items() if v in ns and k not in srcs and not k.startswith("D-"))
        cls, where = ("B", other[:5]) if other else ("C", [])
    res.append(dict(it, cls=cls, where=where, src_has_text=[s for s in srcs if s in TXT]))
from collections import Counter
print(json.dumps(Counter(r["cls"] for r in res)))
json.dump(res, open(out_f, "w"), indent=1)
