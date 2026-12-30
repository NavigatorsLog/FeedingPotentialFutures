"""E-523 part C: the steps of every crop, from seed to store. One source for the page, the pictures and the report.
Each step: [heading, words, mark, record]. Marks: drawn = on a sheet before today; written = in a record, on no sheet; new = settled today [CL unless a source is named]. AI safety gate not yet passed; human review required (DR-25)."""
import json
R = json.load(open("results_E523.json")); P = R["potato_tray"]; S = R["seed"]; D = R["trays_per_day"]; K = R["eaten_kg_day"]
TOP = ["Bring it", "Top row: the lift draws the eight hooked trays forward one place and brings the front one down. Lower tray: a crew member slides it out and sets it on the shelf.", "new", "E-523; D-414"]
LOW = ["Bring it", "A crew member slides the tray out into the lane and sets it on the handoff shelf.", "drawn", "D-410"]
C = [
 dict(id="white_potato", name="White potato", where="G1, lower racks and top shelf", days=132, trays=D["white_potato"], kg=K["white_potato"], steps=[
  ["Plant", f"One small tuber of about 50 g, saved from an earlier harvest and rested about 90 days, goes on 2.5 cm of clay granules under a cover that keeps light out. That takes {S['seed_tubers_day']} tubers a day and about {S['tubers_resting']} resting.", "new", "E-400; E-523; OI-412"],
  ["Grow", "132 days. Nobody has to touch it, so it may stand on the top shelf. It needs no pollen, because we eat the tuber.", "written", "E-141; E-407"],
  ["Get ready", f"Water off about two days before, lights on. The plant drinks its own tray down from {P['wet_kg'][0]:.0f} to {P['wet_kg'][1]:.0f} kg to {P['drained_kg'][0]:.0f} to {P['drained_kg'][1]:.0f} kg, under the 20 kg limit.", "new", "E-523; OI-531"],
  TOP,
  ["Take it off", "The robot weighs the tray, sets it on the cutting table and cuts off the tops. Then it tips the tray into the drum: 5 minutes on Earth, 8 on Mars, 12 on the Moon. Granules fall through the mesh. Potatoes roll out to the bin.", "drawn", "D-410; D-413"],
  ["Make it keep", "Scuffed ones are eaten first. The rest heal their skins for 10 to 14 days in the dark, damp, at 14 °C.", "new", "SRC-400"],
  ["Store", "They stay in the same cool, dark root store. Light turns them green and bitter.", "new", "SRC-400; C-373"],
  ["Reset", "Granules and tray are washed, a new tuber goes in, and the tray waits on a lift until its row is ready. Tops go to the digester.", "written", "DR-17; D-410"]]),
 dict(id="sweet_potato", name="Sweet potato", where="G2, lower racks only", days=85, trays=D["sweet_potato"], kg=K["sweet_potato"], steps=[
  ["Plant", f"Four tips, about 15 cm long, cut from the vines being harvested that day. They go straight into the washed tray: about {S['cuttings_day']:.0f} tips a day.", "new", "SRC-412; TP-32"],
  ["Grow", "85 days. Crew trim the vines about twice, so it cannot stand on the top shelf, where the earlier plan had five rows of it. The trimmed tips are good greens.", "new", "E-407; E-523"],
  ["Get ready", "Nothing. The channels hold little water, so the tray is light.", "written", "E-400"],
  LOW,
  ["Take it off", "Vines are cut on the cutting table, next tips set aside. The roots go through the drum, gently, because their skin tears easily.", "drawn", "D-410; SRC-401"],
  ["Make it keep", f"Not washed yet. They sit 4 to 7 days in a warm, damp box at 29 °C, which heals cuts and sweetens them. The box holds about {R['roots']['warm_box_kg']} kg.", "new", "SRC-401"],
  ["Store", "Root store at 14 °C, next to the potatoes. Below about 12 °C they spoil from the cold.", "new", "SRC-401"],
  ["Reset", "Tray washed, tips in, back on the rack. Vines go to the digester or the kitchen.", "drawn", "D-410"]]),
 dict(id="wheat", name="Wheat", where="G3 and G4, lower racks and top shelf", days=90, trays=D["wheat"], kg=K["wheat"], steps=[
  ["Plant", f"264 of our own grains spread on the tray at the seeding stand. Seed takes {S['wheat_g_day']} g a day, {S['wheat_share_pct']}% of the harvest.", "new", "E-400; E-523"],
  ["Grow", "90 days. Nobody touches it. Its flowers set grain by themselves in moving air, as they did in NASA's sealed chamber.", "new", "SRC-185; OI-499"],
  ["Get ready", "When the grain is ripe, at about 37% water, the water goes off. It dries in the cabinet, not on the rack.", "new", "SRC-405"],
  TOP,
  ["Take it off", "On the cutting table the heads and top straw come off first, then the rest of the straw.", "drawn", "D-410; DR-140"],
  ["Make it keep", "Heads spread on mesh trays in a drying cabinet, about 3 days, down to 13% water. Then a small thresher knocks the grain loose.", "new", "SRC-405; SRC-406; SRC-408"],
  ["Store", "Sealed and dry, whole. Milled as the kitchen needs it.", "written", "E-450; D-500"],
  ["Reset", "Tray washed, seeded, and waits on a lift. Straw feeds the mushrooms and the digester.", "drawn", "D-500"]]),
 dict(id="dry_bean", name="Dry bean", where="G2, lower racks and top shelf", days=85, trays=D["dry_bean"], kg=K["dry_bean"], steps=[
  ["Plant", f"20 of our own beans to a tray, about {S['bean_seeds_day']} a day.", "new", "E-400; E-523"],
  ["Grow", "85 days, a bush kind that ripens together. The flowers pollinate themselves. Nobody touches it, so it takes the sweet potatoes' place on the top shelf.", "new", "SRC-409; E-523"],
  ["Get ready", "Water off when most pods have turned yellow and leathery.", "new", "SRC-404"],
  TOP,
  ["Take it off", "Whole plants are cut on the cutting table.", "drawn", "D-410"],
  ["Make it keep", "Drying cabinet until the pods are crisp, then the thresher, turned slowly, because very dry beans crack.", "new", "SRC-403; SRC-404"],
  ["Store", "Sealed and dry. Always boiled or pressure cooked before eating.", "written", "E-450; D-512"],
  ["Reset", "Tray washed, seeded, and waits on a lift. Stems and pods go to the digester.", "drawn", "D-410"]]),
 dict(id="peanut", name="Peanut", where="G2 and G3, lower racks and top shelf", days=104, trays=D["peanut"], kg=K["peanut"], steps=[
  ["Plant", f"Six of our own nuts to a tray, about {S['peanut_seeds_day']:.0f} a day. Seed nuts are dried no warmer than 27 °C, or fewer sprout.", "new", "SRC-402; E-523"],
  ["Grow", "104 days. It mostly pollinates itself, then pushes its pods down into the channel. Nobody touches it.", "new", "SRC-410; E-400"],
  ["Get ready", "One pod is opened and checked. If ripe, the water goes off.", "new", "E-523"],
  TOP,
  ["Take it off", "The drum pulls most pods free. A crew member picks off the rest, about 5 minutes a tray (a guess).", "drawn", "D-410; E-523"],
  ["Make it keep", "Into the drying cabinet the same day, never above 35 °C, down to 10% water. Damp nuts left for days can grow a dangerous mould.", "new", "SRC-402; OI-14"],
  ["Store", "Dry, in the shell. Shelled by hand crank when wanted.", "written", "D-512"],
  ["Reset", "Tray washed, planted, and waits on a lift. Plants go to the digester.", "drawn", "D-410"]]),
 dict(id="lettuce", name="Lettuce", where="G1, lower racks by the door", days=28, trays=D["lettuce"], kg=K["lettuce"], steps=[
  ["Plant", f"Eight places in a tray, sown where they grow. About {S['lettuce_seeds_year']} seeds a year, brought from Earth.", "new", "SRC-186; OI-412"],
  ["Grow", "28 days, on racks a person can reach.", "written", "E-141"], LOW,
  ["Take it off", "Whole heads are cut on the cutting table, or by hand.", "drawn", "D-410"],
  ["Store", "Washed, spun dry, cold store, eaten within days.", "drawn", "D-512"],
  ["Reset", "Tray washed and sown again.", "drawn", "D-410"]]),
 dict(id="kale", name="Kale", where="G1, lower racks by the door", days=85, trays=D["kale"], kg=K["kale"], steps=[
  ["Plant", f"Six places in a tray. About {S['kale_seeds_year']} seeds a year, brought from Earth: kale flowers only in its second year.", "new", "E-400; OI-412"],
  ["Grow and pick", "85 days. The outer leaves are picked by hand several times while the plant keeps growing.", "written", "E-407"], LOW,
  ["Take it off", "At the end the last leaves are cut on the cutting table and the plant comes out.", "drawn", "D-410"],
  ["Store", "Washed, cold store, eaten within days. Extra is dried or salted.", "written", "E-450"],
  ["Reset", "Tray washed and sown again.", "drawn", "D-410"]]),
 dict(id="pepper", name="Pepper", where="G1, lower racks by the door, two shelves high", days=85, trays=D["pepper"], kg=K["pepper"], steps=[
  ["Plant", f"One plant to a tray. It is tall, so it takes the space of two shelves. About {S['pepper_seeds_year']} seeds a year, saved from our own fruit.", "new", "E-400; E-523"],
  ["Pollinate", "It pollinates itself, but a shake helps. Crew tap each plant when they walk past.", "new", "SRC-409; SRC-413"],
  ["Pick", "Ripe fruit about once a week, by hand or at the picking stand.", "drawn", "D-410; E-141"],
  LOW,
  ["Store", "Cold store, eaten within two weeks. Longer at 5 °C and the cold marks them.", "new", "SRC-407"],
  ["Reset", "At 85 days the plant comes out, the tray is washed and a new one starts.", "drawn", "D-410"]])]
json.dump(dict(_about=__doc__, crops=C), open("crop_steps.json", "w"), indent=1, ensure_ascii=False)
n = {m: sum(s[2] == m for c in C for s in c["steps"]) for m in ("drawn", "written", "new")}; print(n, sum(n.values()))
