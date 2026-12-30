"""E-523: put the hooked upper rows, the side-wall grip and the seed-to-store table on the sheets (D-410, D-411, D-413, D-414). AI safety gate not yet passed; human review required (DR-25)."""
s = open("draw_gd_E522.py").read()
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)
sub('s.checked = "E-522 AI checks;', 's.checked = "E-523 AI checks;')
sub('"(E-511)"' if '"(E-511)"' in s else '(188, "OI-604")', '(188, "OI-604")\nNEWH["Drying cabinet, thresher and root store: place, power, dust control (E-523)"] = (189, "OI-615"); NEWH["Hooked upper rows: pull, jam, release and drip test (E-523)"] = (190, "OI-616")\nE523 = json.load(open("../E523/results_E523.json"))')
sub('json.load(open("../E485/tables/E141.json")); K41', 'json.load(open("../E523/E141.json")); K41')
sub('"../E519/harvest_model_v5.json"', '"../E523/harvest_model_v6.json"')
sub('src_rows=[["E-141", "E-485"]] * 4, size=6, rowh=0.15, title="Upper tier blocks and tray elevators (E-141, E-485)")', 'src_rows=[["E-141", "E-523"]] * 4, size=6, rowh=0.15, title="Upper tier blocks and tray elevators (E-141, E-523)")')
sub('("Tier half-rows are planted and harvested as one block. In the 3D model all 1,023 trays can be lifted out (E-519).", ["E-132", "E-519"])', '("Tier half-rows are one block: 8 trays hooked together, drawn out one at a time by the lift (D-414). In the 3D model all 1,023 trays come out.", ["E-132", "E-523"])')
sub('("Grain heads and straw go to the commons mill (D-500).", ["D-500"])', '("Every crop, seed to store: table on D-413. Grain is dried and threshed before the mill (D-500).", ["D-500", "E-523"])')
sub('("The upper tier carries only crops that store (potato, sweet potato, bean, peanut, wheat); salad crops and peppers stay on the lower racks.", ["E-141"])', '("The upper tier carries only crops that store and need no hand work: potato, bean, peanut, wheat. Sweet potatoes (vines trimmed), salad crops and peppers stay low.", ["E-141", "E-523"])')
sub('"4 tools; wrist turns 180 deg; gripper 20 kg; picker 24 s per fruit, 18 to 61% success"', '"4 tools; wrist turns 180 deg; grips a tray by its side wall, 20 kg; picker 24 s per fruit, 18 to 61% success"')
sub('"Lower tier trays to the work shelf", "8 units, 20 kg, travel 1.92 m, 0.2 m/s, peak 0.15 kW, 34 to 42 kg each; wait at 2.82 m"', '"Draw upper rows, lower trays", "8 units, 20 kg, 1.92 m at 0.2 m/s, peak 0.15 kW, 34 to 42 kg plus 5 kg row drive; wait at 2.82 m"')
sub('"0.55 x 0.60 m, 0.33 m2, 20 kg loaded at most"),', '"0.55 x 0.60 m, 0.33 m2, 20 kg loaded at most; a hook at each end"),')
# D-413: every crop from seed to store
sub('hl(11.1, 3.32, "Drum design for low gravity", "OI-233", "drum design for low gravity")', '''_e23 = ["E-523"]; _pt = E523["potato_tray"]
sh.table(0.45, 3.75, ["Crop", "Starts as (a tray)", "Before harvest", "Taken off", "Made to keep", "Kept"], [
    ("wheat", "own grain, 264", "water off when the grain is ripe", "heads and top straw cut", "drying cabinet to 13% water, then thresher", "sealed and dry"),
    ("white potato", "own small tuber, 1", f"water off about 2 days, lights on: {_pt['drained_kg'][0]:.0f} to {_pt['drained_kg'][1]:.0f} kg, not {_pt['wet_kg'][0]:.0f} to {_pt['wet_kg'][1]:.0f}", "tops cut, then drum", "eaten first, or 10 to 14 days at 14 degC, damp", "root store, dark, 14 degC"),
    ("sweet potato", "tips of the vines just cut, 4", "vines trimmed by hand; lower racks only", "vines cut, then drum", "4 to 7 days at 29 degC, damp, not washed", "root store, 14 degC"),
    ("peanut", "own seed, 6", "water off when the pods are ripe", "drum", "drying cabinet that day, 35 degC at most, to 10%", "in the shell, dry"),
    ("dry bean", "own seed, 20", "water off when most pods have turned", "whole plants cut", "drying cabinet, then thresher", "sealed and dry"),
    ("lettuce", "seed, 8", "nothing", "whole heads cut", "washed", "cold store, eaten in days"),
    ("kale", "seed, 6", "picked leaf by leaf from the lower racks", "leaves cut", "washed", "cold store, eaten in days"),
    ("pepper", "seed, 1", "flowers shaken at each visit", "ripe fruit picked about weekly", "washed", "cold store, under 2 weeks")],
    [0.85, 1.7, 2.95, 1.55, 2.35, 1.2], src_rows=[_e23] * 8, size=5.9, rowh=0.16, title="Every crop from seed to store (E-523)")
hl(4.2, 1.95, "Drying cabinet, thresher and root store: place, power, dust control (E-523)", "OI-615", "drying cabinet, thresher, root store: place, power, dust control")
sh.t(4.2, 1.72, "All but peppers set their own pollen or need none; room air moves at 0.20 to 0.70 m/s (E-485). OI-499", size=6, role="ref", va="center", src=_e23)
hl(11.1, 3.32, "Drum design for low gravity", "OI-233", "drum design for low gravity")''')
# D-414: the hooked row
sub('"arms, 7 mm between trays, so each one", "slides out into a lane."', '"arms, 7 mm between trays. Lower trays", "slide out into a lane; upper ones below."')
sub('hl(3.0, 0.62, "Drum design for low gravity", "OI-233", "drum design for low gravity")', '''hl(0.45, 0.62, "Drum design for low gravity", "OI-233", "drum design for low gravity"); hl(3.4, 0.62, "Hooked upper rows: pull, jam, release and drip test (E-523)", "OI-616", "hooked upper rows: pull, jam, release and drip test")
_e23 = ["E-523"]; K6 = 1 / 1.25; ox, oy = 0.75, 1.12; pt = 0.608375 * K6                              # upper row, seen from the side
sh.t(0.45, 2.02, "Upper row from the side: 8 trays hooked, drawn out by the lift (1 in = 1.25 m)", size=7.5, weight="bold", role="ref")
R(ox, oy, 4.867 * K6, 0.035, fc="#7f8c8d", ec="#7f8c8d"); R(ox, oy + 0.035, 4.867 * K6, 0.04 * K6, fc="#d5d8dc", ec="none")
for _i in range(8):
    if _i: R(ox + _i * pt + 0.004 * K6, oy + 0.035 + 0.04 * K6, 0.60 * K6, 0.11 * K6, fc="#e9f7ef", ec="#1e8449", lw=0.7)
    if _i > 1: R(ox + _i * pt - 0.05 * K6, oy + 0.037 + 0.012 * K6, 0.10 * K6, 0.026 * K6, fc="#34495e", ec="#34495e", lw=0.3)
_px = ox + 8 * pt + 0.02
R(_px, oy, 0.61 * K6, 0.035, fc="#fdebd0", ec="k"); R(_px, oy + 0.035, 0.61 * K6, 0.04 * K6, fc="#5dade2", ec="none"); R(_px + 0.004, oy + 0.035 + 0.04 * K6, 0.60 * K6, 0.11 * K6, fc="#e9f7ef", ec="#1e8449", lw=0.7); R(_px - 0.05 * K6, oy + 0.037 + 0.012 * K6, 0.10 * K6, 0.026 * K6, fc="#34495e", ec="#34495e", lw=0.3)
sh.ax.annotate("", xy=(ox + 5.2 * pt, oy + 0.30), xytext=(ox + 3.2 * pt, oy + 0.30), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.18", color="#333333", lw=1.0), zorder=8); sh.t(ox + 4.2 * pt, oy + 0.38, "row moves one place, 0.61 m", size=6, ha="center", src=_e23, role="label")
sh.ax.annotate("", xy=(_px + 0.24, oy - 0.27), xytext=(_px + 0.24, oy - 0.02), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.18", color="#333333", lw=1.0), zorder=8); sh.t(_px + 0.34, oy - 0.16, "then down to 0.90 m", size=6, ha="left", va="center", src=_e23, role="label")
sh.t(ox, oy - 0.14, "empty place", size=6, src=_e23, role="ref", va="center"); sh.t(ox + 2.2 * pt, oy - 0.14, "runners 40 mm high; hooks sit between them", size=6, src=_e23, role="label", va="center")
_pl = E523["A"]["pull_N"]
for _k, _t in enumerate((f"Pull for 8 trays of 20 kg: Earth {_pl['earth']} N, Mars {_pl['mars']} N, Moon {_pl['moon']} N. The drive gives 1,000 N, stops at 800 N.", "A hook couples when pushed, holds when pulled and lets go when its tray is lowered.", "The drive rides the lift, so it is mended at 0.90 m. An empty tray pushed in", "hooks a stranded row. Each place has its own drip and drains to an open gutter.")): sh.t(8.65 if False else 5.55, 1.86 - 0.14 * _k, _t, size=6, va="center", src=_e23, role="label")''')
sub('("Tier trays are planted and harvested in half-row blocks so an elevator never digs a buried tray (D-410).", s133)', '("Upper rows are one block (D-410): all 8 old trays come out before a new one goes in. New trays wait on the other 7 lifts.", ["E-523"])')
open("draw_gd.py", "w").write(s)
s = open("draw_gd.py").read()
sub('"Tier tray: one TEL-Gn at a time lowers it to 0.90 m. Lower tray: crew set it on HS-Gn (about 2 min)"', '"Upper row: one TEL-Gn at a time draws the hooked row one place and lowers its front tray to 0.90 m. Lower tray: crew set it on HS-Gn (about 2 min)"')
sub('"GHR-Gn sets the tray on its elevator or shelf; TEL-Gn raises tier trays and waits at 2.82 m; the robot may not cross until ZSE-HV-Gn shows it up"', '"New upper tray waits on another lift at 2.82 m until all 8 old ones are out, then the row is pushed in. Robot may not cross until ZSE-HV-Gn shows lifts up"')
sub('"Racks on back posts, harvest cell fits its tray (E-519); room air follows oxygen (E-522)")', '"Racks on back posts, hooked upper rows, every crop seed to store (E-519, E-523); room air follows oxygen (E-522)")')
s = s.replace("X", "X")
open("draw_gd.py", "w").write(s)
