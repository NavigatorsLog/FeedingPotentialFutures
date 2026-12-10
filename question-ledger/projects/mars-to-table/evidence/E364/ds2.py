"""E-364 design-basis scanner v2 (OI-494). Pairs each earlier-plan value with the same quantity on the bigger plan.
Usage: python3 ds2.py DRAWINGS_DIR SITE_DIR OUT.json [PAIRS_OUT.json]"""
import json, re, glob, os, sys, html
RS = "/home/claude/m2t_research"; REG = f"{RS}/E331/checker/registry_e331.json"
DR, SITE, OUT = sys.argv[1:4]; PAIRS_OUT = sys.argv[4] if len(sys.argv) > 4 else None

def leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f"{p}[{i}]")
    elif isinstance(o, (int, float)) and not isinstance(o, bool): yield p, float(o)

pairs, newfiles = [], []
# (A) re-run files in E340 and E344 paired with their originals by name
for f in sorted(glob.glob(f"{RS}/E340/*P10*.json") + glob.glob(f"{RS}/E344/*P10*.json")):
    b = os.path.basename(f); base = re.sub(r"_P10(_al|_E344|_e058fmt)?", "", b); m = re.search(r"[Ee](\d{3})", base)
    newfiles.append(f)
    if not m: continue
    orig = f"{RS}/E{m.group(1)}/{base}"
    if not os.path.exists(orig): continue
    O = dict(leaves(json.load(open(orig)))); N = dict(leaves(json.load(open(f))))
    for p, ov in O.items():
        if p in N and abs(ov - N[p]) > 0.005 * max(abs(N[p]), 1e-9): pairs.append({"old": ov, "new": N[p], "path": p, "old_src": os.path.relpath(orig, RS), "new_src": os.path.relpath(f, RS), "rule": "A"})
# (B) results files with sibling P9 and P10 sections
def sib(o, p=""):
    if isinstance(o, dict):
        if "P9" in o and "P10" in o: yield p, o["P9"], o["P10"]
        for k, v in o.items(): yield from sib(v, f"{p}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from sib(v, f"{p}[{i}]")
for f in sorted(glob.glob(f"{RS}/E*/results*.json")):
    try: d = json.load(open(f))
    except Exception: continue
    for p, a, b in sib(d):
        A = dict(leaves(a)); B = dict(leaves(b))
        for q, ov in A.items():
            if q in B and abs(ov - B[q]) > 0.005 * max(abs(B[q]), 1e-9): pairs.append({"old": ov, "new": B[q], "path": p + q, "old_src": os.path.relpath(f, RS) + " P9", "new_src": os.path.relpath(f, RS) + " P10", "rule": "B"})
        for q, nv in B.items(): pass
    # P10 sections are current values for the coincidence guard
    for p, a, b in sib(d): newfiles.append((f, b))

def sig(x):
    s = f"{abs(x):.10g}".replace(".", "").lstrip("0").rstrip("0"); return len(s) or 1
def forms(x, about=False):
    out = set()
    for dd in range(0, 4):
        r = round(x, dd)
        if r != 0 and sig(r) >= 3 and len(f"{abs(r):.{dd}f}".replace(".", "").lstrip("0")) >= 3: out.add(f"{r:.{dd}f}")
    if about and abs(x) >= 10:
        k = len(str(int(abs(x)))) - 2; out.add(f"{round(x, -k):.0f}")
    return out

# coincidence guard: current values
cur = []
for f in newfiles:
    if isinstance(f, tuple): cur += [v for _, v in leaves(f[1])]
    else: cur += [v for _, v in leaves(json.load(open(f)))]
for v in json.load(open(REG))["values"]:
    m = re.match(r"E-?(\d+)", str(v.get("src", "")))
    if m and int(m.group(1)) >= 213:
        try: cur.append(float(v["v"]))
        except Exception: pass
curf = set()
for c in cur:
    for dd in range(0, 4): curf.add(f"{round(c, dd):.{dd}f}")
key, keyab = {}, {}
for pr in pairs:
    for fm in forms(pr["old"]):
        if fm not in curf: key.setdefault(fm, []).append(pr)
    for fm in forms(pr["old"], about=True) - forms(pr["old"]):
        if fm not in curf: keyab.setdefault(fm, []).append(pr)

IDP = re.compile(r"(?:\b(?:E|OI|DR|Q|CQ|C|D|R|P|IR|DV|DC|SF|G|TP|PC|AQ)-?|HOLD\s*|HOLDs?\s|Rev\s|Phase\s)$")
EARLY = re.compile(r"earlier|\bP9\b|superseded|stays on|until re-?sized|HOLD 15[2-9]", re.I)
ABOUT = re.compile(r"(?:about|around|roughly|~)\s*$", re.I)
hits = []
def scan(where, line):
    for m in re.finditer(r"(?<![\d.,])\d[\d,]*\.?\d*(?![\d.])", line):
        tok = m.group(0); t = tok.replace(",", "").rstrip(".")
        if IDP.search(line[:m.start()]): continue
        c = key.get(t, [])
        if not c and ABOUT.search(line[:m.start()]): c = keyab.get(t, [])
        if c:
            seen = {}
            for x in c: seen[(x["path"], x["old_src"])] = x
            hits.append({"where": where, "token": tok, "line": line[:300], "labelled_earlier": bool(EARLY.search(line)),
                         "candidates": [{k: x[k] for k in ("path", "old", "old_src", "new", "new_src", "rule")} for x in list(seen.values())[:6]]})
for f in sorted(glob.glob(os.path.join(DR, "D-*.json"))):
    d = json.load(open(f))
    for t in d["texts"]:
        if t.get("role") != "titleblock": scan(d["sheet"], t["text"])
for f in sorted(glob.glob(os.path.join(SITE, "*.html"))):
    raw = open(f, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"<s>.*?</s>", " ", raw, flags=re.S); raw = re.sub(r"<style.*?</style>|<script.*?</script>", " ", raw, flags=re.S)
    txt = html.unescape(re.sub(r"<[^>]+>", "\n", raw))
    for line in [l.strip() for l in txt.split("\n") if l.strip()]: scan(os.path.basename(f), line)
grp = {}
for h in hits: grp.setdefault((h["where"], h["token"], h["line"]), h)
res = {"pairs": len(pairs), "pairs_A": sum(p["rule"] == "A" for p in pairs), "pairs_B": sum(p["rule"] == "B" for p in pairs), "keys": len(key), "about_keys": len(keyab), "hits": list(grp.values())}
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
if PAIRS_OUT: json.dump(pairs, open(PAIRS_OUT, "w"), indent=0)
print(json.dumps({k: v for k, v in res.items() if k != "hits"} | {"n_hits": len(grp), "labelled": sum(h["labelled_earlier"] for h in grp.values())}))
