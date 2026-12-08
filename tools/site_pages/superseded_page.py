"""E-295 (OI-274, Q-1225): an index page for files/superseded/, because Netlify serves no folder listings,
so the 73 superseded files were unreachable from any link. Claude [CL], 2026-12-05."""
import os, glob, html
import build as B
def page_superseded():
    d = os.path.join(B.S, "files", "superseded"); E = html.escape
    rows = []
    for f in sorted(glob.glob(os.path.join(d, "*"))):
        n = os.path.basename(f)
        if n == "index.html" or os.path.isdir(f): continue
        sz = os.path.getsize(f); s = f"{sz/1e6:.1f} MB" if sz >= 1e6 else f"{max(1, round(sz/1e3))} KB"
        rows.append(f'<li><a href="{E(n)}">{E(n)}</a> ({s})</li>')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Every superseded file, kept and never deleted."><title>Superseded files · Feeding Potential Futures</title><link rel="stylesheet" href="../../assets/site.css"></head><body>
<div class="safety" role="note"><b>AI safety gate not yet passed; human review required.</b> These files were replaced by newer versions and are kept for the record. <a href="../../safety.html">What that means</a></div>
<main id="main"><section class="band"><div class="wrap narrow"><span class="kicker">SUPERSEDED FILES</span><h1>Kept, never deleted</h1>
<p class="lede">{len(rows)} files replaced by newer versions. The current files are on the <a href="../../sitemap.html">site map</a>.</p><ul class="alu">{"".join(rows)}</ul></div></section></main></body></html>'''
