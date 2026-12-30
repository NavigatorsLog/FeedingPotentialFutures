"""E-523 on the site: the harvest page, drawings page and corrected wording. Run from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, html, re
C = json.load(open("/home/claude/e523w/crop_steps.json"))["crops"]; R = json.load(open("/home/claude/e523w/results_E523.json"))
def ed(p, pairs):
    s = open(p, encoding="utf-8").read()
    for a, b in pairs: assert s.count(a) == 1, (p, s.count(a), a[:90]); s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
sup = lambda a, b: f'<s>{a}</s><span class="sup"> (superseded)</span> {b}'
steps = ["The lift comes level with the top shelf.", "Its hook draws all eight trays forward one place.", "The front tray comes down to waist height.", "The robot takes it by the side, standing in the lane.", "Potatoes tumble out in the drum. The tray is washed and replanted.", "New trays wait on the other lifts until the row is empty."]
figs = "".join(f'<figure style="margin:0"><img src="walkthrough/views/top_shelf_{i}.webp" alt="{html.escape(t)}" loading="lazy" width="1200" height="752" style="width:100%;height:auto"><figcaption class="alu"><b>{i}.</b> {t}</figcaption></figure>' for i, t in enumerate(steps, 1))
mark = {"new": " <b>(settled in E-523)</b>", "written": "", "drawn": ""}
crops = "".join(f'<details class="facet"{" open" if k == 0 else ""}><summary><b>{c["name"]}</b>: {c["where"]}, {c["days"]} days, about {c["trays"]*7:.0f} trays a week</summary><ol class="alu">' + "".join(f'<li><b>{s[0]}.</b> {html.escape(s[1])} <span class="src">{s[3]}</span></li>' for s in c["steps"]) + "</ol></details>" for k, c in enumerate(C))
A = R["A"]; new = f'''<section class="band" id="seed-to-store"><div class="wrap">
<span class="kicker">THE TOP SHELF · E-523 · 2026-12-29</span><h2>Nobody climbs</h2>
<p class="alu">Christopher asked how anyone reaches the plants on the third shelf, level with the air ducts. Nobody does. Until 2026-12-29 no drawing showed how a tray gets from the back of that shelf to its lift. Now the eight trays in a row are hooked together like railway cars. A small drive on the lift draws the row forward one place at a time. The pull is {A["pull_N"]["earth"]} N on Earth, {A["pull_N"]["mars"]} N on Mars and {A["pull_N"]["moon"]} N on the Moon, and the drive gives 1,000 N. It rides on the lift, so it comes down to waist height when it needs mending.</p>
<div class="grid g2">{figs}</div>
<p class="alu"><a class="btn ghost" href="walkthrough/base.html?place=top&amp;room=G1">Watch it in the 3D walkthrough</a> <a class="btn ghost" href="drawings.html#D-414">See the drawing: D-414</a> <a class="btn ghost" href="library.html?q=E-523">Full report (E-523)</a></p></div></section>
<section class="band"><div class="wrap">
<span class="kicker">Eight crops · E-523</span><h2>From seed to store</h2>
<p class="alu">Eight crops, step by step. Walking them through found things no drawing had: a drying cabinet, a thresher and a cool root store, how young plants start, and that a wet potato tray weighs {R["potato_tray"]["wet_kg"][0]:.0f} to {R["potato_tray"]["wet_kg"][1]:.0f} kg against a limit of 20. Codes after each step name the record it comes from.</p>
{crops}
<p class="alu">Still open: where the cabinet, thresher and root store stand and how their dust is kept safe in this air (OI-615), a bench test of the hooked row (OI-616), and healthy seed potatoes year after year (OI-412). The new steps add about {R["hours_week"][0]} to {R["hours_week"][2]} crew hours a week, a guess until somebody times them, to plant care that is already over its budget (OI-539).</p></div></section>

'''
p = "site/harvest.html"; s = open(p, encoding="utf-8").read(); a = '<section class="band"><div class="wrap grid g2">\n<div><span class="kicker">LOW GRAVITY</span>'; assert s.count(a) == 1; s = s.replace(a, new + a)
s = s.replace("an elevator at the row end lowers it;", "a lift at the row end draws it out and lowers it;"); s = s.replace("Grain goes to the commons mill; roots and straw go to the bioreactor and the mushroom room.", "Grain is dried and threshed before the commons mill; roots and straw go to the bioreactor and the mushroom room.")
a = "Still open: real hardware masses and reliability, the upper-shelf planting schedule and the low-gravity drum."; assert a in s; s = s.replace(a, "Still open: real hardware masses and reliability, the hooked upper rows (E-523) and the low-gravity drum.")
T = json.load(open("/home/claude/draw_build/E485/tables/E132.json"))["rooms"]
rows = "".join(f'<tr><td>{g}</td><td>{T[g]["nominal"]["harvests_per_day"]:.2f}</td><td>{100*T[g]["nominal"]["gantry_util"]:.1f}%</td><td>{T[g]["nominal"]["fresh_kg_per_day"]:.1f} kg</td><td>{T[g]["nominal"]["crew_resid_h"]:.2f} h</td></tr>' for g in ("G1", "G2", "G3", "G4"))
m = re.search(r"<tbody><tr><td>G1</td><td>2\.22</td>.*?</tbody>", s, re.S); print("old:", re.sub("<[^>]+>", " ", m.group(0))[:200]); s = s.replace(m.group(0), f"<tbody>{rows}</tbody>"); s = s.replace("<th>Crew time left per day</th></tr></thead>", "<th>Crew time left per day</th></tr></thead>")
open(p, "w", encoding="utf-8").write(s); print("new:", re.sub("<[^>]+>", " ", rows)[:220])
# drawings page: Rev GD bullets, corrected before anything was published
def bul(sheet, *items):
    s = open("site/drawings.html", encoding="utf-8").read(); m = re.search(rf'<article class="dx[^>]*id="{sheet}".*?</article>', s, re.S); a = m.group(0); i = a.rindex('</ul><p class="still">'); open("site/drawings.html", "w", encoding="utf-8").write(s.replace(a, a[:i] + "".join(f"<li>{x}</li>" for x in items) + a[i:]))
ed("site/drawings.html", [("Since Rev GD: every tray can leave its rack. The racks used to have posts at the front that no tray could pass; now they stand on posts at the back, like shop shelves, and the stations and lifts have moved to suit (E-519)", "Since Rev GD: every tray can leave its rack. The racks used to have posts at the front that no tray could pass; now they stand on posts at the back, like shop shelves, so lower trays slide out into a lane (E-519). Upper trays are hooked in rows of eight and drawn out by the lift (E-523)")])
bul("D-410", "Since Rev GD: in room G2 beans and peanuts stand on the top shelf, and sweet potatoes, whose vines are trimmed by hand, stay low (E-523)")
bul("D-413", "Since Rev GD: a table takes all eight crops from seed to store. A drying cabinet, a thresher and a root store are new and still need a place (E-523, HOLD 189)")
bul("D-414", "Since Rev GD: the top row from the side: eight trays hooked together, drawn to the lift one place at a time. Still to be tested on a bench (E-523, HOLD 190)")
bul("D-411", "Since Rev GD: the robot holds a tray by its side wall, with its arm standing in the walking lane beside it (E-523)")
p='site/drawings.html'; s=open(p,encoding='utf-8').read()
a='188 holds are numbered across the set (HOLD 1 to 188), of which 86 are marked resolved and 102 are still open (Rev GC and Rev GD add none;'
b='190 holds are numbered across the set (HOLD 1 to 190), of which 86 are marked resolved and 104 are still open (Rev GD adds two: HOLD 189, where the drying cabinet, thresher and root store stand, and HOLD 190, a bench test of the hooked top rows, E-523; Rev GC adds none;'
print(s.count(a)); i=s.index(a); print(s[i-420:i]); s=s.replace(a,b); open(p,'w',encoding='utf-8').write(s)
p='site/drawings.html'; s=open(p,encoding='utf-8').read(); a='<a href="walkthrough/base.html?place=commons" style='; assert s.count(a)==1
t='<a href="walkthrough/base.html?place=top&amp;room=G1" style="color:inherit;text-decoration:none"><img src="walkthrough/views/top_shelf_3.webp" alt="A tray comes down from the top shelf. A picture from the 3D walkthrough." width="1200" height="752" loading="lazy" style="width:100%;height:auto;border-radius:12px;display:block"><span class="alu" style="display:block;margin-top:7px">A tray comes down from the top shelf</span></a>'
s=s.replace(a,t+a); open(p,'w',encoding='utf-8').write(s)
