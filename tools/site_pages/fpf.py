#!/usr/bin/env python3
"""E-130: Feeding Potential Futures site. Story-first rebuild requested by Christopher (2026-11-26 17:32):
clear purpose, the Moon, Mars and Earth clearly separated, drawings explained, restaurant menus per location,
open problems shown plainly. Reuses helpers and the Safety, Library, Questions and report pages from build.py.
[CL] marks Claude-originated choices. AI safety gate not yet passed; human review required."""
import json, os, glob
import build as B
import qc_page as QC
import fpf_e132 as X
import fpf_e212 as Y
from build import shell, chips, photo, photo_note, E, S, ROOT

DX = json.load(open(os.path.join(ROOT, "data/drawings_explained.json")))["sheets"]
SHEETS = {d["id"]: d for d in DX}

def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}">{E(t)}</a>' for t, u in links) + "</p>"

TIMELINE_SRC = [("Boeing: Artemis II back on Earth, 10 Apr 2026", "https://www.boeing.com/features/2026/04/artemis-ii-crew-back-on-earth-after-historic-lunar-flyby"),
                ("CGTN: NASA moves the landing to Artemis IV in 2028", "https://news.cgtn.com/news/2026-02-28/NASA-postpones-crewed-lunar-landing-to-2028-adds-new-Artemis-mission-1L7FeQ4wPXG/p.html"),
                ("Aerospace America: Artemis III in 2027, landings from 2028", "https://aerospaceamerica.aiaa.org/nasa-eyeing-year-end-tanking-test-and-summer-2027-launch-for-artemis-iii/"),
                ("Asia Times: China targets 2030", "https://asiatimes.com/2026/04/us-china-space-race-shifts-into-a-higher-lunar-gear"),
                ("Reuters factbox: ILRS basic model by 2035", "https://www.aol.com/articles/factbox-chinas-crewed-lunar-programme-114353660.html"),
                ("azmth.space: Starship and Mars, status Nov 2026", "https://azmth.space/mars/missions/starship-mars"),
                ("azmth.space: humans to Mars, status Nov 2026", "https://azmth.space/mars/missions/humans-to-mars")]

TIMELINE = [("April 2026", "Artemis II", "Four astronauts fly around the Moon and home in ten days, farther from Earth than anyone before."),
            ("2027", "Artemis III", "Now a crewed test in Earth orbit: Orion docks with a commercial lunar lander."),
            ("2028", "Artemis IV", "NASA's target for the first crewed landing since 1972, near the lunar south pole, then about one landing a year."),
            ("By 2030", "China's first crewed landing", "Two of a crew of three to walk on the Moon, followed by a research station."),
            ("By 2035", "International Lunar Research Station", "A basic crewed station, open to partners, planned by China and Russia."),
            ("2028 to 2029", "The next Mars windows", "SpaceX set aside the 2026 window to put the Moon first and offers Mars cargo from 2028. No country yet funds a crewed Mars mission."),
            ("2030s [CL]", "A base like this on the Moon", "Long stays need food grown on site. This is the earliest this design could plausibly fly, an illustration, not a schedule."),
            ("2040s [CL]", "A base like this on Mars", "Two-year round trips make a garden a necessity, not a luxury. Illustrative, not a schedule.")]

def timeline():
    li = "".join(f'<li><span class="when">{E(w)}</span><b>{E(t)}</b><span>{E(d)}</span></li>' for w, t, d in TIMELINE)
    return f'<ol class="timeline">{li}</ol>' + src(*TIMELINE_SRC)

STATUS = {"work": ("Being worked", "warm"), "draw": ("Known, not yet drawn", "ice"), "none": ("No solution identified yet", "alert"), "people": ("Needs people, not AI", "alert"), "done": ("Solved", "leaf")}
OPEN = {
 "shared": [
  ("none", "Fire and materials at 36% oxygen", "Materials behave differently in oxygen-rich air at 56.5 kPa, and no public test data exist at this condition. The tests are written (D-611); the answer is unknown until they run.", "D-611, OH-01"),
  ("people", "Human safety review", "Every review so far was done by AI, and the AI safety gate has not yet been passed. A human safety engineer, a flight surgeon and fire specialists must review the design.", "DR-25"),
  ("work", "Harvest robots for the staple crops", "A plants-to-machine harvest cell is now drawn for every growth room (D-410) with a full parts list, wiring, safety stops and routine (D-411 to D-414), and screened (E-132, E-133): trays come to a fixed robot, so it never searches crowded rows. Robots that pick inside rows still succeed only about 6 times in 10 at best, and no harvest robot has flown. Reliability stays unproven until the Earth bench test runs.", "D-410 to D-414, E-132, E-133, DV-196"),
  ("work", "Tray elevators for the upper tier", "Each room's crown holds a second rack level (DR-46). The elevators that bring those trays down still need their mass, power, reliability and tray cycle.", "OI-110"),
  ("done", "Time to leave a holed room and its corridor", "Recomputed: with the hatch valve open against a 100 mm hole, the corridor reaches the oxygen limit in about 3.8 minutes (was about 5, for the old larger rooms).", "E-134, D-400"),
  ("draw", "Hatch seal material", "Chosen by test against oxygen, cold and dust.", "OI-102"),
 ],
 "moon": [
  ("none", "Do the crops survive weeks at <s>a fifth of</s> a seventh of their light?", "If reactors fail, the load-shed plan dims crop lights to <s>about 20%</s> about 14% with one reactor left, or 84% with one out (E-216). With one left, the 2.0 t Earth food reserve lasts about 157 days against the 171.2-day gap between crew flights, so an extra food flight is planned (DR-52); E-220's day-by-day model gives 157 to 206 days. No study shows wheat, potato or the others surviving weeks like that. A test on the Earth twin is proposed.", "E-099, HOLD 78"),
  ("work", "The Moon's own drawing sheets", "Drawn: power chain and converter station (D-204, E-136), a gravity register for every function gravity drives (D-405) and a dust lock (D-406, E-137). The structure stands unchanged at one-sixth gravity; the heater loop gets wider pipes on the Moon.", "OI-195"),
  ("work", "A lunar dust hazard set", "Dust lock drawn (D-406): air always flows outward and the inner hatch opens only below NASA's lunar dust limit, about 5 minutes after a normal entry. Seal and filter wear still open.", "E-137, D-406, HOLD 113, 114"),
  ("work", "Load-shed set points", "How far each light dims as reactors drop out, written as set points.", "HOLD 78, E-091"),
 ],
 "mars": [
  ("work", "The Mars power source", "Four 100 kW fission units about 3 km out, the same kind as the Moon (decided, DR-50). Solar that keeps the crops lit through a four-month dust storm would weigh about 125 t, twice the reactors. Siting, converter station and set points are still open.", "E-135, D-203, HOLD 103 to 105"),
  ("work", "A Mars site plan", "Drawn (D-403): reactors, a stabilized landing pad 2 km out, radiators, an intake that feeds the crops CO2 from the Martian air, and ground ice, on a northern plain such as Arcadia Planitia. Pad surface and the intake rating are open.", "E-135, D-403, HOLD 106, 107"),
  ("done", "Heat with no power", "Stored methane and oxygen burners outside each room hold the crops above 10 degC for 100 hours by design calculation, not yet tested (DR-18, DR-19); the gas can later be made on Mars.", "DR-19, D-340"),
 ],
 "earth": [
  ("people", "Entering the true-pressure room", "Stepping from sea-level air into 56.5 kPa risks decompression sickness. Nobody enters until a lock procedure with oxygen prebreathe is set with a specialist physician.", "G198, G205"),
  ("work", "Chamber and building details", "Drawn: a <s>13.6 m</s> 13.7 m steel chamber <s>that now holds a whole growth room</s> <s>that must grow slightly to hold the growth room, now 0.13 m longer (DR-88, HOLD 160)</s> that holds the longer growth room (DR-88; HOLD 160 resolved, E-331), on two saddles (D-407); the crew lock with oxygen masks that exhale overboard so the lock never turns oxygen-rich (D-408); chillers and dry coolers (D-409). Code design and stamping are still for licensed engineers.", "E-138, HOLD 115 to 120"),
  ("work", "Solar size and grid connection", "How much of the twin's energy comes from its own solar field.", "HOLD 83, HOLD 84"),
  ("work", "The community version", "A smaller fresh-produce version for remote northern towns, based on the twin.", "E-096"),
 ]}

def open_list(keys):
    rows = []
    for k in keys:
        for st, t, d, ref in OPEN[k]:
            lab, cls = STATUS[st]
            rows.append(f'<li class="op"><span class="chip {cls}">{lab}</span><h4>{E(t)}</h4><p>{E(d)}</p>{chips(ref) if ref else ""}</li>')
    return f'<ul class="oplist">{"".join(rows)}</ul>'

WT3D = {   # 2026-12-08 (Christopher): make the walkthroughs easy to find from the drawings
    "D-300": ("walkthrough/?m=1", "Explore this sheet's water loops in 3D"), "D-310": ("walkthrough/?m=2", "Explore this sheet's air loop in 3D"),
    "D-320": ("walkthrough/?m=2", "Explore this sheet's coolant loop in 3D"), "D-400": ("walkthrough/base.html", "Walk round the Mars base in 3D"),
    "D-403": ("walkthrough/base.html", "Walk round the Mars site in 3D"), "D-402": ("walkthrough/structures.html?site=earth", "Walk round the Earth twin in 3D"),
    "D-407": ("walkthrough/structures.html?site=earth", "See the vacuum chamber in 3D"), "D-408": ("walkthrough/structures.html?site=earth", "See the crew lock in 3D"),
    "D-409": ("walkthrough/structures.html?site=earth", "See the Earth twin's cooling plant in 3D"),
    "D-401": ("walkthrough/base.html?site=moon", "Walk round the Moon base in 3D"), "D-406": ("walkthrough/base.html?site=moon", "See the Moon dust lock in 3D")}
DQ_BLOCK = """<div class="facet" id="drawing-questions"><span class="kicker">DR-103</span><h2 style="margin-top:4px">Questions every drawing must answer</h2>
<p class="alu">93 questions asked before, while and after drawing anything here: sheets, P&amp;ID sheets, site plans, 3D walkthroughs and concept images (DR-103). Any value not yet known must be a placeholder that says what is needed, why, its likely range, who decides it and which open item settles it. Tested on paper against defects found by earlier outside reviews (E-330): it would have caught 18 of 20; a generic checklist caught 1. Then used on D-400, the Mars walkthrough and one concept image (E-332): five real problems no record held, including a cost table still on the old room volume.</p>
<p><a class="btn ghost" href="reports/DQ.html">Read the questions</a> <a class="btn ghost" href="reports/E-330.html">How they were tested</a> <a class="btn ghost" href="reports/E-332.html">Used on real sheets</a></p></div>"""
WT_BLOCK = """<div class="facet" id="walkthroughs"><span class="kicker">EXPLORE IN 3D</span><h2 style="margin-top:4px">Walk through the drawings</h2>
<p class="alu">Every object in these 3D views comes from a reviewed record of the sheets below, and says how sure it is: printed on the drawing, only drawn, an illustrative position, or not yet decided. Parts of a habitat that someone else designs are empty labelled boxes.</p>
<p class="alu"><b>New: walk through the Mars and Moon base in detail (E-478).</b> Take the tour, walk the aisles, or tap any part to see its size and where that size comes from. Places that no sheet fixes are marked as Claude's choice. It shows the drawings, not proof that the design works.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px;margin:0 0 26px"><a href="walkthrough/base.html?place=outside" style="color:inherit;text-decoration:none"><img src="walkthrough/views/outside_mars.webp" alt="Outside on Mars, with the soil cover cut away. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">Outside on Mars, with the soil cover cut away</span></a><a href="walkthrough/base.html?place=growth&amp;room=G3" style="color:inherit;text-decoration:none"><img src="walkthrough/views/growth_g3.webp" alt="A wheat room, 256 trays. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">A wheat room, 256 trays</span></a><a href="walkthrough/base.html?place=cell" style="color:inherit;text-decoration:none"><img src="walkthrough/views/robot_g1.webp" alt="The harvest robot in G1. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">The harvest robot in G1</span></a><a href="walkthrough/base.html?place=commons" style="color:inherit;text-decoration:none"><img src="walkthrough/views/commons.webp" alt="The commons: cook, eat, store. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">The commons: cook, eat, store</span></a><a href="walkthrough/base.html?place=under" style="color:inherit;text-decoration:none"><img src="walkthrough/views/under_floor.webp" alt="Water and plant food under the floor. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">Water and plant food under the floor</span></a><a href="walkthrough/base.html?place=lookout&amp;site=moon" style="color:inherit;text-decoration:none"><img src="walkthrough/views/lookout_moon.webp" alt="Earth from the Lookout on the Moon. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">Earth from the Lookout on the Moon</span></a></div>
<div class="grid g2">
<a class="facet plan" href="walkthrough/base.html"><h3>The Mars base</h3><p class="alu">Growth rooms, commons, spine, Lookout, and the reactors, pad and radiators outside (D-400, D-403).</p></a>
<a class="facet plan" href="walkthrough/structures.html?site=earth"><h3>The Earth twin</h3><p class="alu">The normal-air rooms in their building and the true-pressure room in its steel vacuum chamber (D-402, D-407 to D-409).</p></a>
<a class="facet plan" href="walkthrough/base.html?site=moon"><h3>The Moon base</h3><p class="alu">The same vessels under regolith, the Lookout toward Earth, the dust lock, and the reactors and pad outside (D-401, D-406).</p></a>
<a class="facet plan" href="walkthrough/?m=1"><h3>Inside a growth room: water</h3><p class="alu">Water, nutrient and condensate loops, part by part and pipe by pipe (D-300).</p></a>
<a class="facet plan" href="walkthrough/?m=2"><h3>Inside a growth room: air and heat</h3><p class="alu">Air loop, coil coolant and CO2 supply (D-310, D-320).</p></a>
</div><p class="alu" style="font-size:13px">Design only, reviewed by AI, not by a human; nothing is built or measured (DR-25).</p></div>"""

def sheet_card(sid, full=True):
    d = SHEETS[sid]
    f = glob.glob(os.path.join(S, "drawings", f"{sid}_*_full.webp"))[0]; b = os.path.basename(f); stem = b[:-len("_full.webp")]
    where = " ".join(f'<span class="chip loc-{w}">{ {"moon": "Moon", "mars": "Mars", "earth": "Earth"}[w] }</span>' for w in d["where"])
    head = (f'<a class="sheet" href="drawings/{stem}.pdf" data-full="drawings/{b}" data-pdf="drawings/{stem}.pdf" data-title="{sid} {E(B.SHEET_NOTE.get(sid, ""))}">'
            f'<img loading="lazy" src="drawings/{stem}_thumb.webp" alt="Sheet {sid}: {E(B.SHEET_NOTE.get(sid, ""))}" width="900" height="582"><div class="cap"><b>{sid} · Rev {B.BASE["revision"]}</b>{E(B.SHEET_NOTE.get(sid, ""))}</div></a>')
    if not full:
        return f'<div class="dx small" id="{sid}">{head}<p class="alu">{E(d["what"])}</p></div>'
    shows = "".join(f"<li>{E(x)}</li>" for x in d["shows"])
    return (f'<article class="dx" id="{sid}">{head}<div class="dxt"><div>{where}</div><h3>{sid}: {E(B.SHEET_NOTE.get(sid, ""))}</h3>'
            f'<p><b>What it is.</b> {E(d["what"])}</p><p><b>How to read it.</b> {E(d["read"])}</p>'
            f'<p><b>What it shows.</b></p><ul>{shows}</ul><p class="still"><b>Still open.</b> {E(d["open"])}</p>'
            + (f'<p><a class="btn ghost" href="{WT3D[sid][0]}">{WT3D[sid][1]}</a></p>' if sid in WT3D else "") + '</div></article>')

VIEWER = '<dialog class="viewer" aria-label="Drawing viewer"><div class="vbar"><span class="ttl"></span><span><a class="btn ghost dl" href="#" download>PDF</a> <button class="close" type="button">Close</button></span></div><div class="pane"><img alt=""></div></dialog>'

# ---------------------------------------------------------------- home
def page_home():
    body = f'''
<section class="hero"><img class="scene ph" src="{photo_src("MO-02")}" alt="The Lookout window on the Moon with Earth low on the horizon" width="1376" height="768"><span class="tag herotag">CONCEPT ART · not a photograph</span>
<div class="copy"><span class="kicker">FEEDING POTENTIAL FUTURES</span>
<h1>Grow half of what you eat, <em>a world away</em>.</h1>
<p class="lede"><s>A complete, open proposal</s> An integrated preliminary design proposal for the food system of a crewed base: fifteen people, <s>five hundred days</s> <s>500 days on the Moon or 500 sols (513.75 days) on Mars,</s> 500 sols on Mars (513.75 days, the NASA challenge length) or the same 513.75 days on the Moon, run as three crew shifts (DR-28, DR-90), half their food grown where they live. Designed for the lunar south pole and for Mars, and <s>proven first in a twin on Earth</s> designed to be tested first in a twin on Earth; nothing has been tested yet. Offered to any space agency, organization or company that wants to use it.</p>
<div class="actions"><a class="btn" href="moon.html">The Moon</a><a class="btn" href="mars.html">Mars</a><a class="btn" href="earth.html">Earth</a><a class="btn ghost" href="why.html">Why grow food</a><a class="btn ghost" href="adopt.html">Adopt it for your mission</a><a class="btn ghost" href="harvest.html">Robot harvest</a></div></div></section>

<section class="band"><div class="wrap narrow story">
<span class="kicker">A MEAL, SOMEWHERE NOT EARTH</span>
<p class="drop">You have been away for four months. Your food came in foil pouches, the same two hundred of them, and somewhere around week ten they stopped tasting like anything. Then one morning the hatch to the growth room swings open and the air changes. It is warm and wet and green. It smells of wet soil and tomato leaves, though there is no soil here and no tomatoes either; it is wheat, and potato vines, and a row of peppers going red.</p>
<p>Today you pull the potatoes. Your hands are in the roots for twenty minutes. At the end of the shift there is shepherd's pie at the one table where all fifteen of you eat, and the potatoes on top are the ones you lifted this morning. Nobody says much for the first few bites.</p>
<p>That is what this project designs: not a greenhouse bolted to a base, but the whole loop from seed to plate to compost and back, sized, drawn and checked for the Moon, for Mars and for a test base on Earth.</p>
</div></section>

<section class="band"><div class="wrap">
<span class="kicker">WHAT IS ON OFFER</span><h2>A food system you can <em>pick up</em> and build on</h2>
<div class="grid g4">
<div class="facet"><div class="stat">{B.BASE["sheets"]}<small>engineering drawing sheets (Rev {B.BASE["revision"]}), each explained in plain language</small></div></div>
<div class="facet"><div class="stat">14<small>sols of menu, nutrition-checked dish by dish, served three ways</small></div></div>
<div class="facet"><div class="stat"><s>340</s> 355 m&sup2;<small>of growing area in four rooms, about half the crew's calories</small></div></div>
<div class="facet"><div class="stat">{B.BASE["experiments"]}<small>numbered experiments behind the numbers, each reported pass or fail. Counting: one per catalog row, {B.CAT["Experiments"]["rows"][0][0]} to {B.CAT["Experiments"]["rows"][-1][0]}, no number skipped or reused; corrected and withdrawn results stay in the count</small></div></div>
</div>
<p class="alu" style="margin-top:20px">Everything is open and free to use with credit: no patents (DR-08, DR-13). Drawings, data and full history are also in the <a href="https://github.com/NavigatorsLog/FeedingPotentialFutures">public repository</a>. Licence: documents and drawings under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, code under <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache-2.0</a> (DR-97). The whole record is archived on Zenodo: <a href="https://doi.org/10.5281/zenodo.24902672">doi.org/10.5281/zenodo.24902672</a> (all versions; first archived release 2026-12-06-RevEG-E-312). The design is a concept, not for construction, and every review so far was done by AI; people must review it before any use (<a href="safety.html">safety and status</a>).</p></div></section>

<section id="start" class="band"><div class="wrap">
<span class="kicker">WHERE TO START · BY WHO YOU ARE</span><h2>Help <em>prove</em> it</h2>
<p class="lede">The design is on paper. What it needs next is people to check it and tests to measure it (R-08, E-307). Pick the door that fits you.</p>
<div class="grid">
<div class="facet"><b>If you are a reviewer</b> (engineering, fire, life support, food safety): start with <a href="safety.html">Safety and status</a>, the <a href="claims.html">claims and evidence</a> and the <a href="ledger.html">question ledger</a>. Every finding you send is logged, answered and kept, including the ones that prove us wrong.</div>
<div class="facet"><b>If you are a researcher</b> with a lab: the <a href="reports/E-307.html">staged test plan</a> names six tests that need no Earth twin, and the <a href="reports/TP-V7.html">written test procedures</a> give each one's method and pass rule.</div>
<div class="facet"><b>If you are a sponsor</b>: stage 1 of the <a href="reports/E-307.html">staged test plan</a> is outside-lab work; <a href="readiness.html">readiness</a> shows what is measured and what is not.</div>
<div class="facet"><b>If you want to adopt it</b>: <a href="adopt.html">Adopt it</a> shows how it fits other landers and habitats; the <a href="drawings.html">drawings</a> and the full package are free to use with credit (DR-97).</div>
</div>
<p style="margin-top:14px">Get in touch (DR-98): open an issue on the <a href="https://github.com/NavigatorsLog/FeedingPotentialFutures/issues">public repository</a>, or see <a href="https://chnavigator.netlify.app/">Christopher's site</a>. <b>AI safety gate not yet passed; human review required.</b></p>
</div></section>

<section class="band"><div class="wrap">
<span class="kicker">THREE PLACES · ONE FOOD SYSTEM</span><h2>Choose where you <em>wake up</em></h2>
<p class="lede">Inside, the three bases are the same: the same crops, racks, water loop, kitchen, menu and safety logic. Outside, everything differs, and the design changes with it.</p>
<div class="grid g3">
<a class="facet plan loc-moon" href="moon.html">{photo("MO-01", cls="art photo")}<span class="kicker">THE MOON · SOUTH POLE</span><h3>Earthlight</h3><p class="alu">Vacuum, grazing sun, Earth on the horizon. Fission power, crews rotating every 171 days, crop air made by burning crop waste.</p></a>
<a class="facet plan loc-mars" href="mars.html">{photo("LB-06", cls="art photo")}<span class="kicker">MARS</span><h3>Ochre</h3><p class="alu">Thin cold air, dust, a two-year trip home. The fullest drawing set and the longest stay, where a garden is not optional.</p></a>
<a class="facet plan loc-earth" href="earth.html">{photo("EA-01", cls="art photo")}<span class="kicker">EARTH · FRESNO TWIN</span><h3>The Proving Kitchen</h3><p class="alu"><s>Everything tested before it flies</s> Planned: everything tested here before it flies, with three rooms in ordinary air and one at true base pressure in a steel chamber. Not built yet; no test has run.</p></a>
</div></div></section>

<section class="band"><div class="wrap grid g2">
<div><span class="kicker">WHERE HUMAN SPACEFLIGHT STANDS</span><h2>The road to a <em>table</em> off Earth</h2>
<p class="alu">Dates from agencies and companies as of November 2026. They move; the source for each is below. The last two rows are this project's illustration of when a base like this could be needed, not a schedule [CL].</p></div>
<div>{timeline()}</div></div></section>

<section class="band"><div class="wrap narrow">
<span class="kicker">WHY GROW FOOD AT ALL</span><h2>More than a meal</h2>
<p class="alu">Packaged food loses vitamins over the years a Mars trip takes, and crews tire of it until they eat too little. Plants recycle water, make oxygen and use the crew's carbon dioxide. And in NASA's own surveys of astronauts, tending and eating plants was among the most enjoyed parts of life in orbit. <a href="why.html">Read the case</a>.</p>
</div></section>

<section class="band"><div class="wrap narrow">
<span class="kicker">HONEST STATUS</span><h2>Complete enough to judge, open about what is <em>not</em></h2>
<p class="alu">Each place has its own list of open problems. Where a problem has a path, it says so; where no solution has been identified yet, it says that too. The full register of open items is in the <a href="library.html?set=OpenItems">library</a>, and every undecided value on the drawings carries a numbered hold (<a href="drawings.html#D-003">D-003</a>).</p>
<p><a class="btn ghost" href="safety.html">Safety and status</a> <a class="btn ghost" href="https://navigatorslog.netlify.app">Navigator's Log R&amp;D</a></p></div></section>'''
    return shell("index.html", "Feeding Potential Futures", "An open proposal for a crop and food system for crews on the Moon and Mars, designed to be tested first in an Earth twin.", body)

# ---------------------------------------------------------------- why
def page_why():
    srcs = [("NASA HRP: behavioral health benefits of ISS pick-and-eat crops (27 astronauts)", "https://ntrs.nasa.gov/citations/20250000411"),
            ("NASA: Veggie on Ice, plants and behavioral health in Antarctica", "https://ntrs.nasa.gov/citations/20205008582"),
            ("DLR: lessons from EDEN ISS in Antarctica", "https://elib.dlr.de/206273/1/Abstract.pdf"),
            ("ScienceDaily: Odeh and Guy, plants and astronaut well-being (2017)", "https://www.sciencedaily.com/releases/2017/10/171018091116.htm"),
            ("Lunar Palace 1: strawberry plants and mood", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6964991"),
            ("Douglas et al. 2025: food acceptability and menu fatigue on the ISS", "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1562044/full"),
            ("Cooper et al. 2017: nutrient stability of space food", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5466603")]
    body = f'''<section class="band"><div class="wrap narrow story">
<span class="kicker">WHY GROW FOOD</span><h1 style="font-size:clamp(42px,6vw,76px)">Why it is <em>more than a meal</em>.</h1>
<p class="lede">A crew could live on packages. For a weekend trip they do. This page is about why a crew <s>five hundred days</s> five hundred sols (513.75 days) from a grocery store should not, and what tending food on a new world gives a person besides calories.</p></div></section>

<section class="band" style="padding-top:0"><div class="wrap grid g2">
<div><span class="kicker">1 · THE PACKAGES RUN DOWN</span><h2>Food wears out, and so does appetite</h2>
<p class="alu">Packaged space food loses some vitamins in storage: in NASA's tests vitamin C and thiamin could fall to inadequate levels within three years at room temperature, and NASA wants a five-year shelf life for Mars. Appetite wears out too. NASA calls it menu fatigue: crews tire of the same foods, eat less and lose body mass, and the military limits soldiers to 21 days on ration packs alone for the same reason.</p></div>
<div><span class="kicker">2 · PLANTS DO WORK</span><h2>A living part of life support</h2>
<p class="alu">The four growth rooms are machines as much as gardens. Their crops breathe out about 2,300 kg of water a day that the base <s>recovers as clean condensate</s> is designed to recover as clean condensate (98% is a planning value until TP-16 runs, HOLD 36), make about 15 kg of oxygen, and use the carbon dioxide the crew exhales. Crop waste feeds a bioreactor and a mushroom room, and its nutrients return to the racks.</p></div>
</div></section>

<section class="band"><div class="wrap grid g2">
<div>{photo("LB-08")}{photo_note("LB-08")}</div>
<div><span class="kicker">3 · HANDS IN THE ROOTS</span><h2>What tending gives a person</h2>
<p class="alu">NASA surveyed 27 astronauts who grew salad crops on the space station. They rated the plant tasks as enjoyable; eating the harvest and simply looking at the plants were the favorites, and tending them was enjoyable too. NASA's conclusion: working with plants and eating them can be a countermeasure for the behavioral strain of long missions.</p>
<p class="alu">On Earth's harshest outposts the same thing shows up. Germany's EDEN ISS greenhouse beside Neumayer Station in Antarctica grew over a tonne of fresh food in five winters and was the station's only fresh produce; it fed the crew's diet and their spirits. Astronaut Peggy Whitson put it simply: "It was surprising to me how great 6 soybean plants looked."</p></div>
</div></section>

<section class="band"><div class="wrap">
<span class="kicker">4 · WHAT ELSE IT GIVES</span><h2>The quiet benefits</h2>
<div class="grid g3">
<div class="facet"><h3>A link to Earth</h3><p class="alu">Green leaves, wet roots and the smell of bread are the most Earth-like things a crew can have. Researchers list sight, touch and smell of plants, and a psychological link to home, among the expected benefits.</p></div>
<div class="facet"><h3>Meaningful work</h3><p class="alu">Weeks of maintenance and waiting can wear people down. A crop that needs you every day, and feeds your crewmates, is work with a visible result.</p></div>
<div class="facet"><h3>A rhythm to the days</h3><p class="alu">Weekly sowing, weekly harvest, bread day once a week. On the Moon, with no day and night of its own, the crops' light schedule helps keep a human one.</p></div>
<div class="facet"><h3>One table</h3><p class="alu">All fifteen eat together in the commons. Shared meals are the crew's daily point of contact, and the food on the table is something they made together.</p></div>
<div class="facet"><h3>Skills that save missions</h3><p class="alu">Running the racks means daily practice with pumps, sensors, water chemistry and repair: the same skills that keep life support alive.</p></div>
<div class="facet"><h3>Choice</h3><p class="alu">A 14-sol rotation of 36 dishes, cooked fresh, with herbs by the galley window. Variety is NASA's main finding on menu fatigue.</p></div>
</div></div></section>

<section class="band"><div class="wrap narrow">
<div class="facet"><span class="kicker">THE HONEST LIMIT</span><p class="alu">The evidence for psychological benefit so far comes from surveys, small crews and analog stations, not controlled long-duration trials. In China's sealed Lunar Palace 1, crew mood trended better around plants but the change was not statistically significant. So this site says the evidence suggests, not proves. The Earth twin is the place to test it properly.</p></div>
{src(*srcs)}</div></section>'''
    return shell("why.html", "Why grow food", "Why a crew far from Earth should grow food: nutrition, life support, and what tending plants gives a person.", body)

# ---------------------------------------------------------------- locations
class Raw(str): pass  # E-212: a design fact whose HTML (strike-through of a corrected claim) is written on purpose

LOC = {
 "moon": dict(slug="moon.html", name="The Moon", kicker="THE MOON · LUNAR SOUTH POLE", h1="Dinner with <em>Earth</em> on the horizon.", hero="MO-01",
   lede="A buried base on a sunlit ridge near the lunar south pole, where the Sun circles the horizon and Earth hangs low and never sets.",
   year="Imagine it is the mid 2030s [CL]. NASA aims to land crews near the south pole from 2028 and fly about once a year after; China aims to land by 2030 and build a research station by 2035. Crews that stay for months need food grown on site, and that is where this base comes in.",
   story=["You are on day 90 of a 171-day shift. Your crew of fifteen took over from the last one in a two-day handover; the Moon base changes crews three times in <s>500 days</s> its 513.75 days (the length of the Mars stay, DR-90) so nobody passes their radiation limit.",
          "There is no day here. The Sun skims the horizon all year and the base keeps an Earth clock, so the crop lights do the work of a morning: warm, then bright, then low and amber after dinner.",
          "Your job today is the CO2. The Moon has no air for the crops to breathe, so every afternoon the residue loop burns most of yesterday's crop waste and feeds the carbon dioxide back to the wheat. Nothing goes to waste because nothing can.",
          "After supper you take your tea to the Lookout. The window looks level, not up, because at the pole Earth never climbs more than a few degrees. It sits on the horizon, blue and white, about the size of your thumbnail. You watch it for a long time."],
   photos=["MO-07", "MO-06"],  # 2026-11-26: MO-03 removed (bare hands, no suit packs; found by Christopher), OI-236
   design=[("Air for the crops", "No atmosphere, so about 89% of each day's crop waste is <s>oxidized</s> modeled to be oxidized (an earlier model value, E-088, not measured or rerun; OI-261) to supply the 9 kg of CO2 the crops need beyond what the crew breathes out (E-088)."),
           ("Power", Raw("Four 100 kW fission units 3.06 km away. <s>Any one can fail with no change; with two down the lights dim to about 61%</s> <s>With one down the crop lights dim to about 91% 90% (86.5 to 88.8% with the harvest robots kept on); with two down to about 54% 53% (E-177, E-200, load-shed plan v8).</s> With the bigger crop plan (DR-87), one down dims the crop lights to about 84% (81 to 83% with the harvest robots kept on) and two down to about 49% (E-216, D-201). Life support is never cut (DR-31, E-091). Corrected by E-212 and E-216: E-212's 91% and 54% came from a superseded table; 90% and 53% were right for the earlier crop plan.")),
           ("Crew", Raw("Three shifts of about 171 days, 45 people over <s>500 days</s> the 513.75 days (the length of the Mars stay, DR-28, DR-90), each at about 35% of NASA's career radiation limit (DR-29).")),
           ("Cover", Raw("Half a metre of regolith over every room, <s>against micrometeoroids, radiation and temperature swings (E-088)</s> against micrometeoroids, solar storms and temperature swings; it cuts cosmic-ray dose only a little (E-088, DV-126). Corrected by E-212.")),
           ("Dust", "Lunar dust is sharp and clings; crew brush down in a dust lock before the inner hatch (ConOps M1.7).")],
   sheets=["D-201", "D-204", "D-401", "D-405", "D-406"], open="moon", menu="menu-moon.html", venue="Earthlight"),
 "mars": dict(slug="mars.html", name="Mars", kicker="MARS", h1="A garden you <em>cannot</em> do without.", hero="LB-06",
   lede="Four buried growth rooms, a commons with one table, and a spine corridor lit like a sunrise, for fifteen people and five hundred sols on Mars.",
   year="Imagine it is the 2040s [CL]. As of late 2026 no country funds a crewed Mars mission and the next launch windows open in 2028 and 2029. When crews do go, the trip home is two years round, resupply is impossible on short notice, and the garden is not a luxury.",
   story=["The commons smells of bread. It is bread day, once a week: wheat from Room 3, milled behind glass at the end of the commons and baked hotter than on Earth because the cabin air is thin. Water boils here at 84 degrees, so the beans went in the pressure cooker.",
          "You walk the spine to Room 2. A green strip on the floor marks the way back to the habitat, in case the lights fail. Through the hatch window the crop light is violet; when you open the hatch it warms to white so the peppers look red.",
          "Outside, a dust storm has been building for a week. It does not matter to the crops: they live under half a metre of regolith on their own lights, and if the power ever failed completely a burner outside each room, running on stored methane and oxygen, would keep them above freezing for a hundred hours.",
          "At 18:30 all fifteen of you sit down to shepherd's pie. Earth is the evening star, low in the west. Somebody asks what is for breakfast. Sweet potato porridge. Somebody groans. Somebody else says they grew the sweet potatoes, so be nice."],
   photos=["LB-02", "LB-03", "LB-09", "LB-04"],
   design=[("Atmosphere", "56.5 kPa at 34% oxygen: <s>the same oxygen pressure a person breathes at sea level</s> NASA's proposed exploration atmosphere (8.2 psia, 34%), at a lower total pressure that eases suits and structure (DR-20). Each breath carries about 128 mmHg of oxygen against about 149 at sea level, a mild hypoxia the crew adapts to; corrected after outside review R-09."),
           ("The rooms", "Four 7.7 m pressure vessels, <s>13.5 m</s> 13.7 m long (DR-88), with six rack rows and an upper tier in the crown (DR-46); <s>340 m2</s> 355 m2 of growing area (P10, DR-87)."),
           ("Water", Raw("The crops transpire about 2,340 kg of water a day; <s>each room recovers 98% as condensate</s> each room is planned to recover 98% as condensate (a planning value until test TP-16) and reuses it in its own nutrient tank (D-300, D-301, DR-71). Corrected by E-212.")),
           ("Heat with no power", "Methane and oxygen burners outside each room hold the crops above 10 degC for 100 hours of repair time, by design calculation, not yet tested (DR-18, DR-19)."),
           ("Getting out", Raw("<s>Every room has two ways back to the habitat;</s> Every room has two ways back once the habitat builds its second connector (IR-02); until then a fire in the first spine segment leaves C1, G1 and G3 one route. The longest walk is about 10 minutes, 20 conservative (D-700). Corrected by E-212."))],
   sheets=["D-203", "D-204", "D-403", "D-415", "D-400", "D-100", "D-300", "D-310"], open="mars", menu="menu-mars.html", venue="Ochre"),
 "earth": dict(slug="earth.html", name="Earth", kicker="EARTH · THE FRESNO TWIN", h1="Prove it <em>here</em> first.", hero="EA-01",
   lede="A full-scale ground twin in California's Central Valley: the same crops, racks, loops, kitchen and menu, with one room held at true base pressure inside a steel vacuum chamber.",
   year="This is the part that could start now. Before anything flies, every rack, pump, recipe and procedure <s>gets proven</s> is to be tested on the ground, by crews who can step outside if something goes wrong.",
   story=["(An imagined day once the twin is built; it is not built yet, and none of these tests has run.) It is 40 degrees outside in August and the chillers are running hard. Inside, the commons smells exactly the way the Mars commons will: bread, mushrooms, wet leaves.",
          "Three growth rooms run in ordinary air. The fourth sits inside a steel chamber 7.64 metres across, pumped down to 56.5 kPa, the real base pressure. Through its small window you can see wheat that has never felt sea-level air.",
          "Today's work is a tasting panel. Ten people eat sol 6 of the menu and score it, because a dish that is not eaten feeds nobody. Next week the same panel tests the potatoes for natural toxins, because the menu leans hard on potatoes and every harvest must be checked.",
          "Down the road, a smaller version is being planned for towns in the far north, where fresh greens are scarce and costly to fly in. The same racks that prove a Mars base could feed a village."],
   photos=["EA-02", "EA-03", "EA-05", "EA-04"],
   design=[("One true room", "On Earth the outside air pushes in, so the room at 56.5 kPa is a ring-stiffened steel chamber, 10.3 mm thick, matched to a flight room inside (D-402, E-118)."),
           ("Cooling", "Air-cooled chillers, with dry coolers alone in cold weather, instead of a cooling tower, saving about 9.5 tonnes of water a day in a dry valley (DR-34, E-138)."),
           ("Power", "Utility power, an optional solar field and a standby generator for survival loads (D-202)."),
           ("Tests", "Menu tasting, potato toxin testing, crop survival at low light for the Moon, and the human-factors trial nobody has run yet."),
           ("Community version", "One room of fresh produce gives about 131 people a portion a day for remote northern towns (E-096, worked on the earlier room geometry; rerun open, OI-261).")],
   sheets=["D-202", "D-402", "D-407", "D-408", "D-409", "D-405"], open="earth", menu="menu-earth.html", venue="The Proving Kitchen"),
}
SHARED = ["D-001", "D-002", "D-003", "D-004", "D-005", "D-006", "D-100", "D-200", "D-205", "D-206", "D-207", "D-210", "D-300", "D-301", "D-302", "D-310", "D-311", "D-320", "D-321", "D-330", "D-331", "D-340", "D-400", "D-500", "D-501", "D-510", "D-511", "D-512", "D-600", "D-610", "D-611", "D-612", "D-620", "D-700", "D-410", "D-411", "D-412", "D-413", "D-414", "D-800"]

def page_loc(key):
    L = LOC[key]
    story = "".join(f'<p{" class=drop" if i == 0 else ""}>{E(p)}</p>' for i, p in enumerate(L["story"]))
    pics = "".join(f'<div class="shot">{photo(r, cls="art photo wide")}{photo_note(r)}</div>' for r in L["photos"])
    design = "".join(f'<div class="facet"><h3>{E(t)}</h3><p class="alu">{d if isinstance(d, Raw) else E(d)}</p></div>' for t, d in L["design"])
    own = "".join(sheet_card(s) for s in L["sheets"])
    shared = "".join(sheet_card(s, full=False) for s in SHARED if s not in L["sheets"])
    others = [k for k in LOC if k != key]
    body = f'''<div class="loc loc-{key}">
<section class="hero"><img class="scene ph" src="{photo_src(L["hero"])}" alt="{E(B._CI[L["hero"]]["caption"])}" width="1376" height="768"><span class="tag herotag">CONCEPT ART · {L["hero"]} · not a photograph</span>
<div class="copy"><span class="kicker">{L["kicker"]}</span><h1>{L["h1"]}</h1><p class="lede">{E(L["lede"])}</p>
<div class="actions"><a class="btn" href="#story">The story</a><a class="btn ghost" href="#drawings">Drawings</a><a class="btn ghost" href="{L["menu"]}">The menu: {E(L["venue"])}</a><a class="btn ghost" href="#open">Open problems</a></div></div></section>
<nav class="chapters" aria-label="On this page"><a href="#story">Story</a><a href="#design">How it works here</a><a href="#drawings">Drawings</a><a href="{L["menu"]}">Menu</a><a href="#open">Open problems</a></nav>
<section class="band" id="story"><div class="wrap narrow story"><span class="kicker">THE STORY</span><p class="when">{E(L["year"])}</p>{story}</div></section>
<section class="band" style="padding-top:0"><div class="wrap shots">{pics}</div></section>
<section class="band" id="design"><div class="wrap"><span class="kicker">HOW IT WORKS HERE</span><h2>Built for {E(L["name"])}</h2><div class="grid g3">{design}</div></div></section>
<section class="band" id="drawings"><div class="wrap"><span class="kicker">DRAWINGS</span><h2>The sheets, <em>explained</em></h2>
<p class="alu">These are the sheets that matter most for {E(L["name"])}. The sheets below them are shared by all three bases, because inside, the bases are the same. Click any sheet to open it full size.</p>
{own}
<h3 style="margin-top:36px">Shared by all three bases</h3><div class="grid g3 dxs">{shared}</div>
<p>{('<a class="btn" href="walkthrough/' + {"earth.html": "structures.html?site=earth", "moon.html": "base.html?site=moon"}.get(L["slug"], "base.html") + '">Walk round this base in 3D</a> ')}<a class="btn ghost" href="drawings.html">Every sheet with its full explanation</a> <a class="btn ghost" href="files/Mars_to_Table_Drawing_Package_Inc2_RevEQ.pdf" download>Download the package (PDF)</a></p></div></section>
<section class="band"><div class="wrap grid g2"><div><span class="kicker">THE MENU</span><h2>{E(L["venue"])}</h2><p class="alu">The same nutrition-checked 14-sol menu as the other two bases, served the way {E(L["name"])} would serve it.</p><p><a class="btn" href="{L["menu"]}">See the menu</a></p></div>
<div><a href="{L["menu"]}">{photo("LB-05", cls="art photo")}</a></div></div></section>
<section class="band" id="open"><div class="wrap"><span class="kicker">OPEN PROBLEMS</span><h2>What is not solved <em>yet</em></h2>
<p class="alu">Problems specific to {E(L["name"])} first, then those shared by all three bases. "No solution identified yet" means exactly that.</p>
{open_list([L["open"]])}<h3 style="margin-top:28px">Shared by all three</h3>{open_list(["shared"])}
<p class="src">Full register: <a href="library.html?set=OpenItems">open items in the library</a> and the hold register on <a href="drawings.html#D-003">D-003</a>.</p></div></section>
<section class="band"><div class="wrap grid g2">{"".join(f'<a class="facet plan loc-{k}" href="{LOC[k]["slug"]}"><span class="kicker">{LOC[k]["kicker"]}</span><h3>{E(LOC[k]["name"])}</h3><p class="alu">{E(LOC[k]["lede"])}</p></a>' for k in others)}</div></section>
</div>{VIEWER}'''
    return shell(L["slug"], L["name"], L["lede"], body)

def photo_src(rid):
    return f'concept/{rid}_{B._CI[rid]["slug"]}.webp'

# ---------------------------------------------------------------- drawings
def page_drawings():
    groups = []
    for g in dict.fromkeys(d["group"] for d in DX):
        cards = "".join(sheet_card(d["id"]) for d in DX if d["group"] == g)
        groups.append(f'<h2 class="dxg">{E(g)}</h2>{cards}')
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">DRAWINGS · REV {B.BASE["revision"]}</span><h1 style="font-size:clamp(42px,6vw,76px)">Every sheet, <em>explained</em>.</h1>
<p class="lede">{B.BASE["sheets"]} engineering sheets: what each one is, how to read it, what it shows and what is still open on it. Sheets tagged Moon, Mars or Earth apply there; most apply to all three, because inside, the bases are the same.</p>
<div class="facet"><p class="alu"><b>New to engineering drawings?</b> Start with D-100 (the whole system on one page), then D-400 (the building), then the sheet for your base: D-401 Moon, D-402 Earth. P&amp;ID means piping and instrument diagram: a map of pipes, pumps, valves and sensors, not a floor plan. A red HOLD means a value not yet decided; D-003 lists them all.</p></div>
<p><a class="btn" href="files/Mars_to_Table_Drawing_Package_Inc2_RevEQ.pdf" download>Download the full package (PDF)</a> <a class="btn ghost" href="#walkthroughs">Explore in 3D</a> <a class="btn ghost" href="reports/DQ.html">Questions every drawing must answer</a></p>{WT_BLOCK}{DQ_BLOCK}</div></section>
<section class="band" style="padding-top:0"><div class="wrap">{"".join(groups)}</div></section>{VIEWER}'''
    return shell("drawings.html", "Drawings", "All 29 engineering drawings of the Feeding Potential Futures food system, each explained in plain language.", body)

# ---------------------------------------------------------------- menus
MENUS = {
 "moon": dict(slug="menu-moon.html", venue="Earthlight", place="Lunar south pole · Moon base", tag="Served under an Earth that never sets",
   intro="On the Moon the day never ends and the menu keeps time instead: porridge at the start of the Earth-clock morning, supper as the crop lights turn amber. Every plate meets the same nutrition standard as on Earth.",
   notes={"breakfast": "Served as the crop lights warm.", "lunch": "Eaten at the rack ends on harvest days.", "dinner": "At the one table, facing the Lookout.", "supplemental 1": "From the galley shelf.", "supplemental 2": "From the galley shelf.", "eva": "Packed for work outside in the dark of the craters."},
   bread="Wednesday: the station loaf, milled and baked under a black sky."),
 "mars": dict(slug="menu-mars.html", venue="Ochre", place="Mars base · the commons", tag="Fifteen chairs, one table, a long way from home",
   intro="Thin air changes cooking: water boils near 84 degC, so beans and grains go in the pressure cooker and the bread bakes hotter and proves shorter. What arrives at the table is grown, milled and cooked a few metres away.",
   notes={"breakfast": "Under the morning light of the commons.", "lunch": "Midday, often straight from the harvest cart.", "dinner": "At 18:30, all fifteen together.", "supplemental 1": "Between shifts.", "supplemental 2": "Between shifts.", "eva": "For a four-hour walk in the dust."},
   bread="Bread day: the station loaf, a little darker for the hotter oven."),
 "earth": dict(slug="menu-earth.html", venue="The Proving Kitchen", place="Fresno ground twin · California", tag="Every dish tasted here before it flies",
   intro="The Earth twin <s>cooks</s> is planned to cook the flight menu to the gram, with tasting panels <s>scoring</s> that would score each dish. A dish nobody wants to eat is a dish that fails, however good its nutrition.",
   notes={"breakfast": "Tasting panel, 07:00.", "lunch": "Tasting panel, 12:00.", "dinner": "Supper service and scoring.", "supplemental 1": "Snack trials.", "supplemental 2": "Snack trials.", "eva": "EVA bar trial, the grown ration for suit work."},
   bread="Bread trials in the true-pressure room, to tune the low-pressure loaf."),
}
def page_menu(key):
    M = MENUS[key]
    others = "".join(f'<a class="chip loc-{k}" href="{MENUS[k]["slug"]}">{E(MENUS[k]["venue"])} · {E(LOC[k]["name"])}</a>' for k in MENUS if k != key)
    body = f'''<div class="loc loc-{key}"><section class="band"><div class="wrap">
<div class="rmenu" id="rmenu" data-loc="{key}" data-notes='{E(json.dumps(M["notes"]))}'>
<header class="rhead"><span class="kicker">{E(M["place"])}</span><h1>{E(M["venue"])}</h1><p class="rtag">{E(M["tag"])}</p>
<p class="alu rintro">{E(M["intro"])}</p>
<p class="rmeta">A fourteen-sol menu for one crewmember · about 3,020 kcal a sol · <span class="leafdot"></span> grown at the base · the rest from the Earth pantry</p></header>
<div class="rtoday"><span class="kicker">TODAY ABOARD</span><div class="solpick sols" role="group" aria-label="Choose a sol"></div><div class="rday" aria-live="polite"></div></div>
<p class="rbread">{E(M["bread"])}</p>
<div class="rcarte"></div>
<footer class="rfoot alu">Nutrition standard Jy: NIH reference intakes plus NASA calcium and vitamin C (DR-06). Same menu at all three bases (E-046). Dish pictures are AI concept art checked against each recipe (E-129), not photographs. <a href="menu-data.html">Every number behind the menu</a></footer>
</div>
<p style="margin-top:24px">Also served at: {others}</p></div></section></div>'''
    return shell(M["slug"], f'{M["venue"]} menu', f'The 14-sol menu as served at {LOC[key]["name"]}.', body)

def page_menus_landing():
    cards = "".join(f'''<a class="facet plan loc-{k}" href="{M["slug"]}"><span class="kicker">{E(LOC[k]["name"]).upper()}</span><h3>{E(M["venue"])}</h3><p class="alu">{E(M["tag"])}.</p></a>''' for k, M in MENUS.items())
    body = f'''<section class="band"><div class="wrap narrow"><span class="kicker">MENUS</span><h1 style="font-size:clamp(42px,6vw,76px)">Three dining rooms, <em>one kitchen</em>.</h1>
<p class="lede">Every base serves the same nutrition-checked 14-sol menu of 36 dishes, because it is one food system. Each serves it its own way.</p></div></section>
<section class="band" style="padding-top:0"><div class="wrap grid g3">{cards}</div>
<div class="wrap narrow" style="margin-top:28px"><p class="alu">For the full workings, every dish's grams, nutrition tables and the earlier candidate menu (v1) it replaced, see <a href="menu-data.html">the menu workbook</a>.</p>
<p class="alu"><b>How each dish is made.</b> Every dish is walked from the harvest bin or the Earth package to the plate on named galley machines: scrubbing, cutting, milling, soaking, pressure cooking, roasting, griddling, washing up and waste. Water boils at 84.5 degC at cabin pressure, so beans and stews are pressure-cooked, the dishwasher sanitizes with 74 degC hot water (DR-55), and nothing is fried in open oil. The galley and its oven are drawn on <a href="drawings.html#D-510">D-510</a> to <a href="drawings.html#D-512">D-512</a>. <a href="files/Recipe_process_book_v1_1.html">Recipe process book v1.1</a> · <a href="reports/E-144.html">E-144 report</a>. · <a href="reports/E-145.html">E-145 report</a> · <a href="reports/E-146.html">E-146 galley power</a> · <a href="reports/E-147.html">E-147 dishwasher</a> · <a href="reports/E-148.html">E-148 sourcing</a>.</p></div></section>'''
    return shell("menus.html", "Menus", "The 14-sol menu served three ways: Earthlight on the Moon, Ochre on Mars and the Proving Kitchen on Earth.", body)

REDIRECTS = {"base.html": "mars.html", "food.html": "menus.html", "days.html": "mars.html"}
def redirect(to):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{to}"><title>Moved</title></head><body><p>This page moved to <a href="{to}">{to}</a>.</p></body></html>'

if __name__ == "__main__":
    md = B.page_menus().replace('"menus.html"', '"menu-data.html"')
    pages = {"index.html": page_home(), "why.html": page_why(), "moon.html": page_loc("moon"), "mars.html": page_loc("mars"), "earth.html": page_loc("earth"),
             "menus.html": page_menus_landing(), "menu-moon.html": page_menu("moon"), "menu-mars.html": page_menu("mars"), "menu-earth.html": page_menu("earth"),
             "menu-data.html": md, "drawings.html": page_drawings(), "adopt.html": X.page_adopt(), "harvest.html": X.page_harvest(), "safety.html": B.page_safety(), "answers.html": B.page_answers(), "library.html": B.page_library(), "claims.html": Y.page_claims(), "quality.html": QC.page_quality(), "audit.html": __import__("audit_page").page_audit(), "readiness.html": __import__("readiness_page").page_readiness()}
    for k, v in pages.items():
        open(os.path.join(S, k), "w", encoding="utf-8").write(v)
    for k, v in REDIRECTS.items():
        open(os.path.join(S, k), "w", encoding="utf-8").write(redirect(v))
    n = B.reports()
    import superseded_page as SUP; open(os.path.join(S, "files", "superseded", "index.html"), "w", encoding="utf-8").write(SUP.page_superseded())   # 2026-12-05: E-295
    import glossary_page as GL; open(os.path.join(S, "glossary.html"), "w", encoding="utf-8").write(GL.page_glossary())   # 2026-12-05: OI-332 glossary
    import sitemap_page as SM; open(os.path.join(S, "sitemap.html"), "w", encoding="utf-8").write(SM.page_sitemap())   # 2026-12-03: human site map, built last
    nsm = B.open_to_search(S)  # 2026-12-03: robots.txt, headers and sitemap (whole site indexable)
    print("pages", len(pages), "redirects", len(REDIRECTS), "reports", n, "sitemap", nsm)
    import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
    import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools")); import gate_wording; print("gate wording", gate_wording.run(S))   # 2026-12-05: "not yet passed" (Christopher)
    import release_gate  # R-04: refuse to finish if pages, package and manifest disagree
    _fails = release_gate.build_and_check(S)
    if _fails:
        print("RELEASE GATE FAILED:"); [print(" -", f) for f in _fails]; raise SystemExit(1)
    print("release gate passed:", json.load(open(os.path.join(S, "release.json")))["release"])
