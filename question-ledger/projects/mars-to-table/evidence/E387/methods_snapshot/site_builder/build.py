#!/usr/bin/env python3
"""Build the Mars to Table Living Base site (static, multi-page) into ./site.
Content sources: data/concept.json (Living Concept v1.2 + Rev AE status), site/assets/data/*.json
(catalog export, menu, decisions), Rev AE drawings, experiment reports. [CL] marks Claude-originated choices."""
import json, os, re, html, glob
import art

ROOT = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(ROOT, "site")
C = json.load(open(os.path.join(ROOT, "data/concept.json")))
CAT = json.load(open(os.path.join(S, "assets/data/catalog.json")))
MENU = json.load(open(os.path.join(S, "assets/data/menu.json")))
DEC = json.load(open(os.path.join(S, "assets/data/decisions.json")))
E = lambda t: html.escape(t).replace("&lt;s&gt;", "<s>").replace("&lt;/s&gt;", "</s><span class=\"sup\"> (superseded)</span>")  # E-122: allow strike-through in text; R-03: say "superseded" in words so text-only readers do not take struck text as current
LABEL = "AI safety gate not yet passed; human review required"
UPDATED = max(r[-1] for r in CAT["Experiments"]["rows"] if isinstance(r[-1], str) and r[-1][:4] == "2026")  # R-03: date follows the latest experiment, not a hand-set value
# Baseline manifest (2026-11-28, external review R-01 finding: one source of truth for site numbers [CL])
import glob as _g, re as _re
from pypdf import PdfReader as _PR
_pk = [f for f in _g.glob(os.path.join(S, "files/Mars_to_Table_Drawing_Package_Inc2_Rev*.pdf"))]
assert len(_pk) == 1, _pk
BASE = {"revision": _re.search(r"Rev([A-Z]+)\.pdf", _pk[0]).group(1), "sheets": len(_PR(_pk[0]).pages),
        "experiments": len(CAT["Experiments"]["rows"]), "decisions": len(DEC), "open_items": len(CAT["OpenItems"]["rows"]),
        "updated": UPDATED, "status": "Concept, not for construction", "safety_gate": "not passed; human review required (DR-25)",
        "human_safety_review": False, "physical_demonstration": False, "independent_verification": False}
json.dump(BASE, open(os.path.join(S, "assets/data/baseline.json"), "w"), indent=1)

NAV = [("index.html", "Home"), ("why.html", "Why grow food"), ("moon.html", "The Moon"), ("mars.html", "Mars"), ("earth.html", "Earth"), ("menus.html", "Menus"), ("harvest.html", "Robot harvest"),
       ("drawings.html", "Drawings"), ("walkthrough/structures.html", "3D walkthrough"), ("adopt.html", "Adopt it"), ("safety.html", "Safety and status"), ("claims.html", "Claims and evidence"), ("quality.html", "Quality control"), ("answers.html", "Questions"), ("library.html", "Library"), ("sitemap.html", "Site map")]

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><polygon points="16,2 28,9 28,23 16,30 4,23 4,9" fill="none" stroke="#c9d1da" stroke-width="1.6"/>'
        '<path d="M16,2 V30 M4,9 L28,23 M28,9 L4,23" stroke="#c9d1da" stroke-opacity=".45" stroke-width="1"/><circle cx="16" cy="16" r="4.2" fill="#f3c98f"/></svg>')

def shell(slug, title, desc, body, extra_head=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == slug else ""}>{t}</a>' for h, t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="index,follow">
<title>{E(title)} · Feeding Potential Futures</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#05070c">
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('#','%23').replace('"', "'")}">
<link rel="preload" href="assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">{extra_head}
</head><body>
<div class="safety" role="note"><b>{LABEL}.</b> Every review of these designs so far was done by artificial intelligence. People must review the designs and the process before any use. <a href="safety.html">What that means</a></div>
<header class="top"><div class="in"><a class="brand" href="index.html">{LOGO}<span>Feeding Potential Futures</span></a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
<div><b>Feeding Potential Futures</b><br>A proposed crop and food system for crews of 15 <s>on the Moon and Mars for 500 days, proven first in an Earth twin.</s> <s>for 500 days on the Moon and 500 sols (513.75 days) on Mars</s> for 500 sols (513.75 days) on Mars, the NASA challenge length, and the same 513.75 days on the Moon in three crew shifts (DR-28, DR-90), designed to be tested first in an Earth twin (E-219). Offered for adoption by any space agency, organization or company (DR-08). Begun as the Mars to Table project. Navigator's Log R&amp;D, Fresno, California. Lead: Christopher Blake Head (<a href="https://orcid.org/0009-0004-2308-6051">ORCID</a>).</div>
<div><b>Status</b><br>Concept, not for construction. Drawings Rev {BASE["revision"]} ({BASE["sheets"]} sheets), {UPDATED}. {LABEL}. Shared openly with credit (DR-08, DR-13); no patents. Licence: documents and drawings <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, code <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache-2.0</a> (DR-97).<br><b>Contact</b> (DR-98): <a href="https://github.com/NavigatorsLog/FeedingPotentialFutures/issues">repository issues</a> · <a href="https://chnavigator.netlify.app/">Christopher's site</a></div>
<div><b>Find anything</b><br><a href="sitemap.html">Site map</a>: every page, drawing sheet, report and file in one list. <a href="glossary.html">Glossary</a>: what every record prefix and abbreviation means.</div>
<div><b>How to read this site</b><br>[CL] marks a choice that came from Claude, the AI working with Christopher, not from him. Struck-through text was superseded and is kept, never deleted. Maturity runs 1 Asserted, 2 Sourced, 3 Recomputed, 4 Independently re-derived, 5 Stress-tested; <s>only 4 and 5 may be called validated.</s> No level is called validated: that word is kept for a result checked against measured data (E-225, OI-272). Nothing here has been tested on hardware yet: every result is a desk result, analytically addressed and physically unverified.</div>
</div></footer>
<script src="assets/site.js" defer></script>
</body></html>'''

def chips(refs):
    out = []
    if isinstance(refs, (list, tuple)): refs = ", ".join(map(str, refs))
    for r in re.split(r"[,;]\s*", refs or ""):
        r = r.strip()
        if not r: continue
        if re.fullmatch(r"D-\d{3}", r): out.append(f'<a class="chip" href="drawings.html#{r}">{r}</a>')
        elif re.fullmatch(r"E-\d{3}", r): out.append(f'<a class="chip" href="reports/{r}.html">{r}</a>' if os.path.exists(os.path.join(S, "reports", r + ".html")) else f'<a class="chip" href="library.html?q={r}">{r}</a>')
        elif re.fullmatch(r"(DR|OI|C|REQ|OH|DV|SRC)-\d+", r): out.append(f'<a class="chip" href="library.html?q={r}">{r}</a>')
        else: out.append(f'<span class="chip">{E(r)}</span>')
    return "".join(out)

def link_ids(t):
    t = E(t)
    t = t.replace("&lt;s&gt;", "<s>").replace("&lt;/s&gt;", "</s>")  # E-121: strike-through was showing as raw text
    t = re.sub(r"~~(.+?)~~", r"<del>\1</del>", t)
    t = re.sub(r"\b(D-\d{3})\b", r'<a href="drawings.html#\1">\1</a>', t)
    t = re.sub(r"\b(E-\d{3})\b", lambda m: f'<a href="reports/{m.group(1)}.html">{m.group(1)}</a>' if os.path.exists(os.path.join(S, "reports", m.group(1) + ".html")) else f'<a href="library.html?q={m.group(1)}">{m.group(1)}</a>', t)
    t = re.sub(r"\b((?:DR|OI|C|REQ|OH)-\d+)\b", r'<a href="library.html?q=\1">\1</a>', t)
    return t

# ---------------------------------------------------------------- index
def page_index():
    moments = [
        ("06:30", "The base wakes with you",
         "Your quarters are in the habitat. The light comes up the way a morning does: warm first, then a cool, bright daylight that tells your body the sol has started. Walk the spine and one field is in full light while another is still at rest. The base never feels switched off, because it never all sleeps at once.",
         "Sol light on the ISS three-mode pattern (6500 K wake, 4500 K day, 2700 K at 50 lux or less before sleep) is proposed for the spine, commons and galley. Staggered crop days cut the peak power and cooling load.",
         "OI-147, E-058, D-200", "LB-09"),
        ("07:10", "Breakfast at the one table",
         "Fifteen people, one table, under the 5.5 m vault of the commons. Sol 1 opens with sweet potato and cracked-wheat porridge with milk, raisins and cinnamon; sol 4 with whole-wheat toast, beans and tomato. The sweet potato, wheat and beans came from the rooms you are about to walk into.",
         "The 14-sol menu (E-046) meets the nutrition standard with 50.7% of its calories grown here; the crops are sized for 52.5%. The commons C1 is a pressure vessel <s>8.4 m across and 11 m long</s> 7.7 m across and about <s>12 m</s> 16.5 m long overall (DR-39, DR-41) with galley, mill, mushroom room and stores.",
         "E-046, DR-06, D-400, D-500", "LB-02"),
        ("09:00", "Hands in the plants",
         "Open a growth room and the violet crop light warms to a natural white in a few seconds, so leaves look green and ripe peppers look red. <s>Racks line both walls of a 8.4 m 7.7 m vault, stacked as high as each crop allows.</s> Six rows of racks run the length of a 7.7 m vault, three corridors between them and a work area in the middle, stacked as high as each crop allows (DR-42, DR-43). Each room has its own air: warm and humid among the sweet potato vines, dry and dusty-sweet near ripe wheat. A few trays are cleared and replanted every week, so planting is a small ritual, never a marathon.",
         "Crew-visit light is an open item; weekly planting holds oxygen output within 3% of normal; maintenance is about 11 crew hours a week, mostly LED drivers, filters and coils.",
         "OI-146, E-020, E-066, D-310", "LB-03"),
        ("18:30", "End of shift, together",
         "The harvest cart came down the spine at noon. Now the galley smells of shepherd's pie with mushrooms under a two-potato topping, and the herb rail by the window gives the cook basil, mint and chives. The lights drop to a low, warm 2700 K. Everyone fits at one table, and through the hatch viewport the fields glow at the far end of the spine.",
         "Shared meals are the crew's daily social contact point. Cooking is on appliances qualified for 34% oxygen: induction hob, enclosed oven, hood with fire damper, fixed water mist. No open flame inside the base.",
         "D-500, OI-149, OI-150, OI-152", "LB-04"),
    ]
    sol_html = "".join(f'''<article class="sol"><div>{photo(rid)}{photo_note(rid)}</div><div>
<span class="time">{t}</span><h3>{E(h)}</h3><p>{E(p).replace("&lt;s&gt;", "<s>").replace("&lt;/s&gt;", "</s>")}</p>
<div class="built"><b>In the design.</b> {E(b).replace("&lt;s&gt;", "<s>").replace("&lt;/s&gt;", "</s>")}<div>{chips(r)}</div></div></div></article>''' for t, h, p, b, r, rid in moments)
    body = f'''
<section class="hero"><img class="scene ph" src="concept/LB-01_lookout.webp" alt="Two crew with warm drinks at the Lookout window at dusk on Mars" width="1376" height="768"><span class="tag herotag">CONCEPT ART · LB-01 · not yet reviewed by a person</span>
<div class="copy"><span class="kicker">THE LIVING BASE · MARS · SOL 212</span>
<h1>You already <em>live</em> here.</h1>
<p class="lede">A crop and food system for fifteen people and five hundred sols on Mars: four vaulted fields, a commons with one table, a spine lit like a sunrise, and a window where you can sit with something warm and watch Earth rise as the evening star.</p>
<div class="actions"><a class="btn" href="#sol">Walk one sol</a><a class="btn ghost" href="answers.html">Find an answer</a><a class="btn ghost" href="drawings.html">Open the drawings</a></div></div></section>

<section class="band"><div class="wrap grid g4">
<div class="facet"><div class="stat">15<small>crew, one table, one commons</small></div></div>
<div class="facet"><div class="stat">500<small>sols on the surface (513.75 Earth days)</small></div></div>
<div class="facet"><div class="stat">50.7%<small>of calories on the 14-sol menu come from the fields; the crops are sized for 52.5%</small></div></div>
<div class="facet"><div class="stat">{BASE["sheets"]}<small>engineering drawing sheets, Rev {BASE["revision"]}, every one open on this site</small></div></div>
</div></section>

{PLANS_BAND}

<section class="band" id="sol"><div class="wrap">
<span class="kicker">ONE SOL ON MARS · 24 H 39 MIN</span>
<h2>A day at the <em>Living Base</em></h2>
<p class="lede">Everything below is tied to something drawn, measured or still open. Where a piece is only proposed, it says so.</p>
{sol_html}
<article class="sol"><div>{photo("LB-01")}{photo_note("LB-01")}</div><div>
<span class="time">21:00</span><span class="proposed">ADOPTED DR-27 · DRAWN REV AH · NOT YET REVIEWED</span><h3>The Lookout</h3>
<p>At the far end of the commons the vault closes in a dome, and in that dome sits a faceted window built like the ISS Cupola. You bring a hot cocoa from the galley. The kettle tops out near 84 &deg;C, because at cabin pressure water boils lower, so every hot drink here is brewed a little cooler than on Earth. Outside the sky has gone from butterscotch to black, the sunset glowed blue around the sun as it does on Mars, and the brightest point above the horizon is Earth.</p>
<p>This is where you sit in quiet and look at what you came for.</p>
<div class="built"><b>What it would take.</b> Four panes per window (debris, two pressure, scratch), outside shutters for storms and dust, window heaters, a cut through the regolith or shield cover, cushions that pass the 34% oxygen fire tests, and dose counted for time spent there. Because a broken pane would empty the dining room in seconds, the Lookout gets its own small room behind a pressure door that stays shut when nobody is there (DR-38, E-102). <a href="base.html#lookout">The full proposal</a><div>{chips("DR-27, DR-38, E-102, OI-187, D-400, D-611, OH-01, DR-01")}</div></div></div></article>
</div></section>

<section class="band" id="crew"><div class="wrap">
<span class="kicker">THE CREW IN THESE PICTURES</span>
<h2>Fifteen people, <em>everyone</em> can see themselves here</h2>
<p class="lede">The pictures follow one fictional crew of fifteen [CL]: eight women and seven men, aged 31 to 55, from at least nine backgrounds, including a flight surgeon with a prosthetic leg, a psychologist who wears hearing aids and a chemist who wears a headscarf. The commander is a Black woman of fifty. Skilled work changes hands from scene to scene, and the baker is a man. <s>The roster is a proposal awaiting Christopher's decision (OI-192).</s> Christopher adopted the roster on 2026-11-25 (DR-37). No real person is shown.</p>
{chips("E-087, DR-37")}
</div></section>

<section class="band"><div class="wrap grid g3">
<a class="facet" href="food.html#bread" style="text-decoration:none;color:inherit"><span class="kicker">BREAD DAY</span><h3>What the loaf looks like</h3><p class="alu">Thin, crackly, deep-chestnut crust; a moist, slightly tight whole-wheat crumb. Baked for low pressure.</p></a>
<a class="facet" href="days.html" style="text-decoration:none;color:inherit"><span class="kicker">GOOD AND BAD DAYS</span><h3>When things go wrong</h3><p class="alu">Dust storm with total power loss, fire in the spine, a leak, root disease: played through hour by hour.</p></a>
<a class="facet" href="answers.html" style="text-decoration:none;color:inherit"><span class="kicker">FOR AGENCIES AND ENGINEERS</span><h3>Your question, answered</h3><p class="alu">Power, mass, oxygen, fire, crew time, nutrition: short answers with the evidence one click away.</p></a>
</div></section>'''
    return shell("index.html", "A sol at the Living Base", "Walk one sol at the Mars to Table Living Base: breakfast, the fields, dinner together, and the Lookout.", body)


# ---------------------------------------------------------------- concept images (E-087)
import json as _json
_CI = {d["id"]: d for d in _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "concept_images.json")))}
AI_NOTE = "Concept art made with Gemini and checked by AI against the drawings (E-087); not yet reviewed by a person."
def photo(rid, eager=False, cls="art photo"):
    d = _CI[rid]; f = f'concept/{rid}_{d["slug"]}'
    return (f'<figure class="{cls}"><img src="{f}_sm.webp" srcset="{f}_sm.webp 900w, {f}.webp {d["w"]}w" sizes="(max-width: 900px) 100vw, 55vw" '
            f'alt="{E(d["caption"])}" width="{d["w"]}" height="{d["h"]}"{"" if eager else " loading=\"lazy\""}>'
            f'<span class="tag">CONCEPT ART · {rid}</span></figure>')
assert all("checked" in d for d in _CI.values()), "every concept image must say what it was checked against (E-338, OI-431 F7)"
def checked_note(d):   # E-338 (OI-431 F7): standing rule, each image names the revision it was checked against beside the current one
    ck = d["checked"]; cur = BASE["revision"]
    if not ck["rev"]: return f"No record says which drawing revision it was checked against; drawings now Rev {cur}."
    by = f' ({ck["by"]})' if ck["by"] else ""
    return (f"Checked against drawings Rev {ck['rev']}{by}; drawings now Rev {cur}, not rechecked since." if ck["rev"] != cur
            else f"Checked against the current drawings, Rev {cur}{by}.")
def photo_note(rid):
    d = _CI[rid]
    return f'<p class="ainote"><b>{E(d["title"])}.</b> {E(d["caption"])} {E(d["check"])} {E(checked_note(d))} {AI_NOTE}</p>'
def gallery(ids):
    return "".join(f'<div class="shot">{photo(i, cls="art photo wide")}{photo_note(i)}</div>' for i in ids)


# ---------------------------------------------------------------- three plans (DR-28)
PLANS_BAND = '''<section class="band" id="plans"><div class="wrap">
<span class="kicker">THREE PLANS · ONE FOOD SYSTEM</span><h2>The Moon, Mars and <em>Earth</em></h2>
<p class="lede">The same crops, menu, racks, water loop, galley and safety logic serve all three. What changes is the ground outside: vacuum and grazing sun at the lunar south pole, thin cold air on Mars, and ordinary air for the Earth ground twin that tests the hardware first (DR-28). Mars is the most complete plan; <s>the Moon is following; the Earth twin is next.</s> the Moon and the Earth twin are now close behind, with human review still to come for all three.</p>
<div class="grid g3">
<a class="facet plan" href="moon.html"><span class="kicker">MOON · SOUTH POLE</span><h3>Near Mars level</h3><p class="alu">Site basis (E-088), fission power and shifts (DR-29 to DR-31), drawings D-201 and D-401, hazards, ConOps Addendum M1, load-shed plan, living concept, build order and pictures. <s>Drawings, hazards and ConOps to come.</s></p></a>
<a class="facet plan" href="base.html"><span class="kicker">MARS</span><h3>Most complete</h3><p class="alu">19 drawing sheets at Rev AZ, hazard register, ConOps, menu, living concept and the full day you can walk.</p></a>
<a class="facet plan" href="earth.html"><span class="kicker">EARTH · GROUND TWIN</span><h3>Near Mars level</h3><p class="alu">A Fresno-area twin with one true-pressure room (DR-33), air cooling with no water (DR-34), drawings D-202, D-402 and D-407 to D-409, hazards, ConOps Addendum E1, living concept, build order and pictures; plus a fresh-produce unit for northern towns (E-096).</p></a>
</div><p class="src">Progress against Mars is tracked item by item in the catalog's Parity tab.</p></div></section>'''

def page_moon():
    rot = [("1 shift", "514", "626", "104%", "15", "Over the limit"), ("2 shifts", "257", "313", "52%", "30", "Just over the 50% cap [CL]"),
           ("3 shifts", "171", "209", "35%", "45", "Chosen (DR-29)"), ("4 shifts", "128", "157", "26%", "60", "")]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in rot)
    deltas = [("Air for the crops", "The Moon has no atmosphere. The crops need about 9 kg of CO2 a day beyond what the crew breathes out; burning about 89% of the day's crop waste supplies it (E-088 R1), so the residue loop runs in that mode every day, with a buffer tank for startup."),
              ("Power", "<s>Eight of NASA's 40 kW fission units, one of them spare,</s> <s>Three 100 kW fission units, set 2.65 km from the base,</s> Four 100 kW fission units, set 3.06 km from the base so their radiation adds little to the crew's dose, each with its own radiator; power in any light (DR-29 to DR-31). Any one unit can fail with no change at all. A written load-shed plan covers worse days: with two units down the crop lights run at about 61%, with three down about 20%, and the life-support loads are never cut (E-091)."),
              ("Crew", "Three shifts of about 171 days, 45 people over <s>the 500 days</s> the 513.75 days (the length of the Mars stay, DR-28, DR-90), each at about 35% of the 600 mSv career limit (DR-29)."),
              ("The Lookout", "Earth never rises more than about 7 degrees at the pole, so the Lookout looks level toward Earth on the horizon rather than up (E-088 R4)."),
              ("Time", "The pole has no day and night of its own; the Sun circles the horizon. The base keeps a 24-hour Earth clock with the same morning, day and evening light."),
              ("Dust and gravity", "Lunar dust is sharp and clings, so hatches, seals and filters need a Moon dust hazard set; water drainage and the passive heater loop need rechecks at one-sixth gravity."),
              ("Cover", "The same half metre of regolith, about 75 g/cm2, against micrometeoroids and heat swings (E-088 R5)."),
              ("Pressure", "A hole leaks out the same way into vacuum as into Mars air, so the Mars depressurization times carry over (E-088 R6).")]
    dl = "".join(f'<div class="facet"><h3>{E(t)}</h3><p class="alu">{E(x).replace("&lt;s&gt;", "<s>").replace("&lt;/s&gt;", "</s>")}</p></div>' for t, x in deltas)
    body = f'''
<section class="hero"><img class="scene ph" src="concept/MO-01_moon-exterior.webp" alt="The buried base on a lunar south pole ridge with Earth low on the horizon" width="1376" height="768"><span class="tag herotag">CONCEPT ART · MO-01 · not yet reviewed by a person</span>
<div class="copy"><span class="kicker">THE MOON PLAN · LUNAR SOUTH POLE</span>
<h1>The same table, <em>closer</em> to home.</h1>
<p class="lede">Fifteen crew, five hundred days, the same fields and the same one table, on a sunlit ridge at the lunar south pole where the Sun never sets far and Earth hangs on the horizon.</p></div></section>

<section class="band"><div class="wrap">
<span class="proposed">MOON PLAN · FOLLOWING MARS · E-088 TO E-092, DR-28 TO DR-31 · NOT YET REVIEWED</span>
<h2>What carries over, and what <em>changes</em></h2>
<p class="lede">Most of the Mars design moves to the Moon unchanged: crops, menu, racks, water loop, galley, mill, safety logic and the buried <s>8.4 m</s> 7.7 m vessels. These are the differences, each computed under a rule fixed before the numbers were run.</p>
<div class="grid g2">{dl}</div>
<div>{chips("E-088, E-089, E-090, E-091, E-092, DR-28, DR-29, DR-30, DR-31, OI-193, OI-194, OI-195, OI-196, OI-198")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">MOON DRAWINGS · REV AL</span><h2>Drawn, <em>not just described</em></h2>
<p class="lede">Two Moon sheets join the set. Everything inside the base is the Mars drawings unchanged; these sheets draw what differs at the pole. Each value on them traces to a source, and every undecided item carries a hold.</p>
<div class="grid g2">
<a class="art" href="drawings.html#D-201"><img loading="lazy" src="drawings/D-201_Moon_power_one_line_thumb.webp" alt="Sheet D-201: Moon power one-line with four fission units, cables and the converter station" width="900" height="582"><div class="cap" style="padding:10px 0"><b>D-201 · Moon power one-line</b><br>Four 100 kW units, their cables and the converter station that feeds the same main bus as Mars, with the dimmed light levels for bad days.</div></a>
<a class="art" href="drawings.html#D-401"><img loading="lazy" src="drawings/D-401_Moon_site_plan_thumb.webp" alt="Sheet D-401: Moon site plan with the base, Earth-facing Lookout, reactors, radiator, landing pad and CO2 tank" width="900" height="582"><div class="cap" style="padding:10px 0"><b>D-401 · Moon site plan</b><br>The base, the Lookout turned to face Earth, reactors 3.06 km out, the emergency radiator, the landing pad 2 km out and the CO2 tank.</div></a>
</div>
<p class="src">Concept drawings, not for construction. AI safety gate not yet passed; human review required. Holds 77 to 82 mark what is still undecided, including the load-shed set points (HOLD 78).</p></div></section>

<section class="band"><div class="wrap grid g2" style="align-items:start">
<div>{photo("MO-02")}{photo_note("MO-02")}</div>
<div>{photo("MO-03")}{photo_note("MO-03")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">CREW ROTATION · RADIATION</span><h2>Why the crew <em>rotates</em></h2>
<p class="lede">The lunar surface delivers about 1.4 mSv a day at solar minimum (Chang'E 4). Living mostly in the shielded habitat, one crew staying the whole <s>500 days</s> 513.75 days (the length of the Mars stay, DR-90) would pass NASA's 600 mSv career limit. Rotation keeps everyone well under it.</p>
<div class="tbl"><table><thead><tr><th>Option</th><th>Days each</th><th>Dose each (mSv)</th><th>Share of limit</th><th>People</th><th>Note</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="src">Dose rate from E-013 and E-014 (habitat 1.164 mSv/d plus the greenhouse specialist's added dose); the 50% cap is a Claude assumption [CL] so travel and later missions still fit.</p></div></section>

<section class="band"><div class="wrap">
<span class="kicker">THE SITE</span><h2>The lunar <em>south pole</em></h2>
<p class="lede">NASA is aiming its Artemis landings at nine candidate regions near the south pole. Some high ridges there are lit most of the year, with the best studied site averaging 92% sunlight and 51% direct view of Earth; nowhere is lit all the time. The reference site for this plan is the ridge country between Shackleton and de Gerlache craters [CL], to be matched to NASA's final choice.</p>
<p class="src">Sources: <a href="https://www.nasa.gov/news-release/nasa-provides-update-on-artemis-iii-moon-landing-regions/">NASA, Artemis III landing regions</a> · <a href="https://ui.adsabs.harvard.edu/abs/2010Icar..208..558B">Bussey et al. 2010, south pole illumination</a> · <a href="https://ui.adsabs.harvard.edu/abs/2014Icar..243...78G">Glaser et al. 2014, LOLA illumination</a> · <a href="https://ipnpr.jpl.nasa.gov/progress_report/42-176/176C.html">JPL IPN Progress Report 42-176, sunlight and Earth visibility</a> · <a href="https://www.lroc.asu.edu/images/1105">LROC, Islands in the Dark</a> · <a href="https://ntrs.nasa.gov/api/citations/20070036261/downloads/20070036261.pdf">NASA NTRS 20070036261, Earth at the horizon</a> · <a href="https://www.dlr.de/en/latest/news/2020/03/20200925_how-intense-and-dangerous-is-cosmic-radiation-on-the-moon">DLR, Chang'E 4 radiation</a> · <a href="https://ntrs.nasa.gov/api/citations/20220004670/downloads/40%20kW%20Deployable%20FSP%20Paper_FINAL.pdf">NASA, 40 kWe Fission Surface Power concept</a></p></div></section>

<section class="band" id="shift"><div class="wrap">
<span class="kicker">A SHIFT ON THE MOON · CONCEPT, NOT YET REVIEWED</span><h2>The same table, a different <em>sky</em></h2>
<p class="lede">The rooms, food and routines are the Mars base unchanged. What changes is the sky outside, the crew rotation and the power. A normal day, a handover and a hard day, told from the design.</p>
<div class="grid g2">
<div class="facet"><h3>A normal day</h3><p class="alu">06:00 wake on a 24-hour Earth clock, since the pole has no day and night of its own. Breakfast of station loaf and potatoes from the same 14-sol menu. Weekly sowing and harvest in the fields. Every afternoon the residue loop burns most of the crop waste to feed CO2 back to the crops, because there is no air outside to take it from. Outside work goes through the dust lock and never crosses the reactor field. At 21:00 the Lookout: Earth low on the horizon, seats facing level, not up.</p></div>
<div class="facet"><h3>A handover, every 171 days</h3><p class="alu">The new crew lands 2 km out while everyone stays inside with the Lookout shutters closed. For about five days two crews share the base: walk-through, fault log, a joint drill, then the new crew runs it while the old one watches. Overlap meals come from Earth stores. The crops never stop: the new crew harvests what the old crew sowed.</p></div>
<div class="facet"><h3>A hard day: two reactors down</h3><p class="alu">Within a second the growth lights dim to <s>about 61%</s> about 48.8% (E-216); fans and pumps slow on their own; life support is never touched. The crew confirm it and call ground. Crops grow more slowly, and the <s>1.0 t</s> 2.0 t food reserve covers the gap until the next crew flight brings replacements. If a third failed, lights would drop to <s>about 20% and the reserve would still last about 176 days, past the next flight (DR-36).</s> about 13.5%, and the reserve would last about 157 days against the 171.2-day gap, so an extra food flight is called up (DR-52, E-216, E-220; corrected by E-226). <s>an extra food flight would come within 88 days.</s> If the next crew flight is also late, each flight's 30 days of spare Earth food (DR-91) plus the reserve cover about 68 days of delay with two reactors down, or 29 with one left, by desk calculation (E-229).</p></div>
<div class="facet"><h3>Not yet known</h3><p class="alu">Whether every crop survives weeks at 20% light; the habitat air load with 30 people aboard during a handover; dust controls, the CO2 tank location and the cable route are proposals, not designs.</p></div>
</div>
<div>{chips("DR-29, DR-31, DR-32, E-088, E-089, E-091, E-093, OI-199")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">THE MOON IN PICTURES · CONCEPT ART</span><h2>Power, building and <em>dust</em></h2>
<div class="grid g2 gal">{gallery(["MO-04", "MO-05", "MO-06", "MO-07"])}</div></div></section>

<section class="band" id="moon-build"><div class="wrap">
<span class="kicker">HOW IT GETS BUILT ON THE MOON · OPTIONS, NOT DECISIONS</span><h2>From bare ridge to <em>first planting</em></h2>
<p class="lede">The order follows what each step needs: a safe place to land, then power, then the rooms, the cover, the systems, and only then the crops. Signals take about 1.3 seconds each way, so excavators and cranes can be driven from Earth almost live, and most of the heavy work can be done before the first crew arrives.</p>
<ol class="alu" style="max-width:860px">
<li>Landing pad 2 km from the base site, so lander exhaust does not blast debris onto the base.</li>
<li>Four reactors 3.06 km out, cables <s>buried</s> laid on the surface clear of the pad (buried, lunar soil would trap their heat; E-136), converter station at the base site (D-204).</li>
<li>Robotic excavators level the site and stockpile regolith.</li>
<li><s>Rooms 8.4 m across, too wide to fly whole in an 8 m cargo bay: bolted from curved panels or inflated on site (same open choice as Mars).</s> Rooms fly as two rigid 7.7 m halves and are bolted together on site, as on Mars (DR-39).</li>
<li>Half a metre of regolith cover, about 75 g/cm&sup2;.</li>
<li>Pressure test, then fit-out; the 270 kg CO2 tank filled from Earth cargo; radiator and Earth-facing Lookout installed.</li>
<li>Systems run empty, then the first crew sows on arrival with the <s>1.0 t</s> 2.0 t food reserve in stores (DR-36).</li>
</ol>
<p class="src">Crew time, robot time and cargo flights per step are not yet costed (OI-191). Order proposed by Claude [CL]. Outside sources: <a href="https://www.nasa.gov/ipex/">NASA IPEx</a> · <a href="https://www.spacex.com/media/starship_users_guide_v1.pdf">Starship payload user's guide</a>.</p>
<div>{chips("OI-191, HOLD 59, HOLD 77, HOLD 80, HOLD 81, D-401, D-201, DR-31, DR-32")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">STILL TO DO FOR THE MOON</span><h2>Reaching the <em>Mars</em> level</h2>
<p class="alu"><s>Moon arrangement drawing with the Earth-facing Lookout; Moon heat sink and fission power one-line; Moon hazard set; Moon ConOps with rotation; CO2 buffer sizing; Moon living concept and day walk-through; build sequence; Moon answers for agencies.</s> Done 2026-11-25 (D-201, D-401, hazard rows G187 to G196, ConOps Addendum M1, E-089 to E-093). Still to do: more Moon concept images (the Mars plan has 14, the Moon 3), build sequence costing (OI-191), and a person's review of all of it (OI-195).</p>
{chips("OI-195, OI-191")}</div></section>'''
    return shell("moon.html", "The Moon plan", "Mars to Table at the lunar south pole: what carries over from Mars, what changes, crew rotation and power.", body)

def page_earth():
    body = f'''
<section class="band"><div class="wrap">
<span class="kicker">THE EARTH PLAN · GROUND TWIN IN THE FRESNO AREA</span>
<h1 style="font-size:clamp(40px,6vw,76px)">Prove it <em>here</em> first.</h1>
<p class="lede">Before anything flies, a full-size twin of the base near Fresno grows the same crops in the same racks. One growth room runs at the real Moon and Mars air, 56.5 kPa and 34% oxygen, with a machine standing in for the crew's breathing; the commons and the other rooms run in normal air. Afterwards, a community version built from the same parts grows fresh food for remote northern towns.</p>
<span class="proposed">EARTH PLAN · DR-33, DR-34, E-094, E-095 · NOT YET REVIEWED</span></div></section>

<section class="band"><div class="wrap">
<span class="kicker">WHAT IS DIFFERENT ON EARTH</span><h2>The air pushes <em>in</em></h2>
<div class="grid g2">
<div class="facet"><h3>One room at true pressure</h3><p class="alu">On Mars and the Moon the air inside pushes out, so a thin shell is enough, about 2.4 mm of aluminium by membrane stress. On Earth the outside air (about 100 kPa at Fresno) pushes in on the room held at 56.5 kPa, so that room is a ring-stiffened steel vacuum chamber, <s>about 11 mm</s> about 10 mm thick at full vacuum, <s>at the new 7.7 m size (E-108)</s> 7.64 m inside and lined like a flight room, so its floor, height and air per metre match a real growth room (E-108, E-118). That is why only one room runs at true pressure.</p></div>
<div class="facet"><h3>Cooling with air, not water</h3><p class="alu">All of the twin's power, about 268 kW at design, ends up as heat. Fresno's design day is 40 C. A water-evaporating cooler would use about 9.5 tonnes of water a day in a dry valley, so the twin uses <s>dry air coolers</s> air-cooled chillers, with a dry cooler bank that does the job alone in cold weather. A dry cooler can only bring water down to a few degrees above the outside air, about 45 C on a 40 C day, and the crops' dehumidifying coils need water near 10 C. The chillers add about 101 kW on the hottest days (E-138, D-409).</p></div>
<div class="facet"><h3>Power</h3><p class="alu">Utility power, with an optional solar field of roughly 0.8 to 1.5 MW to match a year's energy (1.3 to 2.3 million kWh), and a standby generator that carries only the survival loads, as on the Moon and Mars.</p></div>
<div class="facet"><h3>A stand-in for the crew</h3><p class="alu">The true-pressure room holds about a quarter of the crop area, so a metabolic simulator plays about 3.6 crew members: it takes up about 3.2 kg of oxygen and gives off about 3.9 kg of CO2 a day.</p></div>
<div class="facet"><h3>Stepping into thin air</h3><p class="alu">Going from normal air into the 56.5 kPa room is like climbing a mountain quickly, so crew enter only through a lock with a decompression procedure. That procedure is still to be set (held).</p></div>
<div class="facet"><h3>The community version</h3><p class="alu">One room of the base's crops feeds only about two people on calories, so the version for northern towns grows fresh produce instead: greens, tomatoes, peppers, berries and herbs, the food that is hardest to fly in. The precedent is Naurvik, a community-run container farm in Gjoa Haven, Nunavut.</p></div>
</div>
<div>{chips("DR-33, DR-34, E-094, E-095, OI-200, OI-203")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">EARTH DRAWINGS · REV AL</span><h2>Drawn, <em>not just described</em></h2>
<div class="grid g2">
<a class="art" href="drawings.html#D-202"><img loading="lazy" src="drawings/D-202_Earth_power_one_line_thumb.webp" alt="Sheet D-202: Earth twin power one-line with utility service, optional solar field and standby generator" width="900" height="582"><div class="cap" style="padding:10px 0"><b>D-202 · Earth twin power one-line</b><br>Utility in, optional solar, standby generator for the survival loads.</div></a>
<a class="art" href="drawings.html#D-402"><img loading="lazy" src="drawings/D-402_Earth_twin_site_plan_thumb.webp" alt="Sheet D-402: Earth twin site plan with the building, true-pressure chamber, crew lock, vacuum pumps, dry coolers and generator" width="900" height="582"><div class="cap" style="padding:10px 0"><b>D-402 · Earth twin site plan</b><br>The normal-air twin in a building, the true-pressure chamber beside it, dry coolers and generator.</div></a>
</div>
<p class="src">Concept drawings, not for construction. AI safety gate not yet passed; human review required. Holds 83 to 87 mark what is still undecided; the chamber needs a licensed engineer (OI-203).</p></div></section>

<section class="band"><div class="wrap">
<span class="kicker">THE COMMUNITY UNIT · FRESH FOOD FOR THE NORTH</span><h2>Portions, not <em>calories</em></h2>
<p class="lede">One room planted with greens, kale, tomatoes, peppers and strawberries makes about 10.5 kg of fresh produce a day: the full World Health Organization 400 g for about 26 people, or one fresh portion a day for about 131. About eight rooms would give a town of 1,000 one fresh portion each, every day, even in the dark of winter. It adds to the food flown in; it does not replace it.</p>
<div>{chips("DR-34, E-096, G204")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">A DAY ON EARTH · CONCEPT, NOT YET REVIEWED</span><h2>Two <em>days</em></h2>
<div class="grid g2">
<div class="facet"><h3>A test day at the Fresno twin</h3><p class="alu">The chillers run from early morning on a 40 C day. Growers sow and harvest the same ten crops and volunteers taste the Mars menu. Nobody walks into the true room yet: through the viewport the team watches wheat grow in thin, oxygen-rich air while a machine breathes for about 3.6 people. In the afternoon the grid feed is cut on purpose and the generator picks up the life-support loads; the result is written down either way.</p></div>
<div class="facet"><h3>A winter day in the north</h3><p class="alu">It is dark most of the day and far below freezing outside. Inside, the lights are the main heat. Local technicians harvest lettuce, kale, tomatoes, peppers and strawberries, and the town decides where they go first, as the elders did at Naurvik in Gjoa Haven.</p></div>
</div>
<div>{chips("DR-33, DR-34, E-094, E-096")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">HOW IT GETS BUILT ON EARTH · OPTIONS, NOT DECISIONS</span><h2>A research building with one <em>special</em> room</h2>
<ol class="alu" style="max-width:860px">
<li>Site and permits in the Fresno area, including the earthquake design basis.</li>
<li>The building, the commons and three normal-air growth rooms.</li>
<li>The true-pressure room: a steel vacuum chamber designed and inspected as a pressure vessel by licensed engineers, with a crew lock and vacuum pumps.</li>
<li>Power and cooling: utility service (about 389 kW on a design day), standby generator, air-cooled chillers with dry coolers, optional solar (D-202, D-409).</li>
<li>Proof test the chamber, fit the flight interior, then run the test campaign.</li>
</ol>
<p class="alu">The community unit is simpler: rooms built in a factory, shipped north, set up with the town and run by local technicians.</p>
<p class="alu">One of the first tests planned for the twin (E-101): grow the seven main crops at full light and at <s>about 61% and at about 20%</s> the P10 fallback levels (about 84%, 48.8% and 13.5%, TP-26; E-226), the light levels the Moon base falls back to if reactors fail, and count which plants live. The pass rule is written before a single seed is planted.</p>
<div>{chips("OI-200, OI-203, HOLD 86, HOLD 87")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">EARTH IN PICTURES · CONCEPT ART</span><h2>The twin and the <em>north</em></h2>
<div class="grid g2 gal">{gallery(["EA-01", "EA-02", "EA-03", "EA-04", "EA-05"])}</div>
<p class="src"><s>A fifth picture, the view through the chamber viewport, is on hold.</s> The viewport picture passed on its third try (E-097).</p></div></section>

<section class="band"><div class="wrap">
<span class="kicker">THE TRUE ROOM ON EARTH · CONCEPT ESTIMATES</span><h2>Steel outside, <em>oxygen</em> in the lock</h2>
<p class="lede">The room that holds Moon and Mars air is a steel vacuum chamber: a T-shaped ring every metre, a 60 cm window about 4 cm thick, and 1 m doors that open toward the higher pressure so the air holds them shut. The surprise is the airlock: lowered to the room's pressure with ordinary air it would give about 56% of sea-level oxygen, and the step in pressure is bigger than one NASA already treats with an oxygen prebreathe. So the lock must supply oxygen: <s>by mask, by enriched air, or both</s> people breathe oxygen by mask in the lock, which also serves as the prebreathe (DR-35), with the procedure set by a doctor.</p>
<div>{chips("E-098, DR-35, OI-203, G198, G205, HOLD 85, HOLD 86")}</div></div></section>

<section class="band"><div class="wrap">
<span class="kicker">STILL TO DO FOR EARTH</span><h2>Reaching the <em>Mars</em> level</h2>
<p class="alu"><s>Hazard rows; a test campaign and operations plan; build sequence; living concept; the community unit's crop plan and size; concept images; answers.</s> Done 2026-11-25 (hazard rows G197 to G204, ConOps Addendum E1, E-096, E-097, Earth answers). Still to do: <s>the viewport picture (on hold),</s> the chamber and crew lock design by licensed engineers (OI-203), and a person's review of all of it (OI-200).</p>
{chips("OI-200, OI-203")}</div></section>'''
    return shell("earth.html", "The Earth plan", "Mars to Table on Earth: a hybrid ground twin near Fresno to prove the hardware, then a fresh-produce community version for northern towns.", body)

# ---------------------------------------------------------------- base
def page_base():
    places = "".join(f'<div class="facet"><h3>{E(p["name"])}</h3><p class="alu">{link_ids(p["text"])}</p></div>' for p in C["places"])
    themes = ""
    for t in C["themes"]:
        items = "".join(f'<div class="rec"><span class="t" style="font-weight:600;color:var(--ink)">{E(i["name"])}</span><p class="alu" style="margin:6px 0">{link_ids(i["text"])}</p><p class="m">Why: {link_ids(i["why"])}</p></div>' for i in t["items"])
        themes += f'<details class="facet" style="margin-bottom:12px"><summary style="cursor:pointer;font:400 26px/1.2 var(--serif)">{E(t["title"])} <span class="count">{len(t["items"])} features</span></summary>{items}</details>'
    rules = "".join(f'<div class="facet"><p>{link_ids(r)}</p></div>' for r in C["rules"])
    body = f'''
<section class="band"><div class="iso"></div><div class="wrap" style="position:relative">
<span class="kicker">THE BASE</span><h1 style="font-size:clamp(42px,6vw,76px)">Strength you can <em>see</em>.</h1>
<p class="lede">Outside is vacuum-thin air, dust and radiation, so every room is a pressure vessel: circles in section, domes at the ends, covered by regolith or a shield. The geometry that holds the pressure is also what you live inside. The design makes that visible instead of hiding it.</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap grid g2" style="align-items:center">
<div class="art" style="aspect-ratio:1000/800">{art.base_plan()}</div>
<div><h2>The plan</h2><p class="alu">A <s>28.2 m</s> 26.1 m spine joins the commons C1 and four growth rooms G1 to G4, each a vessel <s>8.4 m</s> 7.7 m across (DR-39, E-105). Crossover tunnels XO-01 to XO-03 link neighbouring rooms, and a second connector at the far end means trapped crew always have a route home (DR-15). Every room joins the spine through one pressure-tight, self-closing hatch. An open bay is kept for expansion.</p>
<div>{chips("D-400, D-700, DR-15, D-100")}</div></div></div></section>

<section class="band" id="pictures"><div class="wrap">
<span class="kicker">THE BASE IN PICTURES</span><h2>What it <em>looks</em> like</h2>
<div class="grid g2 gal">{gallery(["LB-06", "LB-07", "LB-08", "LB-03"])}</div></div></section>

<section class="band" id="build"><div class="wrap">
<span class="kicker">HOW IT GETS BUILT · OPTIONS, NOT DECISIONS</span><h2>From bare ground to <em>first planting</em></h2>
<p class="lede">Each growth room <s>is a pressure vessel 8.4 m across, and the largest planned cargo bay is 8 m across, so a room</s> cannot fly whole. <s>It is either bolted together on Mars from curved panels (option A, metal) or carried packed and inflated there (option B, softgoods).</s> Decided 2026-11-26 (DR-39, E-104): each room flies as two rigid sections about 7.7 m across, racks already inside, and the two halves are bolted and sealed together on Mars, then leak-checked. Even a 7.7 m room is too long to fly whole, because the cargo bay narrows toward the nose. Then robots bury it under regolith and the crew proof-tests it and fits it out. <s>The shell material is still open (HOLD 59); the room sizes on this site are being rerun at 7.7 m (OI-209).</s> The shell is decided (DR-40) and the rooms resized (DR-41). The pictures below show the earlier panel and inflatable ideas, kept as a record.</p>
<div class="grid g2 gal">{gallery(["BS-01", "BS-02A", "BS-02B", "BS-03", "BS-04"])}</div>
<p class="src">Outside sources: <a href="https://www.spacex.com/media/starship_users_guide_v1.pdf">Starship payload user's guide</a> (8 m payload envelope) · <a href="https://www.theregister.com/2024/01/22/sierra_space_bursts_fullscale_inflatable/">Sierra Space LIFE burst test</a> (inflatable softgoods shell) · <a href="https://www.nasa.gov/ipex/">NASA IPEx</a> and <a href="https://ntrs.nasa.gov/api/citations/20220005193/downloads/A%20Review%20of%20Extra-Terrestrial%20Excavation%20Paper%20-%20Mueller%20FINAL.pdf">NASA review of extraterrestrial excavation</a> (bucket-drum excavators, regolith berms and shielding).</p>
{chips("OI-191, HOLD 59, OI-102, DR-09, D-610, C-361")}
</div></section>

<section class="band"><div class="wrap"><h2>The places</h2><div class="grid g2">{places}
<div class="facet" id="lookout-card"><span class="proposed">ADOPTED · DR-27</span><h3>The Lookout</h3><p class="alu">A faceted window in the dome at the far end of the commons, facing away from the spine. <a href="#lookout">Read the design basis</a>.</p></div></div></div></section>

<section class="band"><div class="wrap grid g2" style="align-items:center">
<div><span class="kicker">GEOMETRY</span><h2>Circles, domes and <em>triangles</em></h2>
<p class="alu">Pressure wants a circle. Each growth room is a cylinder <s>8.4 m</s> 7.7 m across with a floor laid on a chord: <s>8.0 m wide, 5.47 m</s> <s>7.27 m wide and about 17 m long, 5.12 m</s> 6.94 m wide and <s>17.6 m</s> 13.5 m long (DR-46) inside an aluminium-lithium wall about 5 mm thick with ring frames every metre (DR-40, DR-41), 5.09 m to the crown at the skin (4.97 m to the inside of the liner, E-124), <s>racks on both walls</s> six rows of racks with three corridors, an upper tier of tall crops over the middle four rows whose trays ride elevators down to the work area (DR-46, E-128), a fifth of the floor left for work in the middle of the room, over the joint where its two halves bolt together (DR-42, DR-43), tanks and pumps out of sight below. The ends are 2:1 domes, <s>2.1 m</s> 1.9 m deep. That vault is the luxury: high, curved and calm, with light washing up its ribs.</p>
<p class="alu"><s>If the shell is metal, one option is isogrid [CL]:</s> The shell is metal (DR-40), and its outside ribs follow the space station pattern, which is close to isogrid: a thin skin stiffened by ribs machined in equilateral triangles, so the panel is equally stiff in every direction. It was developed for launch vehicles under NASA sponsorship; the Isogrid Design Handbook dates from 1973, and the Delta rocket used it. <s>Left exposed inside, the triangles become the base's signature pattern, the same one you see in this site.</s> Under DR-41 the ribs are on the outside, under the regolith, and a 20 mm liner covers the inside, <s>so the triangles are seen inside only if the liner carries the pattern [CL].</s> and the liner panels carry the same triangle pattern as a finish (DR-45), so it stays the base's look inside.</p>
<p class="mute">Decided: vessel shapes and sizes (D-400). <s>Still open: shell material, metal or inflatable, and its thickness (HOLD 59, OI-102).</s> Also decided: aluminium-lithium 2195, 4.5 to 6 mm, ring frames every metre (DR-40). The isogrid look is a proposal, not a decision.</p>
<div>{chips("D-400, OI-102, C-361")}</div></div>
<div class="grid" style="gap:14px"><div class="art" style="aspect-ratio:600/520">{art.section()}</div><div class="art" style="aspect-ratio:600/420">{art.isogrid_panel()}</div></div>
<h3 style="margin-top:26px">The room as drawn</h3>
<p class="alu">A model built in code from the drawing dimensions (D-400 <s>Rev AY</s> Rev AZ): the 7.40 m room circle, a 6.94 m floor, six rows of racks with three 1 m corridors in two <s>6.42 m</s> 4.82 m runs, the upper tier over the middle rows with its tray elevator masts, the <s>3.51 m</s> 2.71 m work area over the bolted joint, and the triangle liner (DR-42, DR-43, DR-45, DR-46). Its geometry was checked against the drawings before rendering (E-124, E-128). The orange shapes are 1.7 m scale figures, not crew.</p>
<div class="grid" style="gap:14px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))"><img loading="lazy" src="model/view_cutaway.webp" alt="Model cutaway of a growth room from above: six rack rows with three corridors in each half and an open work area in the middle" width="1200" height="675"><img loading="lazy" src="model/view_work_area.webp" alt="Model view from the work area looking down one half of the growth room: rack rows, corridors and the triangle-patterned liner" width="1200" height="675"><img loading="lazy" src="model/view_hatch_end.webp" alt="Model view from the hatch end down the middle corridor between rack rows" width="1200" height="675"></div>
<p class="src">Model render from the drawings, not a photograph or an artist's view. Lighting and colours are schematic.</p>
</div></section>

<section class="band"><div class="wrap grid g3">
<div class="facet"><span class="kicker">LIGHT</span><h3>Three kinds of light</h3><p class="alu">Crop light in the fields, pink to violet depending on the LED spectrum. Crew light, a natural white that comes on when you open a field. Sol light in the shared rooms: cool bright mornings, neutral days, warm low evenings, after the ISS lighting countermeasure.</p>{chips("OI-146, OI-147")}</div>
<div class="facet"><span class="kicker">MATERIAL</span><h3>Nothing that burns easily</h3><p class="alu">The cabin is 56.5 kPa with 34% oxygen, designed to 36%. NASA found about 70% of ISS subsystems would need material changes at that oxygen level. So: metal trays, mineral grow media, LED drivers in closed aluminium boxes, straw in closed metal bins, and every fabric and cushion tested first.</p>{chips("C-360, OH-01, DR-20")}</div>
<div class="facet"><span class="kicker">COVER</span><h3>Quiet from outside</h3><p class="alu">From outside the base is mostly hidden: every shell needs at least 0.5 m of regolith or a debris shield. The beauty is inward. The one deliberate exception is the Lookout (DR-27).</p>{chips("D-610, OH-06")}</div>
</div></section>

<section class="band" id="lookout"><div class="wrap grid g2">
<div><span class="proposed">PROPOSED [CL] AND ADOPTED 2026-11-25 (DR-27) · DRAWN ON REV AH AS WIN-C1-01 · NOT YET REVIEWED</span>
<h2>The <em>Lookout</em></h2>
<p class="lede">A place to sit in quiet with a warm drink and look out at Mars, the sky and Earth. Proposed by Claude in response to the brief and adopted by Christopher (DR-27). The details still open are held on D-400 (HOLD 76) and its hazards are on the human review list (OI-190).</p>
<p class="alu"><b style="color:var(--ink)">Where.</b> In the 2:1 dome at the far end of the commons C1, facing away from the spine, so the seat looks over open ground. Bench seating for three or four along the curve.</p>
<p class="alu"><b style="color:var(--ink)">The window.</b> Modelled on the ISS Cupola: fused silica and borosilicate glass, a central window and faceted side windows, each built from an outer debris pane, two pressure panes (either one holds) and an inner scratch pane, with heaters to keep the glass clear. On the ISS the central window is 80 cm across. Here it would be sized to the cabin's design pressure (66.2 kPa case) with the proof factors in C-361.</p>
<p class="alu"><b style="color:var(--ink)">Shutters.</b> Outside, closed in dust storms, on impact warnings and in a solar storm (when the crew go to the shelter anyway, DR-01). The Cupola's shutters are aluminium with Kevlar and Nextel sheets.</p>
</div>
<div><div class="art" style="aspect-ratio:600/440;margin-bottom:18px">{art.window_stack()}</div>
<div class="facet"><h3>Open questions it adds</h3><ul class="alu" style="margin:0;padding-left:18px">
<li>A cut through the regolith or shield cover, and what replaces it at the window (OI-102, D-610).</li>
<li>Radiation: the window is a gap in the cover. At the unshielded surface rate, an hour a sol adds at most about 13 mSv over the stay, 2.2% of the career limit (E-084); a limit of 1 h a sol on average is proposed.</li>
<li>Heat: Mars nights are cold; window heaters, condensation and heat loss with shutters open.</li>
<li>Fire: cushions and fabric at 34 to 36% oxygen must pass the materials tests (OH-01).</li>
<li>Mass, cost and a blinded hazard review, like every other part of the design.</li></ul></div></div>
</div><div class="wrap"><p class="src" style="margin-top:22px">Outside sources: <a href="https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station/Cupola">ESA, Cupola observation module</a> (windows, shutters, window heaters, materials) · <a href="https://en.wikipedia.org/wiki/Cupola_(ISS_module)">Cupola (ISS module)</a> (80 cm central window) · <a href="https://ntrs.nasa.gov/citations/19730011184">NASA NTRS, Isogrid Design Handbook</a> · <a href="https://ntrs.nasa.gov/citations/19720025227">NASA NTRS, Delta isogrid structure analysis</a> · <a href="https://science.nasa.gov/resource/sunset-at-mars-gale-crater-curiosity">NASA, Sunset at Gale crater (Curiosity)</a> · <a href="https://science.nasa.gov/resource/bright-evening-star-seen-from-mars-is-earth/">NASA, Bright evening star seen from Mars is Earth</a>.</p></div></section>

<section class="band"><div class="wrap"><span class="kicker">THE LIVING CONCEPT</span><h2>Balance, rhythm, flow</h2><div class="grid g3">{rules}</div>
<p class="lede" style="margin-top:30px">Twenty-five living features, each tied to a drawing tag, an experiment, a decision or a named open item.</p>{themes}</div></section>'''
    return shell("base.html", "The base", "The Living Base: plan, geometry, materials, light, and the Lookout.", body)

# ---------------------------------------------------------------- food
def page_food():
    crops = "".join(f'<tr><td>{E(n)}</td><td class="num">{v:g}</td></tr>' for n, v in MENU["crops"])
    body = f'''
<section class="band"><div class="wrap">
<span class="kicker">FOOD</span><h1 style="font-size:clamp(42px,6vw,76px)">Field to table in <em>one walk</em>.</h1>
<p class="lede">Nine crops in four rooms: wheat, white potato, sweet potato, peanut, dry bean, lettuce, red bell pepper, kale and oyster mushroom. The Earth pantry supplies the rest, capped at half the calories. Residue goes back to the bioreactor and the mushroom room.</p></div></section>

<section class="band" id="bread" style="padding-top:0"><div class="wrap bread">
<div>{photo("LB-05", cls="art photo sq")}{photo_note("LB-05")}</div>
<div><span class="kicker">BREAD DAY · ONCE A WEEK</span><h2>The station <em>loaf</em></h2>
<p class="alu">Grown wheat, milled behind glass in the commons and baked for fifteen in an enclosed electric oven. The smell runs down the spine.</p>
<dl class="facts">
<dt>Crust</dt><dd>Thin and crackly, deep chestnut, a little darker than a sea-level loaf because it bakes hotter. One score that opens into a raised ear.</dd>
<dt>Crumb</dt><dd>Moist and slightly tight, warm tan, flecked with bran from the whole grain; small irregular cells, no big tunnels. It slices clean for toast.</dd>
<dt>Taste</dt><dd>Nutty and a little sweet from the whole wheat; mild, because the rise is short.</dd>
<dt>Why it looks like this</dt><dd>The cabin is 56.5 kPa, about the air pressure at 4,700 m. Low pressure makes dough rise faster and dries the surface sooner, so the bakers use less yeast, a little more water, a short proof until barely puffy, a hotter oven, and keep the loaves airtight. Water boils near 84 &deg;C.</dd>
<dt>Status</dt><dd>The bake is planning, from Earth high-altitude practice [CL]. The oven is drawn for 34% oxygen; first milling waits on the flour-dust test (OH-05).</dd><dt>Beans and grains</dt><dd>Water tops out near 84 &deg;C, so beans and whole grains go in a pressure cooker, which reaches about 113 &deg;C on the induction hob (E-084, DR-26).</dd><dt>Food tests</dt><dd>Every potato harvest is tested for its natural toxins (glycoalkaloids) and must be at or below 15 mg/kg as eaten; potatoes are grown and stored dark and peeled. Every lettuce harvest must be at or below 2,400 mg/kg nitrate (REQ-038). If test potatoes cannot meet the limit, the crop plan falls back to less white potato.</dd></dl>
<div>{chips("D-500, OI-149, OH-05, E-046, E-084, DR-26, REQ-038")}</div>
<p class="src">Outside sources for the bake: <a href="https://sunset.com/food-wine/kitchen-assistant/rising-to-occasion">Sunset, with Colorado State and University of California extension advice</a> (faster rise, proof until barely puffy, hotter oven, store airtight) · <a href="https://www.americastestkitchen.com/how-tos/5889-high-altitude-baking">America's Test Kitchen, high-altitude baking</a> (lower boiling point, faster evaporation, stronger leavening) · <a href="https://bernalilloextension.nmsu.edu/documents/bread-baking-101.pdf">NMSU Extension, adjusting yeast bread for altitude</a>. Pressure altitude and boiling point computed from the standard atmosphere and the Antoine equation [CL].</p>
<div class="grid g2" style="margin-top:18px;max-width:420px"><div class="art" style="aspect-ratio:1/1">{art.crumb_zoom()}</div><p class="src" style="align-self:end">Crumb close-up. Illustration [CL], not a photograph: no loaf has been baked at 56.5 kPa yet.</p></div>
</div></div></section>

<section class="band"><div class="wrap grid g2">
<div id="menu-app"><span class="kicker">THE 14-SOL MENU</span><h2>Pick a sol</h2><p class="alu">The menu meets the NIH reference intakes plus NASA's calcium and vitamin C rules, at about 3,020 kcal a sol. Sols 5 and 11 are EVA days with a grown EVA bar.</p>
<div class="solpick" role="group" aria-label="Choose a sol"></div><div class="sol-out" aria-live="polite"></div><p style="margin-top:16px"><a class="btn ghost" href="menus.html">Both menus, every dish, with pictures</a></p></div>
<div><span class="kicker">GROWN PER PERSON PER SOL (g)</span><h2>The P9 crops</h2>
<div class="tbl"><table><thead><tr><th>Crop</th><th>g per person per sol</th></tr></thead><tbody>{crops}</tbody></table></div>
<p class="src" style="margin-top:10px"><s>Final crop baseline P9 (DR-06, DR-07): about 340 m&sup2; of growing area and about 118 kW of growth light (C-245).</s> Crop baseline P10 (DR-87): about 355 m&sup2; of growing area and about 127 kW of growth light (E-213); the menu eats it with the same dishes (E-215), so the workbook's recipes stand, with portions shifted slightly. The workbook with recipes, nutrition and ingredients is in the <a href="library.html?q=E-046">Library</a>.</p>
<div class="facet" style="margin-top:18px"><h3>The food journey</h3><p class="alu">Weekly planting, hands-on tending, a harvest cart through the spine, the mill on bread day, cooking or quick meals, one table, and residue back to the bioreactor and mushroom room. Herbs at the galley window.</p>{chips("E-020, E-021, OI-153, OI-152, D-500")}</div></div>
</div></section>'''
    return shell("food.html", "Food", "The station loaf, the 14-sol menu and the P9 crops of the Mars to Table Living Base.", body)

# ---------------------------------------------------------------- days
def page_menus():  # 2026-11-26: both menus browsable (Christopher: "make sure our menu and the potential menus are available")
    body = f'''<section class="band"><div class="wrap">
<span class="kicker">MENUS</span><h1 style="font-size:clamp(42px,6vw,76px)">What the crew <em>eats</em>.</h1>
<p class="lede">Two complete 14-sol menus for one crewmember, built dish by dish from the crops and the Earth pantry. Version 2 is the adopted menu. Version 1 was the first candidate, kept so you can see what changed and why. Pick a menu, then a sol, or browse every dish.</p>
<div class="menu-tabs solpick" role="group" aria-label="Choose a menu"></div>
<p class="alu menu-status"></p>
<div class="facet"><span class="kicker">HOW EACH DISH IS MADE · E-144</span><p class="alu">Every dish is now walked from the harvest bin or the Earth package to the plate, on named galley machines with real reference products: scrubbing, cutting, milling, soaking, pressure cooking, roasting, griddling, washing up and waste. At cabin pressure water boils at 84.5 degC, so beans and stews go in pressure cookers set to absolute pressure, the dishwasher sanitizes with 74 degC hot water (DR-55), and nothing is fried in open oil. The galley and its oven are drawn on <a href="drawings.html#D-510">D-510</a> to <a href="drawings.html#D-512">D-512</a>. <a href="files/Recipe_process_book_v1_1.html">Read the recipe process book v1.1</a> · <a href="reports/E-144.html">E-144 report</a>. · <a href="reports/E-145.html">E-145 report</a> · <a href="reports/E-146.html">E-146 galley power</a> · <a href="reports/E-147.html">E-147 dishwasher</a> · <a href="reports/E-148.html">E-148 sourcing</a>.</p></div></div></section>

<section class="band" style="padding-top:0"><div class="wrap" id="menus-app">
<div class="grid g2">
<div><span class="kicker">BY SOL</span><h2>Pick a sol</h2><div class="solpick sols" role="group" aria-label="Choose a sol"></div><div class="sol-out" aria-live="polite"></div></div>
<div><span class="kicker">HOW THIS MENU WAS BUILT</span><h2>The rules</h2><ul class="readme alu"></ul>
<div class="facet" style="margin-top:18px"><h3>Food pictures</h3><p class="alu">Dish pictures are AI-generated concept art from each dish's real ingredient list, checked by eye for the main ingredients. They are not photographs: none of these dishes has been cooked at 56.5 kPa yet.</p></div></div>
</div>
<span class="kicker" style="display:block;margin-top:48px">EVERY DISH</span><h2>The dishes</h2><div class="dishes grid g3"></div>
<div class="grid g2" style="margin-top:48px">
<div><span class="kicker">14-SOL MEAN</span><h2>Nutrition</h2><div class="tbl nut"></div></div>
<div><span class="kicker">WHERE IT COMES FROM</span><h2>Ingredients</h2><div class="tbl ingr"></div></div>
</div>
<div class="changes" style="margin-top:48px"></div>
<p style="margin-top:28px"><a class="btn" href="files/Meal_Plan_14_Sol_v2.xlsx" download>Menu v2 workbook (Excel)</a> <a class="btn ghost" href="files/Meal_Plan_14_Sol_v1.xlsx" download>Menu v1 workbook (Excel)</a> <a class="btn ghost" href="assets/data/menus.json" download>Both menus (JSON)</a></p>
<div>{chips("E-043, E-046, DR-06, DR-07, REQ-003, REQ-038, E-084, DR-26")}</div>
<p class="src">Composition from USDA SR28. Portions were set by linear programming within half to one and a half times each recipe's nominal amounts. Nutrition standard Jy: NIH reference intakes plus NASA JSC-67378 calcium and vitamin C (DR-06).</p>
</div></section>'''
    return shell("menus.html", "Menus", "The adopted 14-sol menu and the earlier candidate menu of Feeding Potential Futures, dish by dish, with nutrition and ingredients.", body)

def page_days():
    def card(s):
        steps = "".join(f'<li><span class="when">{E(a)}</span><span>{link_ids(b)}</span></li>' for a, b in s["steps"])
        return f'''<article class="facet board {s["kind"]}" id="{re.sub(r"[^a-z0-9]+","-",s["title"].lower()).strip("-")}"><span class="chip {"leaf" if s["kind"]=="good" else "alert"}">{"Good day" if s["kind"]=="good" else "Bad day"}</span>
<h3 style="margin-top:10px">{E(s["title"])}</h3><ol class="steps">{steps}</ol><div class="outcome">{link_ids(s["outcome"])}</div><p class="sees">{link_ids(s.get("sees",""))}</p><div>{chips(s.get("refs",""))}</div></article>'''
    good = "".join(card(s) for s in C["scenarios"] if s["kind"] == "good")
    bad = "".join(card(s) for s in C["scenarios"] if s["kind"] == "bad")
    body = f'''<section class="band"><div class="wrap"><span class="kicker">GOOD AND BAD DAYS</span><h1 style="font-size:clamp(42px,6vw,76px)">Played through, <em>hour by hour</em>.</h1>
<p class="lede">{link_ids(C["scen_intro"])}</p></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><h2>Good days</h2><div class="grid g2">{good}</div></div></section>
<section class="band"><div class="wrap"><h2>Bad days</h2><div class="grid g2">{bad}</div></div></section>'''
    return shell("days.html", "Good and bad days", "Scenarios at the Mars to Table Living Base: first salad, bread day, dust storm, fire, leak, root disease.", body)

# ---------------------------------------------------------------- safety
def page_safety():
    holds = "".join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in C["holds"])
    rev = "".join(f'<tr><td>{E(g)}</td><td>{E(t)}</td><td>{E(s)}</td><td>{link_ids(h)}</td></tr>' for g, t, s, h in C["review"])
    rc = C["regcount"]
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">SAFETY STATUS</span>
<h1 style="font-size:clamp(40px,5.6vw,70px)">The AI safety gate was <em>not passed</em>.</h1>
<p class="lede">Every review of this design was done by artificial intelligence: blinded AI reviewers, AI verifiers and AI checkers with planted decoys to test them. No human safety engineer has reviewed it. Before any use, people must review both the designs and the process that produced them (DR-23, DR-25).</p></div></section>
<section class="band" style="padding-top:0"><div class="wrap grid g3">
<div class="facet"><div class="stat">{rc["confirmed"]} of {rc["groups"]}<small>Catastrophic hazard groups whose claimed safeguards two blinded checkers confirmed are drawn (C-372)</small></div></div>
<div class="facet"><div class="stat">{rc["flag"]}<small>groups flagged first for human review</small></div></div>
<div class="facet"><div class="stat">6<small>occupancy holds: tests or habitat interfaces that must pass before anyone lives here</small></div></div>
</div></section>
<section class="band"><div class="wrap grid g2">
<div><h2>Why the gate has not passed yet</h2><p class="alu">The stop rule asked whether fresh reviewers had stopped finding new kinds of Catastrophic hazard. They had not: after two rounds at 0.33 new themes per reviewer, the next rounds found 1.33 and 1.67 (C-371). Fixing each round's findings closes them, but each fresh reviewer reaches new ground (C-367). That is the strongest reason a human review is needed.</p>
<p class="alu">Known gaps: running out of water and a solar storm each have one engineered safeguard, not two; the fire escape route for spine segment 1 relies on the habitat connector (OH-04).</p>
<p><a class="btn ghost" href="files/hazard_register_status_rev_AE.csv" download>Download the hazard register (CSV)</a></p>{chips("DR-22, DR-24, DR-25, E-083, C-372")}</div>
<div><h2>Occupancy holds</h2><div class="tbl"><table><thead><tr><th>Hold</th><th>What must be shown</th><th>Lifted by</th></tr></thead><tbody>{holds}</tbody></table></div></div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><span class="kicker">HOW STRONG IS EACH CLAIM · R-04</span><h2>Five levels of evidence</h2>
<p class="alu">A hazard can be (1) identified, (2) given a control on the drawings, (3) checked by calculation, (4) reviewed by a qualified person, or (5) physically tested. These are different things. Today nothing in this design is above level 3: no control has been reviewed by a person or tested.</p>
<div class="tbl"><table><thead><tr><th>Occupancy hold</th><th>Level reached</th><th>Written test that lifts it</th></tr></thead><tbody>
<tr><td>OH-01 materials, wiring, batteries</td><td>3, checked by calculation</td><td>TP-01, TP-02, TP-04, TP-06, TP-08</td></tr>
<tr><td>OH-02 dry wheat and straw</td><td>3</td><td>TP-01 (straw), TP-02</td></tr>
<tr><td>OH-03 habitat oxygen removal</td><td>2, an interface requirement on the habitat (IR-01)</td><td>by the habitat builder</td></tr>
<tr><td>OH-04 second connector</td><td>2, an interface requirement (IR-02)</td><td>by the habitat builder</td></tr>
<tr><td>OH-05 flour dust</td><td>3</td><td>TP-03</td></tr>
<tr><td>OH-06 spine cover impact</td><td>2; the shell is not chosen (HOLD 60)</td><td>TP-09, after desk work sets the threat</td></tr>
</tbody></table></div>
<p class="src">The <s>26</s> <s>28</s> 35 written test procedures (TP-01 to TP-28 and P1 to P7, plus the six Earth-twin failure tests T1 to T6), each with its pass rule fixed before any test: <s><a href="reports/TP-V5.html">Earth-twin test procedures v5</a></s> Earth-twin test procedures v7 (TP-01 to TP-28; in the Drive folder and the library). None has been run.</p></div></section>
<section class="band"><div class="wrap"><span class="kicker">WHEN THINGS BREAK · E-199, E-201</span><h2>Failure cases, by operating state</h2>
<p class="alu">Modelled results, not tests. Food holds up in every case tested; oxygen and water are the weak points. The design basis is one failure at a time.</p>
<div class="tbl"><table><thead><tr><th>State</th><th>Case</th><th>Food kept</th><th>Oxygen the habitat must add</th><th>Water</th><th>Outcome</th></tr></thead><tbody>
<tr><td>Nominal</td><td>No failure</td><td>100%</td><td>5.2 kg/d</td><td>reserve 9.4 d if the habitat supply stops</td><td>pass</td></tr>
<tr><td>Single failure (design basis)</td><td>Lose one growth room</td><td><s>73 to 77%</s> 74 to 76% (E-210)</td><td>7.7 to 9.7 kg/d</td><td></td><td>G2 to G4 failed the preregistered 7.8 kg/d mark (1.5 times nominal); the habitat supply is now sized for 10 kg/d (DR-78, IR-10)</td></tr>
<tr><td>Single failure</td><td>No CO2 return for 30 days</td><td>47%</td><td>about 13 kg/d</td><td></td><td><b>fails</b> the 10 kg/d supply</td></tr>
<tr><td>Single failure</td><td>Residue digester down 30 days</td><td>100%</td><td>the habitat must remove about 1.4 kg/d</td><td>about 61 kg/d of vapour to the habitat (IR-12)</td><td>pass with DR-81 (dry and burn)</td></tr>
<tr><td>Single failure</td><td>One room's condensate pump stops</td><td></td><td></td><td>shared reserve empties in 14 to 45 h</td><td>failed as found; a standby pump and a make-up shutoff added (DR-79), not tested</td></tr>
<tr><td>Single failure</td><td>Habitat water supply lost</td><td></td><td></td><td>reserve 9.4 d at plan, 2.3 d at the bound</td><td>pass at plan; needs 97.1% condensate recovery (TP-16)</td></tr>
<tr><td>Double failure (beyond design basis)</td><td>Two rooms, or a room with a reactor or CO2 return</td><td>35 to 66% (E-210: unchanged)</td><td>9.4 to 15.1 kg/d</td><td></td><td>most <b>fail</b> on oxygen; accepted as residual risk for the habitat team (DR-79, G214)</td></tr>
<tr><td>Evacuation or mission end</td><td colspan="5">Not yet defined. Which conditions end crop work, or the stay, is open item OI-258.</td></tr>
</tbody></table></div>{chips("E-199, E-201, DR-78, DR-79, DR-81")}</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><span class="kicker">ADDED 2026-11-29 · ADDENDUM A1</span><h2>New hazard groups G210 to G215</h2>
<div class="tbl"><table><thead><tr><th>Group</th><th>Hazard</th><th>Severity</th><th>Status</th></tr></thead><tbody>
<tr><td>G210</td><td>Charged 10 MPa nitrogen bottles in each growth room (drain-down push)</td><td>Critical</td><td>draft, not reviewed</td></tr>
<tr><td>G211</td><td>Coolant half loop drains while the room is running</td><td>Marginal</td><td>draft, not reviewed</td></tr>
<tr><td>G212</td><td>Wet residue while the digester is down</td><td>Critical</td><td>controlled in design by DR-81 (dried and burned the same day), not reviewed</td></tr>
<tr><td>G213</td><td>One room drains the shared make-up water</td><td>Critical as found</td><td>controlled in design by DR-79, not reviewed</td></tr>
<tr><td>G214</td><td>Double failures exceed the habitat oxygen supply</td><td>Critical</td><td>accepted residual risk (DR-79), not reviewed</td></tr>
<tr><td>G215</td><td>Drinking-water biocide stunts every growth room at once</td><td>Critical</td><td>controlled in design (removal cartridge, E-206), not reviewed</td></tr>
</tbody></table></div>
<p><a class="btn ghost" href="files/hazard_register_addendum_A1.csv" download>Download addendum A1 (CSV)</a></p></div></section>
<section class="band" style="padding-top:0"><div class="wrap narrow"><div class="facet"><span class="kicker">SINCE THE AI REVIEW PHASE CLOSED</span><h3>Corrections found by calculation</h3><p class="alu">E-084 and E-085 (2026-11-25) found and corrected four things: the potato toxin limit had dropped out of the crop model (now a harvest test, REQ-038); the hatch equalization valve was too small for its own claim (now 0.25 m); the first CO2 orifice sizing fell short (now 0.91 mm, filtered); and nine table cells on the drawings had text running past their borders (new check D13). Rev AG carries the fixes. None of this has been re-checked by the blinded checkers or by a person.</p>{chips("E-084, E-085, DR-26, C-373, C-375, C-380")}</div></div></section>
<section class="band"><div class="wrap"><h2>Human review list</h2><p class="alu">The {rc["flag"]} hazard groups to put in front of a human reviewer first, and what the two blinded AI checkers concluded.</p>
<div class="tbl"><table><thead><tr><th>Group</th><th>Hazard</th><th>AI checkers</th><th>Hold</th></tr></thead><tbody>{rev}</tbody></table></div>
<p class="src" style="margin-top:12px">"Rejected by both" on G058 means the checkers did not accept that every Catastrophic hazard has two independent engineered safeguards. The drawings say the same thing openly.</p></div></section>'''
    return shell("safety.html", "Safety status", "Safety status of Feeding Potential Futures: AI safety gate not yet passed; human review required.", body)

# ---------------------------------------------------------------- drawings
SHEET_NOTE = {"D-410": "Robotic harvest work cell", "D-411": "Harvest cell parts list", "D-412": "Harvest power and control one-line", "D-413": "Harvest safety and sequence", "D-415": "Mars shared harvest cell and tray carry routes", "D-414": "Harvest cell details", "D-800": "Adoption variants and partner interfaces", "D-001": "Index, notes, abbreviations", "D-002": "Symbols, line types, tags", "D-003": "Holds and open items", "D-004": "Revision history (complete)", "D-006": "Revision history (continued)", "D-005": "Hold register continued and open items",
              "D-100": "System block diagram", "D-200": "Electrical one-line", "D-201": "Moon power one-line", "D-202": "Earth twin power one-line", "D-203": "Mars power one-line", "D-204": "Power chain and converter station", "D-205": "Feeder, breaker and main bus schedule", "D-206": "Main board and essential bus locations", "D-207": "Protection, fault currents and coordination", "D-210": "Essential buses", "D-300": "Water, nutrient, condensate P&ID",
              "D-301": "Water-side sizes, set points and tank fittings", "D-302": "Nutrient dosing and residue transfer", "D-310": "Air, CO2, O2 and heat P&ID", "D-311": "Growth room air and LED cold plates", "D-320": "Heat rejection P&ID", "D-330": "Emergency heat sink P&ID", "D-331": "Emergency loop outside P&ID", "D-340": "Power-free heater P&ID",
              "D-400": "Pressure vessel arrangement, with the Lookout room", "D-401": "Moon site plan", "D-402": "Earth twin site plan", "D-403": "Mars site plan", "D-405": "Gravity register", "D-406": "Moon dust lock", "D-407": "Earth chamber and saddles", "D-408": "Earth crew lock", "D-409": "Earth cooling", "D-500": "Commons process P&ID", "D-510": "Galley plan and cooking-line elevation", "D-511": "Galley crop-to-plate flow", "D-512": "Galley equipment list and power", "D-600": "Safety functions", "D-610": "Safety requirements",
              "D-611": "Design basis and test plan", "D-612": "Alarm and trip set points", "D-501": "Residue loop flows and sizing", "D-321": "Module coolant loop sizing", "D-620": "Fire, pressure and explosion protection", "D-700": "Alarms, egress, storm path"}
def copy_model_renders():  # E-124
    import shutil
    os.makedirs(os.path.join(S, "model"), exist_ok=True)
    from PIL import Image as _I
    for n in ("view_cutaway", "view_hatch_end", "view_work_area"):
        _I.open(f"/home/claude/m2t_research/E128/model/{n}.png").convert("RGB").resize((1200, 675), _I.LANCZOS).save(os.path.join(S, "model", n + ".webp"), quality=86)
copy_model_renders()

def page_drawings():
    cards = []
    for f in sorted(glob.glob(os.path.join(S, "drawings", "D-*_full.webp"))):
        b = os.path.basename(f); sid = b[:5]; stem = b[:-len("_full.webp")]
        title = SHEET_NOTE.get(sid, stem)
        cards.append(f'<a class="sheet" id="{sid}" href="drawings/{stem}.pdf" data-full="drawings/{b}" data-pdf="drawings/{stem}.pdf" data-title="{sid} {E(title)}">'
                     f'<img loading="lazy" src="drawings/{stem}_thumb.webp" alt="Sheet {sid}: {E(title)}" width="900" height="582"><div class="cap"><b>{sid} · Rev AZ</b>{E(title)}</div></a>')
    body = f'''<section class="band"><div class="wrap"><span class="kicker">DRAWINGS · REV AL · 2026-11-25</span><h1 style="font-size:clamp(42px,6vw,76px)">Every sheet, <em>open</em>.</h1>
<p class="lede">Twenty-two sheets. For Mars: block diagram, electrical one-lines, P&amp;IDs for water, air, heat and the power-free heater, the pressure vessel arrangement, the commons process, safety functions and requirements, the test plan, fire protection, and alarms and egress. For the Moon: the power one-line (D-201) and the site plan at the lunar south pole (D-401). For the Earth twin: the power one-line (D-202) and the Fresno site plan (D-402). Concept drawings, not for construction. {LABEL}.</p>
<p><a class="btn" href="files/Mars_to_Table_Drawing_Package_Inc2_RevFD.pdf" download>Download the full package (PDF)</a></p></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="sheets">{"".join(cards)}</div>
<p class="src" style="margin-top:18px">Click a sheet to open it; click the drawing to zoom. Each sheet also opens as its own PDF. Holds on the sheets mark undecided items: do not assume them.</p></div></section>
<dialog class="viewer" aria-label="Drawing viewer"><div class="vbar"><span class="ttl"></span><span><a class="btn ghost dl" href="#" download>PDF</a> <button class="close" type="button">Close</button></span></div><div class="pane"><img alt=""></div></dialog>'''
    return shell("drawings.html", "Drawings", "All Rev AZ engineering drawings of the Mars to Table food system, viewable and downloadable.", body)

# ---------------------------------------------------------------- answers
QA = [
 ("Mission and diet", [
  ("What is it for?", "A crop and food system for a crew of 15 on the Mars surface for 500 sols (513.75 Earth days), with Earth food capped at half the calories. It started from the NASA Deep Space Food Challenge rules and continues as an open technical package.", "REQ-001, REQ-002, REQ-003, DR-05"),
  ("How much of the food is grown?", "The crops are sized to grow 52.5% of calories, a margin over the 50% rule. The 14-sol menu as eaten is <s>50.7% grown (Earth food 49.3% including EVA bars)</s> 52.6% grown with EVA days on the P10 harvest (E-215). Startup matters: planting on arrival, only about 40.8% was grown over the whole stay on the earlier P9 plan (E-047, not yet rerun for P10, OI-274), so a 0.5 t Earth food bridge covers the first months.", "DR-06, E-046, C-249, DR-09"),
  ("Does it meet nutrition requirements?", "Standard Jy: NIH reference intakes (highest adult value) plus NASA JSC-67378 calcium and vitamin C of at least 125 mg; fibre capped at 55 g; protein 1.2 to 1.8 g per kg. Iron and the phosphorus to calcium ratio exceed JSC-67378 and are stated openly.", "DR-06, DR-07, REQ-018, E-046"),
  ("Which crops, and why those?", "<s>P9:</s> P10 (DR-87), the same crops in larger amounts: whole and milled wheat, white potato, sweet potato, peanut, dry bean, lettuce, red bell pepper, kale and oyster mushroom. Chosen by least whole-system mass under the nutrition rules with variety floors; pepper fixes vitamin C, peanut fills calories.", "C-245, C-124, E-005, REQ-019")]),
 ("Power, mass and volume", [
  ("How much power?", "<s>P9 needs about 118 kW of growth light.</s> The P10 crop plan needs about 127 kW of growth light (E-213, DR-87). Distribution is 160 V dc primary, 120 V dc at the loads. The connected peak is about 317 kW for the earlier P9 plan; the D-205 feeder schedule shows 337 kW on the main bus and E-213 gives 283.4 kW design load for P10. These use different boundaries and are not yet reconciled (OI-263). Two essential buses keep survival loads running through any single failure checked.", "C-245, DR-14, C-314, DR-16, C-321"),
  ("What does it weigh?", "Mass is reported as equivalent system mass in several cases. The main case (Moon on fission, unshielded, design power) reached about 121 t before later additions such as true pressure vessels (+42.0 t on D-400; <s>+31.5 t</s> at the first sizing, E-059) and the Mars power-free heater (3.0 to 3.4 t). No single rolled-up current figure has been recomputed yet.", "C-258, C-298, DR-19"),
  ("How big is it?", "Commons C1 and four growth rooms, each a vessel <s>8.4 m</s> 7.7 m across (growth modules <s>19.7 m</s> <s>20.9 m</s> <s>21.4 m</s> 17.4 m long overall (DR-46), commons 16.5 m, each flown as two halves), on a <s>28.2 m</s> 26.1 m spine; about <s>340 m²</s> 355 m² of growing area (P10, DR-87, DR-88). Real pressure vessels raise pressurised volume from 1,612 to <s>5,050 m³</s> <s>about 4,556 m³ (E-105)</s> <s>about 4,596 m³ (E-113)</s> <s>about 4,615 m³ (E-117)</s> about 3,879 m³ with the shorter rooms and their upper rack tier (E-128).", "D-400, C-298, C-245, E-121, E-128")]),
 ("Life support", [
  ("How does it work with life support?", "Each growth room has its own air loop. <s>The crops make about 88% of the crew's oxygen when residue recycling is balanced; the habitat must remove the surplus (hold OH-03).</s> Over a whole day the crops make less oxygen than the crew uses, so the habitat supplies about 4.7 kg a day of make-up oxygen (IR-10, E-193, E-217); within the day it must still remove short surges while the lights are on (hold OH-03, E-204). A bioreactor and oxidiser return carbon and nutrients from residue.", "E-020, E-021, OH-03, D-310"),
  ("What atmosphere is it designed for?", "56.5 kPa with 34% oxygen (designed to 36%, screened at 40%), plus a lower-oxygen variant at 66.2 kPa and 28.5%. Escape breathing gas must be oxygen-enriched at cabin pressure.", "DR-20, C-360, REQ-036, C-356"),
  ("What happens if all power is lost?", "Sealed methane and oxygen burners outside each growth room, with millivolt gas valves that need no power, keep crops above 10 °C for about 100 h of repair time. Self-acting freeze valves drain lines. The crew shelter in the habitat.", "DR-18, DR-19, D-340, C-336")]),
 ("Safety", [
  ("Has it been safety reviewed?", "Only by AI. The AI safety gate has not yet been passed. Two blinded checkers confirm safeguards are drawn for 62 of 63 Catastrophic hazard groups; 15 groups are flagged for human review. Human review of the designs and process is required before any use.", "DR-25, C-372, C-371"),
  ("Fire at 34% oxygen?", "No open flame inside the base. Room smoke detection two of three, water mist in every module and spine segment, cooking on qualified appliances, mill inerted with CO2. Material fire behaviour at this oxygen level is an occupancy hold until tested.", "C-358, C-349, OH-01, OH-02, OH-05, D-620"),
  ("Can crew get out?", "<s>Every room has two ways back to the habitat.</s> Every room has two ways back once the habitat builds its second connector (IR-02); until then a fire in the first spine segment leaves C1, G1 and G3 one route (corrected by E-212). With any one spine segment on fire every module has a route within 16 minutes nominal, 30 conservative; 60-minute supplied-gas sets last about 54 minutes at cabin pressure.", "DR-15, C-337, C-357, D-700"),
  ("Is the grown food itself safe?", "Two natural chemicals set limits. Potatoes make glycoalkaloids: at 469 g a day the margin regulators want is held only if tubers stay at or below about 15 mg/kg as eaten, so every harvest is tested, potatoes are grown and stored dark and peeled, with less white potato as the fallback. Lettuce nitrate is held at or below 2,400 mg/kg. Both are requirements (REQ-038, DR-26).", "E-084, C-373, C-374, DR-26, REQ-038"),
  ("What if a room is holed?", "Holes up to 25 mm in a growth room or the commons, and up to 10 mm in a spine segment, leave at least 24 minutes before the air is too thin; a 100 mm hole leaves <s>3 to 6 minutes</s> about 2.5 to 3.5 minutes in the shorter rooms (E-128), enough to walk to the hatch. With the hatch valve open, the corridor segment reaches the crew oxygen limit in <s>about 5 minutes</s> about 3.8 minutes at the current room size (E-134). The hatch equalization valve was enlarged to 0.25 m after the calculation showed 0.20 m was too small for its claim.", "E-084, E-128, E-134, C-375, C-376, D-400, DR-26"),
  ("How is CO2 enrichment kept safe?", "Crops get extra CO2, but a 0.91 mm filtered orifice on a 150 kPa supply caps the flow: even stuck open with no crop uptake it takes about 3 hours to reach the crew limit of 3 mmHg, and CO2 is watched 2 of 3 at crew height.", "E-084, C-377, D-610, D-310"),
  ("Radiation and solar storms?", "The greenhouse is unshielded with a storm shelter in the habitat and automation for no-entry periods. For a full-time plant specialist on Mars it adds about 14 mSv over 500 sols, about 2% of the career limit.", "DR-01, E-013, REQ-025")]),
 ("Crew time and operations", [
  ("How much crew time?", "Semi-automated plant care and a cafeteria-style kitchen bring the food system to about 68 hours a week, inside the 90-hour plan. Maintenance adds about 11 crew hours a week. Staple-crop robots are not yet demonstrated.", "E-016, E-018, C-328")]),
 ("The Moon plan", [
  ("How is the Moon plan different from Mars?", "Inside, nothing: the same crops, menu, rooms and safety design. Outside, five things change: crop CO2 comes from burning crop waste (no air to draw from), power comes from four fission reactors, the crew rotates every 171 days, the Lookout faces Earth on the horizon, and the base keeps an Earth clock because the pole has no day and night.", "E-088, DR-28, DR-29, DR-31"),
  ("Where on the Moon?", "A sunlit ridge near the lunar south pole, between Shackleton and de Gerlache craters as a reference [CL], to be matched to NASA's final Artemis landing choice.", "DR-28, E-088"),
  ("How is it powered, and what if a reactor fails?", "Four 100 kW fission units 3.06 km out. <s>Any one can fail with no change. With two down the crop lights dim to about 61%, with three down about 20%, and life-support loads are never cut. A 2.0 t food reserve covers even three down until the next crew flight; only if all four fail is an extra food flight called up.</s> <s>With one down the crop lights dim to about 90% (86.5 to 88.8% if the harvest robots stay on); with two down about 53%; with three down about 15%. The 2.0 t food reserve lasts about 1,400 days with one down and about 300 days with two; with three down it runs out about 5 days before the next crew flight.</s> With the bigger crop plan (DR-87, E-216): one down dims the crop lights to about 84% (81 to 83% if the harvest robots stay on); two down about 49%; three down about 14%. Life-support loads are never cut. The 2.0 t food reserve lasts about 850 days with one down (about 700 with the robots on) and about 265 days with two; with three down it runs out about 14 days before the next crew flight, which an extra food flight covers (DR-52). <s>Earlier E-212 wording: about 91%, 54% and 16%; about 1,580 and 305 days; 2 days short.</s> Those figures came from a superseded table in the plan; fixed by E-216. No service today can promise a fast lunar delivery, so the base carries more food instead.", "DR-31, DR-36, DR-52, E-091, E-093, E-099, E-177, E-200, E-212, E-216"),
  ("How much radiation does the crew get?", "Three shifts of about 171 days keep each person at about 35% of NASA's 600 mSv career limit. The reactors are far enough away to add at most 10 mSv per shift even working outside all the time.", "DR-29, E-091"),
  ("How do the crops get CO2 without air?", "Every day the residue loop <s>oxidizes about 89%</s> is modeled to oxidize about 89% of the inedible crop waste and feed the CO2 back to the crops. That figure is an earlier model value (E-088), not measured and not yet rerun against the later carbon and oxygen balance (OI-261, OI-264). A 270 kg liquid CO2 tank covers startup and outages.", "E-088, E-089"),
  ("How is the Moon base built?", "Pad first, then reactors, then the rooms (two rigid 7.7 m halves bolted together on site, DR-39), then regolith cover, fit-out and first planting. Robots can be driven from Earth with about a 1.3 second delay.", "DR-39, E-104, D-401")]),
 ("The Earth plan", [
  ("Why build a twin on Earth?", "To test the base before anything flies: the same crops, racks, loops, menu and safety logic, near Fresno, with one room at the real Moon and Mars air.", "DR-28, DR-33"),
  ("Why only one room at Moon and Mars pressure?", "On Earth the outside air pushes in on a room held at 56.5 kPa, so that room must be a steel vacuum chamber <s>about 11 mm</s> about 10 mm thick, against about 2.4 mm for the flight rooms. One such room tests what matters; five would be very heavy and costly.", "E-094, E-108, DR-33"),
  ("How is the twin cooled?", "With air, not water: air-cooled chillers on warm days and a dry cooler bank alone in cold weather. Dry coolers by themselves cannot make water cold enough for the dehumidifying coils on a 40 C day. A water-evaporating cooler would use about 9.5 tonnes of water a day in a dry valley.", "E-094, DR-34, E-138"),
  ("Who does the community version feed?", "Remote northern towns. One room of fresh produce gives about 131 people one portion a day, or 26 people the full 400 g of fruit and vegetables the WHO recommends.", "DR-34, E-096"),
  ("Is anyone at risk entering the low-pressure room?", "Stepping from normal air into 56.5 kPa can cause decompression sickness, and the lock air alone would be low in oxygen, so nobody enters until a lock procedure with oxygen and a prebreathe is set with a specialist physician.", "G198, G205, E-098, HOLD 85")]),
 ("Process and openness", [
  ("How was this checked?", "Each experiment fixes its measuring method and pass rule before results, includes a fair comparison or planted decoy, and reports either way. Claims earn stronger words only after independent checks. Superseded claims stay visible, struck through.", "E-083, C-370, C-353")],),
 ("", [
  ("Can I use it?", "It is shared openly with credit and no patents (DR-08, DR-13). It is a concept: human engineering review is required before any use.", "DR-08, DR-13")]),
]
def page_answers():
    blocks = []
    for grp, qs in QA:
        items = "".join(f'<details class="rec"><summary style="cursor:pointer;font:400 24px/1.25 var(--serif);color:var(--ink)">{E(q)}</summary><p class="alu" style="margin-top:10px">{link_ids(a)}</p><div>{chips(r)}</div></details>' for q, a, r in qs)
        blocks.append((f'<h2 style="margin-top:34px">{E(grp)}</h2>' if grp else "") + items)
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">ANSWERS</span><h1 style="font-size:clamp(42px,6vw,76px)">Ask your <em>own</em> question.</h1>
<p class="lede">Short answers for agencies, engineers and crews, each with the evidence one click away. If your question is not here, search the full record: {len(CAT["Experiments"]["rows"])} experiments, {len(CAT["Claims"]["rows"])} claims, {len(DEC)} decisions, {len(CAT["OpenItems"]["rows"])} open items and {len(CAT["Sources"]["rows"])} sources.</p>
<form action="library.html" style="margin:22px 0"><label class="mute" for="aq">Search the record</label><input class="search" id="aq" name="q" placeholder="for example: escape gas, sweet potato, LED drivers, D-340"></form>
{"".join(blocks)}</div></section>'''
    return shell("answers.html", "Answers", "Short answers about the Mars to Table food system for agencies, engineers and crews, with evidence links.", body)

# ---------------------------------------------------------------- library
def page_library():
    body = f'''<section class="band"><div class="wrap" id="lib-app"><span class="kicker">LIBRARY · THE WHOLE RECORD</span><h1 style="font-size:clamp(42px,6vw,76px)">Everything, <em>searchable</em>.</h1>
<p class="lede">The research catalog, all decisions and every experiment report, as kept. Search by word or ID (C-245, DR-19, D-340).</p>
<label class="mute" for="lq">Search</label><input class="search" id="lq" type="search" placeholder="Search experiments, claims, decisions, open items, sources" autocomplete="off">
<div class="tabs" role="group" aria-label="Filter by record type"></div><p class="count" aria-live="polite"></p><div class="results"></div>
<p class="src" style="margin-top:20px">Downloads: <a href="files/hazard_register_status_rev_AE.csv" download>hazard register (CSV)</a> · <a href="files/Mars_to_Table_Drawing_Package_Inc2_RevFD.pdf" download>drawing package (PDF)</a> · <a href="assets/data/catalog.json" download>research catalog (JSON)</a> · <a href="assets/data/menu.json" download>14-sol menu (JSON)</a></p></div></section>'''
    return shell("library.html", "Library", "Search the full Mars to Table research record: experiments, claims, decisions, open items, sources and reports.", body)

# ---------------------------------------------------------------- reports
BAR = ('<div style="position:sticky;top:0;z-index:9;background:#05070c;color:#eef2f6;font:14px/1.4 system-ui,sans-serif;padding:8px 14px;border-bottom:1px solid #333">'
       '<a href="../library.html" style="color:#f3c98f">&larr; Mars to Table Library</a> &nbsp;·&nbsp; Experiment report as kept. <b>' + LABEL + '.</b> Desk result: analytically addressed, physically unverified (no test or maker data behind it; R-03 C7).</div>')
BAR_OLD = ('<div style="position:sticky;top:0;z-index:9;background:#05070c;color:#eef2f6;font:14px/1.4 system-ui,sans-serif;padding:8px 14px;border-bottom:1px solid #333">'
       '<a href="../library.html" style="color:#f3c98f">&larr; Mars to Table Library</a> &nbsp;·&nbsp; Experiment report as kept. <b>' + LABEL + '.</b></div>')

def reports():
    idx = []
    for f in sorted(glob.glob(os.path.join(S, "reports", "E-*.html"))):
        t = open(f, encoding="utf-8", errors="replace").read()
        t = t.replace('<meta name="robots" content="noindex,nofollow">', '<meta name="robots" content="index,follow">')  # 2026-12-03: site opened to search engines (CBH)
        if 'name="robots"' not in t:
            t = re.sub(r"(<head[^>]*>)", r'\1<meta name="robots" content="index,follow">', t, count=1, flags=re.I) if re.search(r"<head", t, re.I) else '<meta name="robots" content="index,follow">' + t
        if BAR_OLD in t: t = t.replace(BAR_OLD, BAR)  # R-03 C7: relabel existing report bars
        if "Mars to Table Library" not in t:
            t = re.sub(r"(<body[^>]*>)", r"\1" + BAR, t, count=1, flags=re.I) if re.search(r"<body", t, re.I) else BAR + t
        open(f, "w", encoding="utf-8").write(t)
        m = re.search(r"<title>(.*?)</title>", t, re.I | re.S) or re.search(r"<h1[^>]*>(.*?)</h1>", t, re.I | re.S)
        title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else os.path.basename(f)[:-5]
        txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", t, flags=re.S | re.I)))
        idx.append({"id": os.path.basename(f)[:-5], "title": title[:200], "text": txt[:6000]})
    json.dump(idx, open(os.path.join(S, "assets/data/reports.json"), "w"))
    return len(idx)

def open_to_search(S):
    # 2026-12-03: whole site opened to search engines at Christopher's request; was Disallow and X-Robots-Tag noindex. Moved-page stubs keep noindex.
    SITE = "https://feeding-potential-futures.netlify.app/"
    open(os.path.join(S, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: " + SITE + "sitemap.xml\n")
    open(os.path.join(S, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    urls = []
    for root, _, files in os.walk(S):
        for fn in files:
            if not fn.endswith(".html"): continue
            fp = os.path.join(root, fn); rel = os.path.relpath(fp, S).replace(os.sep, "/")
            if rel.startswith("files/superseded/"): continue
            head = open(fp, encoding="utf-8", errors="replace").read(3000)
            if "noindex" in head or 'http-equiv="refresh"' in head: continue
            urls.append(SITE + ("" if rel == "index.html" else rel))
    open(os.path.join(S, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{E(u)}</loc></url>\n" for u in sorted(urls)) + "</urlset>\n")
    return len(urls)

if __name__ == "__main__":
    pages = {"index.html": page_index(), "moon.html": page_moon(), "earth.html": page_earth(), "base.html": page_base(), "food.html": page_food(), "menus.html": page_menus(), "days.html": page_days(),
             "safety.html": page_safety(), "drawings.html": page_drawings(), "answers.html": page_answers(), "library.html": page_library()}
    for k, v in pages.items():
        open(os.path.join(S, k), "w", encoding="utf-8").write(v)
    n = reports()
    open_to_search(S)
    print("pages", len(pages), "reports", n)
