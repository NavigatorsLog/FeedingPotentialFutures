"""Glossary page (OI-332, 2026-12-05, Claude [CL]). Every identifier prefix and abbreviation used on the site, each with
its source. Drawing abbreviations are read from D-001 Rev EA's own table (tools/d001_abbr.json, copied from draw_ea.py
ABBR); the rest are in tools/gloss_data.py. Rule frozen before classifying: m2t_research/GLOSS/rule_GLOSS.md.
Each row carries data-tok so tools/check_gloss.py can compare the page with a fresh scan of the site."""
import os, json, sys, re
import build as B
E = B.E
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import gloss_data as G
import counting_rules as CR
D001 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "d001_abbr.json")))
REV = re.compile(r"^revision after ")

def row(tok, senses, kind):
    s = "; ".join(f'{E(m)} <span class="mute">({E(src)})</span>' for m, src in senses)
    return f'<tr data-tok="{E(tok)}" data-kind="{kind}"><td><b>{E(tok)}{"-" if kind == "prefix" else ""}</b></td><td>{s}</td></tr>'

def page_glossary():
    pre = "".join(row(t, v, "prefix") for t, v in sorted(G.PREFIX.items()))
    merged = {}
    for t, m in D001.items():
        if REV.match(m) or t in G.PREFIX: continue
        merged.setdefault(t, []).append((m, "D-001"))
    for t, v in G.DEF.items():
        merged.setdefault(t, []).extend(v)
    ab = "".join(row(t, v, "abbr") for t, v in sorted(merged.items(), key=lambda kv: kv[0].upper()))
    revs = sorted([t for t, m in D001.items() if REV.match(m)], key=lambda x: (len(x), x))
    ex = {}
    for t, c in G.EXCL.items(): ex.setdefault(c, []).append(t)
    exr = "".join(f'<tr data-tok="{E(" ".join(sorted(ts)))}" data-kind="excluded"><td>{E(c)}</td><td>{E(", ".join(sorted(ts)))}</td></tr>' for c, ts in ex.items())
    revrow = f'<tr data-tok="{E(" ".join(revs))}" data-kind="excluded"><td>drawing revision letters in D-001 (A to CV)</td><td>{E(", ".join(revs))}</td></tr>'
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">GLOSSARY · OI-332</span><h1 style="font-size:clamp(40px,5.5vw,68px)">What the letters mean</h1>
<p class="lede">Every record prefix and abbreviation this site uses, with where it comes from. Where one set of letters has two meanings, both are listed.</p>
<p class="alu">How it was made. Drawing abbreviations come from the abbreviation table on drawing D-001 (Rev EA). Record prefixes name the table or page where those records live. Other abbreviations are either standard names (marked std) or traced to a project record. [CL inferred] marks an expansion Claude worked out because the cited source gives only the letters. A scan of every page checks this list against the site (tools/check_gloss.py); anything the scan finds that is not here is listed under Not yet traced. Prepared by Claude [CL]; AI safety gate not yet passed; human review required (DR-25).</p>
<h2>Record and tag prefixes</h2><p class="alu">Written as the letters, a hyphen and a number: E-292, DR-87, Q-0284.</p>
<table class="t"><thead><tr><th>Prefix</th><th>Meaning (where the records live)</th></tr></thead><tbody>{pre}</tbody></table>
<h2>Abbreviations</h2><table class="t"><thead><tr><th>Letters</th><th>Meaning (source)</th></tr></thead><tbody>{ab}</tbody></table>
<h2>Left out on purpose</h2><p class="alu">Capital letters that are not abbreviations.</p>
<table class="t"><thead><tr><th>Why</th><th>Letters</th></tr></thead><tbody>{exr}{revrow}</tbody></table>
<h2 id="counts">How counts are made</h2><p class="alu">Every count this site states follows one of these rules (E-297). The release record (release.json) carries the same rules with the values for each release, and a check lists any stated count that differs. {E(CR.DESIGN)}</p>
<table class="t"><thead><tr><th>Count</th><th>This release</th><th>Rule</th></tr></thead><tbody>{"".join(f"<tr><td>{E(c['count'])}</td><td>{('see release.json' if c['count']=='documents' else format(c['value'], ','))}</td><td>{E(c['rule'])}</td></tr>" if isinstance(c['value'], int) else "" for c in CR.compute(B.S))}</tbody></table>
<h2>Not yet traced</h2><p class="alu" id="untraced">{E(", ".join(G.UNTRACED)) if getattr(G, "UNTRACED", None) else "None."}</p>
</div></section>'''
    return B.shell("glossary.html", "Glossary", "Every record prefix and abbreviation on the Feeding Potential Futures site, with where each comes from.", body)
