"""Every place on the site that names the current drawing revision or the number of sheets, set or checked in one go.
python3 tools/set_page_labels.py [ROOT] [--check]   --check changes nothing and fails if something would change.
Written 2026-12-31/2027-01-01 after blind readers found old labels twice: first on the home page, then on the drawings page, the three base pages and the site map. AI safety gate not yet passed; human review required (DR-25).

What it sets: the heading and every caption of a sheet; "drawings now Rev X"; the site map's list of sheets and of reports with their counts; the glossary's last revision letter; and small cards on the Moon, Mars and Earth pages for sheets that the drawings page marks for that base."""
import glob, html, json, os, re, sys
A = [a for a in sys.argv[1:] if not a.startswith("--")]; R = A[0] if A else "."; CHECK = "--check" in sys.argv; S = os.path.join(R, "site")
rel = json.load(open(os.path.join(S, "release.json"), encoding="utf-8")); REV, N = rel["drawing_revision"], rel["drawing_sheets"]; read = lambda p: open(p, encoding="utf-8").read(); E = lambda t: html.escape(t, quote=False)
D = read(os.path.join(S, "drawings.html")); ART = {m.group(1): m.group(0) for m in re.finditer(r'<article class="dx" id="(D-\d{3})">.*?</article>', D, re.S)}; fails = []
if len(ART) != N: fails.append(f"drawings.html explains {len(ART)} sheets, release.json says {N}")
def small(sid):
    a = ART[sid]; link = re.search(r'<a class="sheet".*?</a>', a, re.S).group(0); what = re.search(r"<b>What it is\.</b>\s*(.*?)</p>", a, re.S); return f'<div class="dx small" id="{sid}">{link}<p class="alu">{what.group(1).strip() if what else ""}</p></div>'
def page(name, t):
    t = re.sub(r"(<div class=\"cap\"><b>D-\d{3} · Rev )[A-Z]{1,2}(</b>)", rf"\g<1>{REV}\2", t); t = re.sub(r"DRAWINGS · REV [A-Z]{1,2}", f"DRAWINGS · REV {REV}", t); t = re.sub(r"drawings now Rev [A-Z]{1,2}\b", f"drawings now Rev {REV}", t); t = re.sub(r"the current set is Rev [A-Z]{1,2}, not yet compared", f"the current set is Rev {REV}, not yet compared", t)
    if name == "glossary.html": t = re.sub(r"Rev CU to Rev [A-Z]{1,2},", f"Rev CU to Rev {REV},", t)
    if name in ("moon.html", "mars.html", "earth.html"):
        have = set(re.findall(r'<div class="cap"><b>(D-\d{3}) · Rev', t)); new = [s for s in sorted(ART) if f'chip loc-{name[:-5]}"' in ART[s] and s not in have]
        if new:
            i = [m.end() for m in re.finditer(r'<div class="dx small" id="D-\d{3}">.*?</p></div>', t, re.S)][-1]; t = t[:i] + "".join(small(s) for s in new) + t[i:]
    if name == "sitemap.html":
        li = "".join(f'<li><a href="drawings.html#{s}">{s}</a> {E(html.unescape(re.search(r"<h3>" + s + r":\s*(.*?)</h3>", ART[s]).group(1)))}</li>' for s in sorted(ART))
        t = re.sub(r"(<h2>)Every drawing sheet \(\d+, Rev [A-Z]{1,2}\)(</h2><p class=\"alu\">[^<]*</p><ul class=\"alu smap cols\">).*?(</ul>)", lambda m: f"{m.group(1)}Every drawing sheet ({N}, Rev {REV}){m.group(2)}{li}{m.group(3)}", t, count=1, flags=re.S)
        for head in ("Every report", "Other reports and registers"):
            m = re.search(rf"<h2>{head} \((\d+)\)</h2>.*?<ul[^>]*>(.*?)</ul>", t, re.S)
            if m: t = t[:m.start()] + m.group(0).replace(f"{head} ({m.group(1)})", f"{head} ({m.group(2).count('<li>')})", 1) + t[m.end():]
        gone = [os.path.basename(p) for p in glob.glob(os.path.join(S, "reports", "*.html")) if f'href="reports/{os.path.basename(p)}"' not in t]; fails.extend(f"sitemap.html does not list reports/{g}" for g in gone)
    return t
ch = []
for p in sorted(glob.glob(os.path.join(S, "*.html"))):
    t = read(p); u = page(os.path.basename(p), t)
    if u != t:
        ch.append(os.path.basename(p))
        if not CHECK: open(p, "w", encoding="utf-8").write(u)
    for r in set(re.findall(r"· (?:Rev|REV) ([A-Z]{1,2})\b", re.sub(r"<s>.*?</s>", "", u, flags=re.S))) - {REV}: fails.append(f"{os.path.basename(p)}: a label still says Rev {r}")
    for n, r in set(re.findall(r"\((\d+)(?: sheets)?, Rev ([A-Z]{1,2})\)", re.sub(r"<s>.*?</s>", "", u, flags=re.S))): (n, r) == (str(N), REV) or fails.append(f"{os.path.basename(p)}: a label still says {n} sheets, Rev {r}")
# the day: baseline.json kept 2026-12-31 through eight releases, and the footers kept the day before on a new day (blind reviews P502 and P506, 2027-01-02)
DAY = rel["release"][:10]; p = os.path.join(S, "assets", "data", "baseline.json"); b = json.loads(read(p))
if b.get("updated") != DAY:
    ch.append("baseline.json"); b["updated"] = DAY
    if not CHECK: open(p, "w", encoding="utf-8").write(json.dumps(b, indent=1, ensure_ascii=False))
for p in sorted(glob.glob(os.path.join(S, "*.html"))):
    t = read(p); u = re.sub(r"(Drawings Rev [A-Z]{1,2} \(\d+ sheets\), )\d{4}-\d{2}-\d{2}", rf"\g<1>{DAY}", t)
    if u != t:
        ch.append(os.path.basename(p) + " (day)")
        if not CHECK: open(p, "w", encoding="utf-8").write(u)
bad = bool(fails or CHECK and ch); print("page labels everywhere:", "FAIL" if bad else "PASS", "would change" if CHECK else "changed", ch, fails); sys.exit(bad)
