"""E-313 hunter v1. Usage: python3 hunt_E313.py <repo root> <out.json>
Scans live pages, drawing sheet text, current ledger answers and catalog records for superseded values in memory_E313.json.
Tolerated: text inside <s>...</s> or ~~...~~; files under any superseded/ folder or named *superseded*. site/reports and catalog
Experiments rows and decision records are scanned but classed 'historical'. A hit whose window says it is on the earlier basis is 'disclosed'."""
import json, re, sys, os, glob, html, subprocess
ROOT, OUT = sys.argv[1], sys.argv[2]
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory_E313.json")))
PAT = [(e["id"], re.compile(e["pattern"], re.I)) for e in M["entries"]]; DIS = re.compile(M["disclosed_if"], re.I)
def clean_html(t):
    t = re.sub(r"<s>.*?</s>", " ", t, flags=re.S | re.I); t = re.sub(r"~~.*?~~", " ", t, flags=re.S)
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I); t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))
def clean_txt(t): t = re.sub(r"~~.*?~~", " ", t, flags=re.S); return re.sub(r"\s+", " ", t)
hits = []
def scan(place, text, cls):
    for mid, p in PAT:
        for m in p.finditer(text):
            w = text[max(0, m.start() - 160): m.end() + 160]
            hits.append({"place": place, "memory": mid, "class": cls if cls == "historical" else ("disclosed" if DIS.search(w) else "live"), "match": m.group(0), "window": w})
def tolerated(path): return "superseded" in path.lower()
S = os.path.join(ROOT, "site")
for f in sorted(glob.glob(os.path.join(S, "**", "*.html"), recursive=True)):
    r = os.path.relpath(f, ROOT)
    if tolerated(r): continue
    scan(r, clean_html(open(f, errors="ignore").read()), "historical" if "/reports/" in f else "live")
for f in sorted(glob.glob(os.path.join(S, "drawings", "D-*.pdf"))):
    r = os.path.relpath(f, ROOT)
    if tolerated(r): continue
    t = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
    scan(r, clean_txt(t), "live")
A = os.path.join(ROOT, "question-ledger", "projects", "mars-to-table", "answers")
for f in sorted(glob.glob(os.path.join(A, "*.json"))):
    h = json.load(open(f))["history"][-1]; scan("ledger:" + h["qid"], clean_txt(h.get("basis", "")), "live")
C = json.load(open(os.path.join(S, "assets", "data", "catalog.json")))
for k, v in C.items():
    if not (isinstance(v, dict) and "rows" in v): continue
    for row in v["rows"]:
        scan(f"catalog:{row[0]}", clean_txt(" ".join(map(str, row))), "historical" if k == "Experiments" else "live")
D = os.path.join(S, "assets", "data", "decisions.json")
if os.path.exists(D):
    for e in json.load(open(D)): scan(f"decision:{e['id']}", clean_txt(e.get("title", "") + " " + e.get("text", "")), "historical")
json.dump({"n": len(hits), "hits": hits}, open(OUT, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(json.dumps({"n": len(hits), "by_class": Counter(h["class"] for h in hits), "places_live": len({h["place"] for h in hits if h["class"] == "live"})}))
