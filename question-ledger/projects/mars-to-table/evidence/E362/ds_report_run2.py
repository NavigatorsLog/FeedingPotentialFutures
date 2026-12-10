"""E-362 run 2 (post hoc: identifier numbers skipped). design-basis consistency report (OI-494). Usage: python3 ds_report.py REGISTRY DRAWINGS_DIR SITE_DIR OUT.json"""
import json, re, glob, os, sys, html
REG, DR, SITE, OUT = sys.argv[1:5]
V = json.load(open(REG))["values"]
def norm(lbl):
    parts = lbl.strip(".").split("."); out = []; skip = True
    for p in parts:
        if skip and ("P10" in p or p in ("R1", "R2", "totals", "partA", "modules")): continue
        skip = False; out.append(p)
    return ".".join(out)
def srcn(s):
    m = re.match(r"E-?(\d+)", s); return int(m.group(1)) if m else None
by = {}
for v in V:
    try: x = float(v["v"])
    except Exception: continue
    n = srcn(v["src"])
    if n is None: continue
    by.setdefault(norm(v["what"]), []).append((n, x, v["src"], v["what"]))
sup = []; current = []
for lbl, rows in by.items():
    srcs = {r[0] for r in rows}
    newest = max(srcs); cur = [r for r in rows if r[0] == newest]
    if len({round(r[1], 6) for r in cur}) > 1: continue          # ambiguous label at the newest source: skip
    cv = cur[0][1]; current.append(cv)
    for r in rows:
        if r[0] < newest and abs(r[1] - cv) > 0.005 * max(abs(cv), 1e-9):
            sup.append({"label": lbl, "old": r[1], "old_src": r[2], "new": cv, "new_src": cur[0][2]})
for v in V:
    try: current.append(float(v["v"]))
    except Exception: pass
def sig(x): s = f"{x:.6g}".replace("-", "").replace(".", "").lstrip("0"); return len(s)
def forms(x):
    return {f"{x:.{d}f}" for d in range(0, 4) if sig(round(x, d)) >= 3}
curset = {f"{c:.{d}f}" for c in current if not any(abs(c - s["old"]) < 1e-12 for s in sup) for d in range(0, 4)}
key = {}
for s in sup:
    for f in forms(s["old"]):
        if f in curset: continue
        key.setdefault(f, []).append(s)
EARLY = re.compile(r"earlier|\bP9\b|stays on|superseded|until re-?sized|previous|old basis", re.I)
IDP = re.compile(r"(?:\b(?:E|OI|DR|Q|CQ|C|D|R|P|IR|DV|DC|SF|G)-?|HOLD\s*|HOLDs?\s|Rev\s|Phase\s)$")
hits = []
def scan(where, line):
    for m in re.finditer(r"(?<![\d.,])\d[\d,]*\.?\d*(?![\d.])", line):
        tok = m.group(0)
        if IDP.search(line[:m.start()]): continue   # run 2: skip identifier numbers (E-245, OI-233, HOLD 155)
        t = tok.replace(",", "").rstrip(".")
        if t in key:
            for s in key[t]: hits.append({"where": where, "token": tok, "line": line[:300], "labelled_earlier": bool(EARLY.search(line)), **s})
for f in sorted(glob.glob(os.path.join(DR, "D-*.json"))):
    d = json.load(open(f))
    for t in d["texts"]: scan(d["sheet"], t["text"])
for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
    raw = open(f, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"<s>.*?</s>", " ", raw, flags=re.S); raw = re.sub(r"<style.*?</style>|<script.*?</script>", " ", raw, flags=re.S)
    txt = html.unescape(re.sub(r"<[^>]+>", "\n", raw))
    for line in [l.strip() for l in txt.split("\n") if l.strip()]: scan(os.path.basename(f), line)
# one record per (where, token, line), keeping every candidate label
grp = {}
for h in hits:
    k = (h["where"], h["token"], h["line"]); grp.setdefault(k, {"where": h["where"], "token": h["token"], "line": h["line"], "labelled_earlier": h["labelled_earlier"], "candidates": []})
    grp[k]["candidates"].append({x: h[x] for x in ("label", "old", "old_src", "new", "new_src")})
res = {"superseded_values": len(sup), "distinctive_keys": len(key), "hits": list(grp.values())}
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print(json.dumps({"superseded_values": len(sup), "distinctive_keys": len(key), "hits": len(grp), "on_sheets": sum(1 for g in grp.values() if g["where"].startswith("D-")), "labelled_earlier": sum(g["labelled_earlier"] for g in grp.values())}))
