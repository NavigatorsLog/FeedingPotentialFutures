"""E-131 and E-132 pages: Adopt it (partner variants) and Robot harvest. [CL] marks Claude choices.
AI safety gate not yet passed; human review required (DR-25)."""
import json, os
from build import shell, E, ROOT
R131 = json.load(open("/home/claude/m2t_research/E131/results_E131.json"))
R132 = json.load(open("/home/claude/m2t_research/E132/results_E132.json"))
A132 = json.load(open("/home/claude/m2t_research/E132/results_E132_A1.json"))
f0 = lambda v: f"{v:,.0f}"; f1 = lambda v: f"{v:,.1f}"; f2 = lambda v: f"{v:,.2f}"

def src(*links):
    return '<p class="src">Sources: ' + " · ".join(f'<a href="{u}">{E(t)}</a>' for t, u in links) + "</p>"

class Raw(str): pass  # R-04: a cell whose HTML (strike-through of a withdrawn claim) is written on purpose
def tbl(head, rows):
    h = "".join(f"<th>{E(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c if isinstance(c, Raw) else E(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tblwrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def sheet_link(sid, label):
    return f'<a class="btn ghost" href="drawings.html#{sid}">{E(label)}</a>'

ADOPT_SRC = [("NASA Moon Base Architecture User's Guide (Apr 2026)", "https://nasa.gov/wp-content/uploads/2026/04/moon-base-architecture-users-guide.pdf"),
             ("SpaceX Starship Users Guide", "https://www.spacex.com/media/starship_users_guide_v1.pdf"),
             ("Blue Origin New Glenn", "https://www.blueorigin.com/new-glenn"),
             ("ESA Argonaut", "https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/Exploration/Argonaut"),
             ("NASA ISPSIS power standard", "https://ntrs.nasa.gov/api/citations/20220009953/downloads/ISPSIS%20RevA%20Clean%2020220727.pdf"),
             ("NASA exploration atmosphere", "https://ntrs.nasa.gov/api/citations/20220011152/downloads/Exploration%20Atmosphers%20OAF%2020220805.pdf"),
             ("NESC reduced-pressure ECLSS report (May 2026)", "https://ntrs.nasa.gov/citations/20260003925"),
             ("LunaNet Interoperability Specification", "https://www.nasa.gov/communicating-with-missions/scan/lcrns/lunanet-interoperability-specification/"),
             ("NASA core Flight System (open source)", "https://github.com/nasa/cFS"),
             ("ESA MELiSSA", "https://www.esa.int/Our_Activities/Space_Engineering_Technology/MELiSSA_life_support_project_an_innovation_network_in_support_to_space_exploration"),
             ("JAXA Lunar Farming Concept Study", "https://jaxa.repo.nii.ac.jp/record/2000110/files/AA2330006000.pdf"),
             ("CSA Deep Space Food Challenge", "https://asc-csa.gc.ca/eng/sciences/food-production/deep-space-food-challenge.asp"),
             ("NASA CHAPEA Mission 2", "https://www.nasa.gov/?p=1061576"),
             ("15 CFR 734.7 (published information)", "https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-734/section-734.7")]

def page_adopt():
    V = {r["vehicle"]: r for r in R131["R2"]}
    def fl(r):
        if r["native_vessels_fly"] and "flights_low" in r: return f"{r['flights_low']} flights" + (" (shells only if heavy)" if r.get("mass_limited") else "")
        return ("slim variant, or " if r.get("usable_D_m") else "") + f"kits: {r['kit_flights_low']} to {r['kit_flights_high']} flights"
    E140 = json.load(open("/home/claude/m2t_research/E140/results_E140.json")); _ls = E140["R6"]["landings_with_tier"]
    def fl2(k):
        if k == "NASA HLS cargo landing": return f"short slim vessels: {_ls} to {E140['R6']['landings_no_tier']} landings; or kits: 2 to 3 flights (E-140)"
        if k.startswith("Blue Moon MK2"): return f"short slim vessels: {_ls} to {E140['R6']['landings_no_tier']} landings; or kits: 1 to 2 flights (E-140)"
        if k.startswith("Starship"): return Raw("<s>" + E(fl(V[k])) + "</s> about 12 vessel flights as bolted halves (E-198, desk analysis)")
        return fl(V[k])
    veh = [(n, ("15 t" if k == "NASA HLS cargo landing" else f"{V[k]['cargo_t']:g} t"), ("as bolted halves (E-198)" if k.startswith("Starship") else "yes") if (V[k]["native_vessels_fly"] and k != "NASA HLS cargo landing") else "no", fl2(k)) for n, k in [
        ("SpaceX Starship (cargo)", "Starship cargo (SpaceX)"), ("NASA lander, cargo version", "NASA HLS cargo landing"),
        ("Blue Moon Mark 2, reusable", "Blue Moon MK2 cargo, reusable"), ("Blue Moon Mark 1", "Blue Moon MK1"), ("ESA Argonaut", "ESA Argonaut"),
        ("CLPS lander, Moon Base phase 1", "CLPS lander, Moon Base Phase 1"), ("CLPS lander, phase 3", "CLPS lander, Phase 3")]]
    air = [(c["case"].replace(" [CL]", "").replace("Native case B", "Our case B").replace("(native case A)", "(our case A)"), f"{c['kPa']:g} kPa, {c['O2'] * 100:g}%", f1(c["PIO2_mmHg"]) + " mmHg", "yes" if c["PIO2_ok"] else "no (needs 26.7%)", f2(c["shell_thickness_ratio"])) for c in R131["R4"]]
    fam = [("NASA Moon Base and Artemis", "South pole; CLPS landers 2 to 8 t; 5 kW in phase 1; docking, power and comms standards", "A 4.3 m2 salad seed version on 2.5 kW for phase 1; fit-out kits on CLPS and on lander cargo flights (NASA cargo space 6.35 m wide, 8.8 m tall, 15 t: our vessels are too long, E-140)"),
           ("SpaceX", "Starship: 100 t, 8 m usable bay", Raw("<s>Native fit: the design as drawn, 6 flights</s> Withdrawn (E-197): the full-length vessel does not fit Starship's standard published bay. Each growth vessel and the commons fly as two bolted halves (DR-39, kept by DR-77), which fit with about 0.15 m to spare in desk analysis (E-198, a post hoc comparison): about 12 vessel flights. To be confirmed against SpaceX's current interface documents and a detailed packaging review.")),
           ("Blue Origin", "New Glenn 7 m fairing; Blue Moon Mark 2 (20 to 30 t) and Mark 1 (3 t)", "Slim variant: seven 5.9 m growth vessels for New Glenn (published envelope 6.23 m, E-139); on a Mark 2 lander they must be cut to 8.4 m long, 22 or more landings, so kits fit better (E-140); kits on Mark 1"),
           ("European Space Agency", "Argonaut 1.5 t landers <s>from 2030</s> (ESA target: from 2030, not flown); MELiSSA closed loop; LunaNet", "Fit-out kits; a residue hand-off to a MELiSSA-type loop (not yet designed)"),
           ("JAXA and Japanese industry", "Lunar plant-factory study; Space Food X; LunaNet", "Shared crop, light and menu data; fit-out kits"),
           ("Canadian Space Agency", "Deep Space Food Challenge; food security in Nunavut", "The Earth twin as a cold-climate northern variant (study needed)"),
           ("Commercial stations", "Sea-level air; standard payload racks at 120 V dc", "A one-rack version: 2.55 m2 of salad crops, 193 kg, 1.5 kW"),
           ("Analog habitats (NASA CHAPEA)", "Mars Dune Alpha, crews of four, crop growth", "An Earth twin room at analog scale (not yet sized)")]
    body = f'''<section class="band"><div class="wrap narrow story">
<span class="kicker">ADOPT IT · E-131 · 2026-11-26</span><h1 style="font-size:clamp(42px,6vw,76px)"><s>Built to plug into <em>your</em> mission.</s> Drawn to plug into <em>your</em> mission, on paper.</h1>
<p class="lede">Every space program flies different rockets, runs different power and breathes different air. So we checked this design against what agencies and companies actually use, and wrote down, openly, which parts fit as drawn, which need a variant, and which have no solution yet. Every fit on this page is desk analysis (E-131, E-139, E-140, E-198): nothing has been built, fitted or flown.</p>
<div class="facet"><p class="alu"><b>How to read this page.</b> "Native" means the drawings work as they are. "Variant" means a stated change makes it fit, with the numbers to back it. "Open" means we have not solved it. This is a planning screen against public information; nothing here is a partner's qualification, and every claim is checked again against a partner's own interface documents before any engagement.</p></div>
<div class="facet" style="margin-top:14px"><p class="alu"><b>What is on offer today, and its status</b> (added 2026-12-03 after an outside review). This is an invitation to work on the next steps together, independent review, testing and development, not an offer of a proven habitat.</p>
<div class="tbl"><table><thead><tr><th>Part of the offer</th><th>Status</th></tr></thead><tbody>
<tr><td>Concept architecture</td><td>Documented</td></tr>
<tr><td>Engineering drawings ({len([f for f in os.listdir(os.path.join(ROOT, "site", "drawings")) if f.endswith(".pdf")])} sheets)</td><td>Documented, preliminary; concept, not for construction</td></tr>
<tr><td>Experiment and calculation record</td><td>Documented; every result is a desk result</td></tr>
<tr><td>Operating and test procedures</td><td>Written; none has been run</td></tr>
<tr><td>Physical prototype</td><td>None built</td></tr>
<tr><td>Earth twin</td><td>Not built</td></tr>
<tr><td>Independent engineering review</td><td>Not done; every review so far is by AI (DR-25)</td></tr>
<tr><td>Safety acceptance, construction or occupancy approval</td><td>None; six occupancy holds stay open</td></tr>
<tr><td>Flight qualification</td><td>None</td></tr>
</tbody></table></div></div>
<p>{sheet_link("D-800", "See the drawing: D-800")} <a class="btn ghost" href="reports/E-131.html">Full report (E-131)</a></p></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
<span class="kicker">BY PARTNER</span><h2>What each program uses, and our version for it</h2>
{tbl(["Partner", "What they fly or use", "Our variant"], fam)}</div></section>

<section class="band"><div class="wrap grid g2">
<div><span class="kicker">DELIVERY</span><h2>Which vehicles carry it</h2>
<p class="alu">Our pressure vessels are 7.7 m across, sized for Starship's 8 m bay. At 17.4 m long a whole vessel does not fit the bay's tapering nose, so each flies as two bolted halves (E-197, E-198). Smaller landers cannot carry them, but they can carry the growing fit-out (racks, lights, pumps) into a pressure vessel someone else lands.</p>
{tbl(["Vehicle", "Cargo landed", "Our vessels fly", "Flights"], veh)}</div>
<div><span class="kicker">AIR</span><h2>Which cabin air works</h2>
<p class="alu">We already run at NASA's exploration atmosphere (56.5 kPa, 34% oxygen). A partner at 10.2 psia needs 26.7% oxygen, not 26.5%, and a 6% thicker shell. A sea-level station needs a 53% thicker shell, so the rack version is the better fit there.</p>
{tbl(["Cabin air", "Pressure, oxygen", "Oxygen to the lungs", "Meets our rule", "Shell vs now"], air)}</div>
</div></section>

<section class="band"><div class="wrap">
<span class="kicker">INTERFACES</span><h2>Power, software, links and racks</h2>
<div class="grid g3">
<div class="facet"><h3>Power: native</h3><p class="alu">Our loads already run at 120 V dc, the voltage NASA's power interoperability standard defines. A partner feeding 120 V dc instead of our 160 V dc main bus raises the feeder current from {f0(R131["R5"]["I_at_160V_A"])} A to {f0(R131["R5"]["I_at_120V_A"])} A; we take it through a converter at the habitat connector.</p></div>
<div class="facet"><h3>Software: open</h3><p class="alu">Our room controllers can run as applications on NASA's open-source core Flight System, which flies on human-rated missions. The safety layer stays hardwired and outside any software, ours or a partner's.</p></div>
<div class="facet"><h3>Communications</h3><p class="alu">Telemetry leaves through the host habitat's LunaNet link, the network standard written jointly by NASA, ESA and JAXA. We add no radios of our own.</p></div>
<div class="facet"><h3>Docking: open</h3><p class="alu">The international docking standard has an 800 mm passage, which NASA's own human-factors work found tight for surface traffic. Our habitat hatch size is not fixed yet; carts, bins and trays must fit whichever is chosen.</p></div>
<div class="facet"><h3>Moon Base phase 1 seed</h3><p class="alu">NASA's Moon Base guide plans no plant growth in its first phase. A {f1(R131["R6"]["area_m2"])} m2 salad unit on 2.5 kW, {f0(R131["R6"]["mass_kg"][0])} to {f0(R131["R6"]["mass_kg"][1])} kg, fits one 2 t lander and would be the first food grown on that timeline.</p></div>
<div class="facet"><h3>Space-station rack</h3><p class="alu">One standard payload rack holds {f2(R131["R7"]["area_m2"])} m2 of salad crops at {f0(R131["R7"]["outfit_kg"][1])} kg, well under the rack's 700 kg. It draws 1.5 kW; the smallest station rack location supplies 3 kW at 114.5 to 126 V dc, so it fits (E-139).</p></div>
</div></div></section>

<section class="band"><div class="wrap narrow">
<div class="facet"><span class="kicker">WHO WE ENGAGE · NOT LEGAL ADVICE</span><p class="alu">The designs are published openly and freely, which places them outside US export-control rules for published information. We offer direct, tailored help to the 76 Artemis Accords signatory agencies and to companies in those countries that are not on a US sanctions list. A lawyer reviews this rule before any direct engagement (open item OI-231).</p></div>
<div class="facet"><span class="kicker">STILL OPEN</span><p class="alu">The slim route's commons and lander mount; which hatch a partner habitat uses (grow trays and crew pass the standard 800 mm hatch, carts are unloaded at it, E-139); a hand-off to a partner's MELiSSA-type loop; and the legal review. Each has a numbered hold on D-800.</p></div>
{src(*ADOPT_SRC)}</div></section>'''
    return shell("adopt.html", "Adopt it", "How the Feeding Potential Futures design fits each space program's vehicles, power, air, racks, software and links, with the variants and the open problems.", body)

HARV_SRC = [("Arad et al. 2020: SWEEPER pepper robot", "https://research.wur.nl/en/publications/development-of-a-sweet-pepper-harvesting-robot/"),
            ("DLR: EVE robot for the EDEN LUNA greenhouse", "https://elib.dlr.de/216829"),
            ("Zeidler et al. 2021: crew time in EDEN ISS", "https://elib.dlr.de/143406"),
            ("NASA Biomass Production Chamber", "https://ntrs.nasa.gov/api/citations/20140017323/downloads/20140017323.pdf"),
            ("MACARONS vertical-farm automation", "https://arxiv.org/pdf/2210.04975")]

def page_harvest():
    RM = R132["rooms"]; G9 = R132["R9"]; VV = json.load(open("/home/claude/m2t_research/E143/variants_E143.json"))  # E-143 catalog masses
    work = [(n, f2(RM[n]["nominal"]["harvests_per_day"]), f1(100 * RM[n]["nominal"]["gantry_util"]) + "%", f1(RM[n]["nominal"]["fresh_kg_per_day"]) + " kg", f2(RM[n]["nominal"]["crew_resid_h"]) + " h") for n in ("G1", "G2", "G3", "G4")]
    grav = [("Fastest the drum can turn and still tumble", f1(G9["earth"]["n_crit_rpm"]) + " rpm", f1(G9["mars"]["n_crit_rpm"]) + " rpm", f1(G9["moon"]["n_crit_rpm"]) + " rpm"),
            ("Time per tray", f0(G9["earth"]["drum_s_nominal"]) + " s", f0(G9["mars"]["drum_s_nominal"]) + " s", f0(G9["moon"]["drum_s_nominal"]) + " s"),
            ("A potato falling 30 cm", f2(G9["earth"]["drop_0p3m_s"]) + " s", f2(G9["mars"]["drop_0p3m_s"]) + " s", f2(G9["moon"]["drop_0p3m_s"]) + " s")]
    var = [("Base: robot shuttles in every corridor", f"{f0(VV['base']['kg'][0])} to {f0(VV['base']['kg'][1])} kg", f2(VV["base"]["crew_h_per_day_4_rooms"]) + " h"),
           ("L: crew carry trays to a shelf (the baseline, DR-49)", f"{f0(VV['L']['kg'][0])} to {f0(VV['L']['kg'][1])} kg", f2(VV["L"]["crew_h_per_day_4_rooms"]) + " h"),
           ("S: one shared cell in the commons", f"{f0(VV['S']['kg'][0])} to {f0(VV['S']['kg'][1])} kg", f2(VV["S"]["crew_h_per_day_4_rooms"]) + " h"),
           ("All by hand", "none", f1(sum(RM[n]["nominal"]["crew_bvad_h"] for n in RM)) + " h")]
    body = f'''<section class="band"><div class="wrap narrow story">
<span class="kicker">ROBOT HARVEST · E-132 · 2026-11-26</span><h1 style="font-size:clamp(42px,6vw,76px)">Bring the plants <em>to the robot</em>.</h1>
<p class="lede">Robots that pick fruit inside crowded rows still miss about four in ten at their best. Farms that move whole trays to a fixed machine do far better, because the machine never has to search. Our rooms are already built from trays in racks, so <s>every growth room gets a small harvest workshop in its middle.</s> on the Moon and in the Earth twin every growth room gets a small harvest workshop in its middle; on Mars, where a robot in every room weighs more than it saves, one shared harvest cell sits in growth room G1's work area and the other rooms' trays are carried to it (DR-53, DR-56; corrected by E-294, R-05 F37).</p>
<p>{sheet_link("D-410", "See the drawing: D-410")} <a class="btn ghost" href="reports/E-132.html">Full report (E-132)</a></p></div></section>

<section class="band" style="padding-top:0"><div class="wrap grid g2">
<div><span class="kicker">HOW A TRAY IS HARVESTED</span><h2>One tray, start to finish</h2>
<ol class="alu">
<li>A tray is ready. If it is on the upper shelf, an elevator at the row end lowers it; a lower tray is carried to a shelf by a crew member, about two minutes. The upper shelf holds only crops that store, planted and harvested eight trays at a time: in a potato room, one block every 16.5 days (E-141).</li>
<li>An overhead gantry robot, running on rails 2.5 m up and clear of everyone's head, lifts the tray to the right station.</li>
<li>Potatoes, sweet potatoes and peanuts go into a slowly turning drum that tumbles them free of roots and growing media. Wheat and beans go to the cutting table. Pepper trays go to a picking stand where a gripper takes ripe fruit.</li>
<li>The empty tray is washed, reseeded and returned. Grain goes to the commons mill; roots and straw go to the bioreactor and the mushroom room.</li>
</ol>
<p class="alu">The three walking lanes stay clear the whole time, and the robot only reaches down where no one is standing. Every station also works by hand at the crew bench, so a robot fault never strands a crop.</p></div>
<div><span class="kicker">THE SURPRISE</span><h2>Harvesting is a small job</h2>
<p class="alu">Each room harvests only two or three trays a day, so the robot is busy one to three percent of the time. Speed is not the problem; weight and reliability are. That changed the design: the lean version, now the baseline (DR-49, approved by Christopher), drops the robot shuttles in the corridors and asks the crew for a few minutes a day instead, saving 1.4 to 2.9 tonnes across four rooms.</p>
{tbl(["Room", "Trays per day", "Robot busy", "Fresh harvest per day", "Crew time left per day"], work)}</div>
</div></section>

<section class="band"><div class="wrap grid g2">
<div><span class="kicker">LOW GRAVITY</span><h2>The Moon slows the drum down</h2>
<p class="alu">A tumbling drum only works below a critical speed, and that speed falls with gravity. In one sixth of Earth's gravity the drum must turn 2.5 times slower, and every tray takes about 12 minutes instead of 5. Falling potatoes take 2.5 times longer to land, so chutes need a gentle push. It is still only a few percent of the day.</p>
<p class="alu">The robots work in 34% oxygen at low pressure, where many ordinary materials burn readily. So every motor is brushless and sealed in metal, the drives sit in closed aluminium boxes, relays are hermetically sealed, and nylon chains, belts and ordinary grease are not allowed. Exposed materials must pass NASA's flame test at 37% oxygen, and on the Moon one more check, because some materials burn more easily in low gravity (E-142).</p>
<p class="alu">Low gravity also changes what can go wrong (E-141). Potatoes land about six times more softly: a tumble on the Moon is like a 5 cm drop on Earth instead of 30 cm, so bruising should fall. But wet growing media clings to the tubers just as hard while gravity pulls six times more weakly, so the drum may not clean them as well. An Earth bench test proves the gentleness, not the cleaning. We propose a rinse spray in the drum and a short reduced-gravity test before relying on it.</p>
{tbl(["", "Earth", "Mars", "Moon"], grav)}</div>
<div><span class="kicker">WEIGHT AGAINST CREW TIME</span><h2>Three versions, honestly compared</h2>
<p class="alu">Across the four rooms, robots cut daily crop work from about 11 hours by hand to 3 to 5 hours. They miss our goal of a quarter of the hand work, because watching and maintaining the robots takes most of what is left. With masses built from real catalog parts (E-143), every version pays for its weight on the Moon; on Mars only the shared cell S does.</p>
{tbl(["Version, four rooms", "Hardware", "Crew time per day"], var)}</div>
</div></section>

<section class="band"><div class="wrap">
<span class="kicker">THE DRAWING RECORDS · E-133</span><h2>Every robot part, powered, guarded and drawn</h2>
<p class="alu">The robot carries the same paperwork as every pump and valve in the base. One machine-readable parts list builds four sheets, and an automatic check confirms every part has a power feed, a controller, a safety guard if it moves, a step in the routine and a place on the drawings. The check caught seven missing entries on the first try, all fixed; a planted fake part was caught three ways.</p>
<div class="grid g2">
<div class="facet"><h3>D-411 Parts list</h3><p class="alu">All 23 parts with job, ratings, circuit, controller, safety functions and steps.</p><p><a class="btn ghost" href="drawings.html#D-411">Open D-411</a></p></div>
<div class="facet"><h3>D-412 Power and control</h3><p class="alu">A 120 V dc panel; motion drives behind one hardwired safe torque off; no software in the stop path.</p><p><a class="btn ghost" href="drawings.html#D-412">Open D-412</a></p></div>
<div class="facet"><h3>D-413 Safety and routine</h3><p class="alu">Nine safety functions, the eight-step tray routine, and hand mode for any fault.</p><p><a class="btn ghost" href="drawings.html#D-413">Open D-413</a></p></div>
<div class="facet"><h3>D-414 Details</h3><p class="alu">Gantry section, tray elevator, tuber drum and the standard tray, dimensioned.</p><p><a class="btn ghost" href="drawings.html#D-414">Open D-414</a></p></div>
</div><p class="alu">Power check (E-134): the four rooms' robots add 2.6 to 7.7 kW on average and 10 kW at peak, 1.0% to 2.8% on top of the food system's 272.7 kW. That load is now a row in the main power table (D-200).</p><p><a class="btn ghost" href="reports/E-133.html">Full report (E-133)</a> <a class="btn ghost" href="reports/E-134.html">Power check (E-134)</a></p></div></section>

<section class="band"><div class="wrap narrow">
<div class="facet"><span class="kicker">THE HONEST LIMIT</span><p class="alu">This is a screen on paper with assumed speeds and masses. No harvest robot has flown, the best pepper robot succeeds 61% of the time in good conditions and 18% in ordinary ones, and our first test control was too weak to catch a broken rule until we fixed it (reported in E-132). Nothing here may be called "works" until the Earth bench test harvests real sweet potato trays without crew. Still open: real hardware masses and reliability, the upper-shelf planting schedule and the low-gravity drum.</p></div>
{src(*HARV_SRC)}</div></section>'''
    return shell("harvest.html", "Robot harvest", "How every growth room harvests by bringing trays to a fixed robot, what low gravity does to it, and the honest limits.", body)
