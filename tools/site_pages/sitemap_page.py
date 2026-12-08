"""Site map page (2026-12-03, Christopher: 'the site itself needs to be completely mapped with an easy site map').
Every line is read from the thing it describes: a page's own meta description, a drawing's own sheet title, a report's own
title, a file's own name and size. Nothing is summarized by hand, so the map cannot drift from the pages. Built after
every other page and report, so it lists what was actually written."""
import os, re, json, glob, html
import build as B
E = B.E; S = B.S

def meta(f):
    t = open(f, encoding="utf-8", errors="replace").read(8000)
    d = re.search(r'<meta name="description" content="([^"]*)"', t)
    ti = re.search(r"<title>(.*?)</title>", t, re.S)
    moved = re.search(r'http-equiv="refresh" content="0; url=([^"]+)"', t)
    return (html.unescape(ti.group(1)).split(" · ")[0].strip() if ti else os.path.basename(f),
            html.unescape(d.group(1)) if d else "", moved.group(1) if moved else None)

def size(f):
    n = os.path.getsize(f)
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{max(1, round(n / 1e3))} KB"

GROUPS = [("Start here", ["index.html", "why.html", "safety.html", "adopt.html"]),
          ("The three bases", ["moon.html", "mars.html", "earth.html"]),
          ("Food", ["menus.html", "menu-moon.html", "menu-mars.html", "menu-earth.html", "menu-data.html", "harvest.html"]),
          ("Drawings", ["drawings.html"]),
          ("Evidence and checking", ["claims.html", "quality.html", "readiness.html", "audit.html", "ledger.html", "answers.html", "library.html", "glossary.html"])]

def page_sitemap():
    pages = sorted(os.path.basename(f) for f in glob.glob(os.path.join(S, "*.html")) if os.path.basename(f) != "sitemap.html")
    listed = {p for _, ps in GROUPS for p in ps}
    rest = [p for p in pages if p not in listed]
    sec = []
    for name, ps in GROUPS + [("Other pages", rest)]:
        items = []
        for p in ps:
            f = os.path.join(S, p)
            if not os.path.exists(f): continue
            title, desc, moved = meta(f)
            if moved: items.append(f'<li><a href="{E(p)}">{E(p)}</a>: moved to <a href="{E(moved)}">{E(moved)}</a></li>'); continue
            items.append(f'<li><a href="{E(p)}"><b>{E(title)}</b></a>{(": " + E(desc)) if desc else ""}</li>')
        if items: sec.append(f'<h2>{E(name)}</h2><ul class="alu smap">{"".join(items)}</ul>')
    # drawings: one line per sheet, title from the sheet's own record (question-ledger evidence/drawings, E-248)
    rec = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "feedingpotentialfutures", "question-ledger", "projects", "mars-to-table", "evidence", "drawings")
    sheets = []
    for f in sorted(glob.glob(os.path.join(rec, "D-*.json"))):
        d = json.load(open(f)); sheets.append(f'<li><a href="drawings.html#{E(d["sheet"])}">{E(d["sheet"])}</a> {E(d.get("title") or "")}</li>')
    if sheets: sec.append(f'<h2>Every drawing sheet ({len(sheets)}, Rev {E(B.BASE["revision"])})</h2><p class="alu">Each opens on the drawings page. The full package is one PDF in the files list below.</p><ul class="alu smap cols">{"".join(sheets)}</ul>')
    reps = json.load(open(os.path.join(S, "assets/data/reports.json")))
    rl = "".join(f'<li><a href="reports/{E(r["id"])}.html">{E(r["id"])}</a> {E(re.sub(r"^" + re.escape(r["id"]) + r"[:. ]*", "", r["title"]).strip())}</li>' for r in reps)
    # E-295 (OI-274, Q-1225): report pages not in reports.json (decision records, registers, test procedure versions) were linked nowhere
    known = {r["id"] for r in reps}; other = []
    for f in sorted(glob.glob(os.path.join(S, "reports", "*.html"))):
        n = os.path.basename(f)[:-5]
        if n in known: continue
        ti = re.search(r"<title>(.*?)</title>", open(f, encoding="utf-8").read(), re.S)
        other.append(f'<li><a href="reports/{E(n)}.html">{E(n)}</a> {E(html.unescape(ti.group(1)).strip() if ti else "")}</li>')
    sec.append(f'<h2>Every report ({len(reps)})</h2><p class="alu"><s>Experiment reports (E-), decision records (DR-), review registers (R-), test procedure versions (TP-V) and registers, each as kept.</s> Experiment reports (E-), each as kept; the other report pages are listed in the next section (E-295).</p><ul class="alu smap cols">{rl}</ul>')
    if other: sec.append(f'<h2>Other reports and registers ({len(other)})</h2><p class="alu">Decision records, review registers, test procedure versions and safety packets kept as report pages.</p><ul class="alu smap cols">{"".join(other)}</ul>')
    fl = []
    for f in sorted(glob.glob(os.path.join(S, "files", "*"))):
        if os.path.isdir(f): continue
        fl.append(f'<li><a href="files/{E(os.path.basename(f))}">{E(os.path.basename(f))}</a> <span class="mute">({size(f)})</span></li>')
    sec.append(f'<h2>Files to download ({len(fl)})</h2><ul class="alu smap">{"".join(fl)}</ul><p class="alu">Superseded files are kept in <a href="files/superseded/index.html">files/superseded</a> (every superseded file listed there), never deleted.</p>')
    dl = []
    for f in sorted(glob.glob(os.path.join(S, "assets", "data", "*.json"))):
        dl.append(f'<li><a href="assets/data/{E(os.path.basename(f))}">{E(os.path.basename(f))}</a> <span class="mute">({size(f)})</span></li>')
    sec.append(f'<h2>Data behind the pages ({len(dl)})</h2><p class="alu">The pages read these files. They are the same numbers, in a form a program can use.</p><ul class="alu smap">{"".join(dl)}</ul>')
    sec.append('<h2>For search engines</h2><ul class="alu smap"><li><a href="sitemap.xml">sitemap.xml</a>: the machine-readable list of every page</li><li><a href="robots.txt">robots.txt</a>: every page may be listed</li></ul>')
    head = '<style>.smap li{margin:5px 0}.smap.cols{columns:2 340px;column-gap:32px}.smap.cols li{break-inside:avoid}</style>'
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">SITE MAP</span><h1 style="font-size:clamp(40px,5.5vw,68px)">Everything on this site</h1>
<p class="lede">Every page, drawing sheet, report and file, in one list. Each line is taken from the item itself: a page's own description, a sheet's own title, a report's own title.</p>
{"".join(sec)}</div></section>'''
    return B.shell("sitemap.html", "Site map", "Every page, drawing sheet, report and file on the Feeding Potential Futures site, in one list.", body, extra_head=head)
