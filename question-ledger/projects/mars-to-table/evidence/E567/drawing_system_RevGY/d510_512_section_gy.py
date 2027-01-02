# ---------------- Galley sheets (E-144, E-145): D-510 plan and elevation, D-511 crop-to-plate flow, D-512 equipment list and galley power ----------------
FM = json.load(open("../E372/p10p/model.json")); FR = json.load(open("../E372/p10p/results_model.json")); E147S = json.load(open("../E372/p10p/timing.json"))["summary"]  # Rev BQ: model v4 (E-148 sourcing)  # Rev BP: model v3 (DR-55)
FE = {e["tag"]: e for e in FM["equipment"]}; s144 = ["E-144"]; s145 = ["E-145"]
def gbox(x, y, w, h, tag, fc="#f4f6f7", ec="k", lw=0.9, ls="-", size=6, src=s144):
    sh.ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, ls=ls, zorder=5))
    sh.t(x + w / 2, y + h / 2, tag, size=size, weight="bold", ha="center", va="center", role="tag", src=src)

# ---- D-510 galley plan and cooking-line elevation
sh = S("D-510"); sh.scale = "Plan 1 in = 0.5 m"; resolved_new(sh, _H157, "(E-372): bigger crop plan menu, portion-weighted, see D-510 to D-512")
head(sh, "Galley GAL-C1 in the commons: every machine the recipes use (E-144), laid out in a 5.0 x 3.08 m zone. Electric and enclosed only; no open-oil frying.")
K = 2.0; X0, Y0 = 0.8, 3.7; ZW, ZD = 5.0, 3.08
sh.ax.add_patch(Rectangle((X0, Y0), ZW * K, ZD * K, fill=False, ec="k", lw=1.6, zorder=3))
P = lambda x, y: (X0 + x * K, Y0 + y * K)
LAY = [("CS-C1", 0.0, 0.80), ("PL-C1", 0.75, None), ("MX-C1", 1.24, None), ("DH-C1", 1.78, None), ("HW-C1", 2.27, None), ("CO-C1", 2.62, None), ("HOB-C1", 3.33, None),
       ("PC-C1-1", 3.78, None), ("PC-C1-2", 4.23, None), ("VP-C1", 4.65, None)]
for tg, x, d in LAY:
    w, dd = FE[tg]["foot"]; dd = d or dd; x0, y0 = P(x, ZD - dd); gbox(x0, y0, w * K, dd * K, tg, fc="#fdf2e9" if tg in ("CO-C1", "HOB-C1", "PC-C1-1", "PC-C1-2", "HW-C1", "DH-C1") else "#f4f6f7")
LB = [("SAN-C1", 0.0), ("DW-C1", 1.05), ("HWS-C1", 1.70), ("WT-C1", 2.20), ("BIN-R-C1", 4.60)]
for tg, x in LB:
    w, dd = (0.5, 0.4) if tg == "HWS-C1" else FE[tg]["foot"]; x0, y0 = P(x, 0); gbox(x0, y0, w * K, dd * K, tg, fc="#eaf2f8" if tg in ("SAN-C1", "DW-C1", "HWS-C1") else "#f4f6f7")
for tg, x in (("BL-C1", 2.35), ("PS-C1", 2.75)):
    w, dd = FE[tg]["foot"]; x0, y0 = P(x, 0.38); gbox(x0, y0, w * K, dd * K, tg, fc="#ffffff", size=5.5 if False else 6)
hx0, hy0 = P(2.55, ZD - 0.85); sh.ax.add_patch(Rectangle((hx0, hy0), (4.68 - 2.55) * K, 0.85 * K, fill=False, ec="#922b21", lw=1.0, ls="--", zorder=6))
sh.t(hx0 + 0.05, hy0 - 0.12, "HD-C1 hood above (dashed), F-GR-C1 grease filter, WM-C1 mist", size=6, role="ref", src=["D-500"])
for tg, yy in (("PNL-GAL-C1", 1.55),):
    w, dd = FE[tg]["foot"]; x0, y0 = P(ZW, yy)
    sh.ax.add_patch(Rectangle((x0, y0), dd * K, w * K, fc="#e8f8f5", ec="k", lw=0.9, zorder=5))
    sh.t(x0 + dd * K / 2, y0 + w * K / 2, tg, size=6, weight="bold", ha="center", va="center", role="tag", src=s145, rotation=90)
sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 1.3)[1], "on wall", size=6, role="ref"); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1], "INV-GAL-C1:", size=6, role="ref", src=["E-567"]); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1] - .12, "beside PNL-C1", size=6, role="ref", src=["E-567"]); sh.t(P(ZW, 0)[0] + 0.05, P(ZW, 2.55)[1] - .24, "(D-429)", size=6, role="ref", src=["E-567"])
ax_, ay_ = P(2.4, 0.70); sh.ax.annotate("", xy=(ax_, P(0, ZD - 0.80)[1]), xytext=(ax_, ay_), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
sh.t(ax_ + 0.06, (ay_ + P(0, ZD - 0.80)[1]) / 2, "aisle 1.58 m", size=6, role="label", src=s145, va="center")
sh.ax.annotate("", xy=(P(5.0, 0)[0], Y0 - 0.25), xytext=(X0, Y0 - 0.25), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
sh.t(X0 + ZW * K / 2, Y0 - 0.4, "5.0 m", size=6, ha="center", role="label", src=s145)
sh.ax.annotate("", xy=(X0 - 0.25, Y0 + ZD * K), xytext=(X0 - 0.25, Y0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
sh.t(X0 - 0.32, Y0 + ZD, "3.08 m", size=6, ha="right", va="center", role="label", src=s145, rotation=90)
sh.t(X0, Y0 + ZD * K + 0.12, "Plan (line A, cooking and prep, along the top wall; line B, sinks, wash and tables, along the bottom wall)", size=7, weight="bold", role="ref")
sh.t(X0 + 0.02, Y0 + ZD * K / 2 + 0.05, "in from stores, produce bins and the mushroom room", size=6, role="ref")
sh.t(X0 + ZW * K - 0.02, Y0 + ZD * K / 2 + 0.05, "out to dining", size=6, ha="right", role="ref")
sh.t(X0, Y0 - 0.62, "ML-C1 mill stays in its inerted enclosure EN-C1-02 (D-500); flour, cracked wheat and flakes come to line A in closed bins.", size=6, role="ref", src=["D-500"])
# elevation of line A cooking end
EX0, EY0 = 11.6, 6.35
sh.t(EX0, 9.2, "Elevation of the cooking line (from the aisle)", size=7, weight="bold", role="ref")
sh.ax.plot([EX0, EX0 + 5.0], [EY0, EY0], color="k", lw=1.2, zorder=4)[0].set_gid("section")
sh.ax.add_patch(Rectangle((EX0, EY0), 5.0, 0.9, fill=False, ec="k", lw=0.8, zorder=4))
sh.t(EX0 + 0.75, EY0 + 0.45, "counter 0.9 m", size=6, role="label", src=s145, va="center")
for tg, x in (("DH-C1", 1.78), ("HW-C1", 2.27), ("CO-C1", 2.62), ("HOB-C1", 3.33), ("PC-C1-1", 3.78), ("PC-C1-2", 4.23)):
    w = FE[tg]["foot"][0]; h = {"DH-C1": 0.43, "HW-C1": 0.5, "CO-C1": 0.594, "HOB-C1": 0.12, "PC-C1-1": 0.45, "PC-C1-2": 0.45}[tg]
    sh.ax.add_patch(Rectangle((EX0 + x, EY0 + 0.9), w, h, fc="#fdf2e9", ec="k", lw=0.8, zorder=5))
sh.t(EX0 + 2.95, EY0 + 1.62, "CO-C1", size=6, weight="bold", ha="center", role="tag")
sh.ax.add_patch(Rectangle((EX0 + 2.55, EY0 + 2.0), 2.13, 0.45, fc="#fdedec", ec="#922b21", lw=0.9, zorder=5))
sh.t(EX0 + 3.6, EY0 + 2.22, "HD-C1 hood with WM-C1 mist", size=6, ha="center", va="center", role="tag", src=["D-500"])
sh.ax.annotate("", xy=(EX0 + 0.6, EY0 + 2.0), xytext=(EX0 + 0.6, EY0), arrowprops=dict(arrowstyle="<|-|>,head_length=0.35,head_width=0.12", color="#333333", lw=0.7), zorder=8)
sh.t(EX0 + 0.66, EY0 + 1.5, "hood 2.0 m", size=6, role="label", src=s145, va="center")
y = notes(sh, 11.3, 5.75, [
    ("Every machine is the reference unit named on D-512 or a spec for one; the recipe process book gives each dish step by step on these tags (E-144).", s144),
    ("Water boils at 84.5 degC at cabin pressure: beans, rice, lentils and stews cook in stock cookers PC-C1-1 and PC-C1-2, which hold their rating above the cabin, so food reaches about 106 degC (DR-96). Beans: at least 100 degC for 10 min, never just simmered.", ["E-306"]),
    ("No frying in open oil: hash, fried rice and chips roast in CO-C1; flatbreads and pancakes go on the HOB-C1 griddle, pan limit 200 degC, lids on.", s144),
    ("DW-C1 sanitizes with hot water: wash and rinse at 74 degC, 10.5 K below the cabin boiling point, no chemical into the water loop (DR-55, E-147).", ["E-147"]),
    ("Fire: smoke or heat at the hood opens K-GAL-C1 and PNL-GAL-C1, closes the hood damper and releases WM-C1 (SF-20, D-500).", ["D-500"]),
    (f"Floor: machines and their working space use {f1(FR['T4']['with_access_m2'])} m2 of the {f1(FR['T4']['zone_m2'])} m2 galley and processing zone (E-049).", s144)], w=5.3, size=6.2)
resolved_new(sh, "Dishwasher sanitizer that suits the water-recovery loop", "(DR-55): hot-water sanitizing, no chemical")
sh.hold(13.6, y - 0.15, "Timed cooking trial of all dishes at cabin pressure", "OI-249", ha="left")
save(sh, "D-510_Galley_plan_and_elevation", holdpos=(0.45, 2.75), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)

# ---- D-511 crop-to-plate flow
sh = S("D-511"); sh.scale = "Not to scale"
head(sh, "Crop to plate: where every ingredient comes from, which machine prepares it, which machine cooks it, and where the dishes and waste go (every recipe, E-144).")
SRCB = [("Potato store (dark, cool)", ["PL-C1", "VP-C1"]), ("Sweet potato store (cured)", ["PL-C1", "VP-C1"]), ("Grain bin (wheat)", ["ML-C1"]), ("Dry bean bin", ["CS-C1"]),
        ("Peanut pods from the harvest drum", ["PS-C1", "CO-C1"]), ("Produce bin (lettuce, kale, pepper)", ["SAN-C1", "VP-C1"]), ("Mushroom room MUSH-C1", ["VP-C1"]), ("Earth pantry (packages)", ["WT-C1"])]
PREPB = [("PL-C1", "scrub, skins on"), ("VP-C1", "slice, dice, grate"), ("ML-C1", "flour, cracked wheat, flakes"), ("SAN-C1", "sanitize and spin"), ("PS-C1", "shell peanuts"), ("CS-C1", "soak beans 12 h; chill"), ("WT-C1", "open, weigh")]
COOKB = [("PC-C1-1", "beans, soups, stews, curries"), ("PC-C1-2", "rice, potatoes for mash"), ("CO-C1", "roast, bake, steam, proof, toast"), ("HOB-C1", "sauces, noodles, griddle breads"),
         ("MX-C1", "doughs, batters, mash"), ("BL-C1", "peanut butter, dips, salsa"), ("DH-C1", "dried sweet potato, chips"), ("HW-C1", "80 degC water for cocoa and milk")]
ys = lambda i: 9.4 - i * 0.62
xs1, xs2, xs3, xs4 = 0.6, 4.0, 7.1, 10.4
sh.t(xs1, 9.85, "Sources", size=8, weight="bold", role="ref"); sh.t(xs2, 9.85, "Prepare", size=8, weight="bold", role="ref"); sh.t(xs3, 9.85, "Cook", size=8, weight="bold", role="ref"); sh.t(xs4, 9.85, "Serve, wash, waste", size=8, weight="bold", role="ref")
pos = {}
for i, (nm, _) in enumerate(SRCB):
    sh.ax.add_patch(Rectangle((xs1, ys(i) - 0.2), 2.6, 0.4, fc="#eafaf1" if "Earth" not in nm else "#eaf2f8", ec="k", lw=0.8, zorder=5)); sh.t(xs1 + 1.3, ys(i), nm, size=6, ha="center", va="center", role="ref")
for i, (tg, jb) in enumerate(PREPB):
    sh.ax.add_patch(Rectangle((xs2, ys(i) - 0.2), 2.3, 0.4, fc="#f4f6f7", ec="k", lw=0.8, zorder=5)); sh.t(xs2 + 0.08, ys(i) + 0.06, tg, size=6, weight="bold", role="tag", va="center", src=s144)
    sh.t(xs2 + 0.08, ys(i) - 0.1, jb, size=6, role="ref", va="center"); pos[tg] = (xs2, ys(i))
for i, (tg, jb) in enumerate(COOKB):
    sh.ax.add_patch(Rectangle((xs3, ys(i) - 0.2), 2.5, 0.4, fc="#fdf2e9", ec="k", lw=0.8, zorder=5)); sh.t(xs3 + 0.08, ys(i) + 0.06, tg, size=6, weight="bold", role="tag", va="center", src=s144)
    sh.t(xs3 + 0.08, ys(i) - 0.1, jb, size=6, role="ref", va="center", src=s144); pos.setdefault(tg + "_c", (xs3, ys(i)))
arw = dict(arrowstyle="-|>,head_length=0.3,head_width=0.1", color="#566573", lw=0.6)
for i, (nm, tgts) in enumerate(SRCB):
    for t in tgts:
        if t in pos: sh.ax.annotate("", xy=(pos[t][0], pos[t][1]), xytext=(xs1 + 2.6, ys(i)), arrowprops=arw, zorder=4)
        elif t + "_c" in pos: sh.ax.annotate("", xy=(xs3, pos[t + "_c"][1]), xytext=(xs1 + 2.6, ys(i)), arrowprops=dict(arw, color="#b9770e"), zorder=4)
sh.ax.annotate("", xy=(xs3, 7.0), xytext=(xs2 + 2.3, 7.0), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.15", color="k", lw=1.4), zorder=4)
sh.t(xs2 + 2.35, 7.08, "prepared food", size=6, role="ref")
SERVE = [("WT-C1", "plate and serve", 9.4), ("DW-C1", "wash: hot water 74 degC", 8.3), ("BIN-R-C1", "peels, trimmings, plate waste", 7.2)]
for tg, jb, yy in SERVE:
    sh.ax.add_patch(Rectangle((xs4, yy - 0.2), 2.6, 0.4, fc="#eaf2f8", ec="k", lw=0.8, zorder=5)); sh.t(xs4 + 0.08, yy + 0.06, tg, size=6, weight="bold", role="tag", va="center", src=s144); sh.t(xs4 + 0.08, yy - 0.1, jb, size=6, role="ref", va="center")
sh.ax.annotate("", xy=(xs4, 9.4), xytext=(xs3 + 2.5, 8.2), arrowprops=dict(arrowstyle="-|>,head_length=0.4,head_width=0.15", color="k", lw=1.4), zorder=4)
sh.ax.annotate("", xy=(xs4 + 1.3, 8.5), xytext=(xs4 + 1.3, 9.2), arrowprops=arw, zorder=4); sh.ax.annotate("", xy=(xs4 + 1.3, 7.4), xytext=(xs4 + 1.3, 8.1), arrowprops=arw, zorder=4)
sh.t(xs4, 6.75, "to the residue loop BR-C1 (D-500); bran to the mushroom room", size=6, role="ref", src=["D-500"])
sh.t(xs4, 6.55, "grey water from PL-C1, SAN-C1 and DW-C1 to the water loop (D-300)", size=6, role="ref", src=["D-300"])
T1 = FR["T1"]; dev = T1["device_busy_h_per_sol"]; use = {}
for r in FM["recipes"]:
    for t in {s["device"] for s in r["steps"]}: use[t] = use.get(t, 0) + 1
rows = [(t, FE[t]["name"].split(" (")[0], f"{use.get(t, 0)}", f2(dev.get(t, 0.0))) for t in ("CO-C1", "HOB-C1", "PC-C1-1", "PC-C1-2", "MX-C1", "VP-C1", "PL-C1", "ML-C1", "DH-C1", "DW-C1", "BL-C1", "HW-C1")]
yt = sh.table(0.6, 4.35, ["Tag", "Machine", "Dishes using it", "Busy (h per sol)"], rows, [0.9, 3.4, 1.1, 1.1], src_rows=[s144] * len(rows), size=6.0, rowh=0.16, title="Machine use over the menu cycle")
_kwh = E147S["controls"]["C2_scheduled_kWh_per_sol"]
notes(sh, 7.6, 4.35, [(f"Per sol on average: {f1(_kwh)} kWh of galley energy with the hot-water dishwasher (E-147; E-146 gave 10.8 kWh with the chemical one), {R488['galley']['per_sol_L']:.0f} L of water with the sinks (E-488) and {f2(T1['crew_h_per_sol'])} h of crew time (most {f2(T1['crew_h_max_sol'])} h).", s144),
    ("Beans are always soaked in CS-C1 and then pressure-cooked; potatoes keep their skins; produce eaten raw is sanitized at SAN-C1.", s144),
    ("The brown arrow goes straight to a cooking machine (peanuts roast in CO-C1); grey arrows go to preparation first.", s144),
    ("The recipe process book walks each dish through these boxes step by step.", s144)], w=5.0, size=6.2)
save(sh, "D-511_Galley_crop_to_plate_flow", holdpos=(0.45, 1.45), holdw=[0.6, 4.4, 0.7], keypos=None, keycols=1)

# ---- D-512 galley equipment list and power one-line
sh = S("D-512"); sh.scale = "Not to scale"
head(sh, "Galley equipment: each machine's spec and the real product it is based on, its oxygen route and tests, and how the galley is powered from the 120 V dc base.")
def cut(t, n):
    if len(t) <= n: return t
    t = t[:n]; k = max(t.rfind(", "), t.rfind("; "))
    return t[:k] if k > n // 2 else t[:t.rfind(" ")]
rows = []
for e in FM["equipment"]:
    rows.append((e["tag"], cut(e["name"].split(" (")[0], 52), cut(e["ref"]["unit"], 58) + (")" if cut(e["ref"]["unit"], 58).count("(") > cut(e["ref"]["unit"], 58).count(")") else ""), f"{e['kW']:g}", f"{e['kg']:g}", f"{e['foot'][0]:g} x {e['foot'][1]:g}", e["o2"]["route"], ", ".join(e["o2"]["tests"]) or "none"))
yl = sh.table(0.45, 9.85, ["Tag", "Machine", "Based on", "Power (kW)", "Mass (kg)", "Footprint (m)", "Oxygen route", "Tests (D-611)"], rows,
              [1.0, 3.0, 3.6, 0.7, 0.7, 1.0, 1.15, 0.95], src_rows=[s144] * (len(rows) - 3) + [s145, s145, s144], size=6.0, rowh=0.158, title="Galley equipment list (17 machines and the galley power equipment)")
sh.t(0.45, yl - 0.13, "Reference products are named so a builder can copy them (E-148). PNL-GAL-C1 and DW-C1 are specs with no product yet; PS-C1 is an open design (HOLD below).", size=6, role="ref")
sh.t(0.45, yl - 0.29, "PC-C1-1 and PC-C1-2 are stock cookers: they regulate above the cabin, so buy units rated at least 46 kPa gauge (100 degC here); a 70 kPa gauge unit gives about 106 degC (DR-96, E-306).", size=6, role="ref", src=["E-306"])
# power one-line
Y1 = yl - 1.3; xA = 1.0
def obox(x, y, w, h, tg, sub, fc="#f4f6f7"):
    sh.ax.add_patch(Rectangle((x, y - h / 2), w, h, fc=fc, ec="k", lw=0.9, zorder=5)); sh.t(x + w / 2, y + 0.06, tg, size=6, weight="bold", ha="center", va="center", role="tag", src=s145); sh.t(x + w / 2, y - 0.1, sub, size=6, ha="center", va="center", role="ref")
obox(xA, Y1, 1.5, 0.42, "PNL-C1", "120 V dc (D-200)"); obox(xA + 2.0, Y1, 1.3, 0.42, "K-GAL-C1", "fire cut-off (SF-20)", fc="#fdedec")
obox(xA + 3.8, Y1, 1.6, 0.42, "INV-GAL-C1", "dc to 230/400 V ac", fc="#e8f8f5"); sh.t(xA + 3.8, Y1 - 0.33, "beside PNL-C1 (D-429)", size=6, role="ref", src=["E-567"]); obox(xA + 5.9, Y1, 1.8, 0.42, "PNL-GAL-C1", "with PM-GAL-C1", fc="#e8f8f5")
for xa, xb in ((xA + 1.5, xA + 2.0), (xA + 3.3, xA + 3.8), (xA + 5.4, xA + 5.9)): sh.ax.plot([xa, xb], [Y1, Y1], color="#b03a2e", lw=1.4, zorder=4)[0].set_gid("section")
BR = ["CO-C1", "HOB-C1", "PC-C1-1", "PC-C1-2", "HW-C1", "DW-C1", "DH-C1", "PL-C1", "VP-C1", "MX-C1", "BL-C1"]
bx0 = xA + 8.2; sh.ax.plot([bx0, bx0], [Y1 + 0.92, Y1 - 1.0], color="#b03a2e", lw=1.4, zorder=4)[0].set_gid("section"); sh.ax.plot([xA + 7.7, bx0], [Y1, Y1], color="#b03a2e", lw=1.4, zorder=4)[0].set_gid("section")
for j, tg in enumerate(BR):
    col, rr = divmod(j, 6); yy = Y1 + 0.75 - rr * 0.35; xx = bx0 + 0.2 + col * 2.4
    if col == 0: sh.ax.plot([bx0, xx], [yy, yy], color="#b03a2e", lw=0.8, zorder=4)[0].set_gid("section")
    else: sh.ax.plot([bx0 + 2.3, xx], [yy, yy], color="#b03a2e", lw=0.8, zorder=4)[0].set_gid("section")
    sh.t(xx + 0.05, yy, f"{tg}  {FE[tg]['kW']:g} kW", size=6, role="label", src=s144, va="center")
sh.ax.plot([bx0 + 2.3, bx0 + 2.3], [Y1 + 0.92, Y1 + 0.75 - 4 * 0.35], color="#b03a2e", lw=0.8, zorder=4)[0].set_gid("section"); sh.ax.plot([bx0, bx0 + 2.3], [Y1 + 0.92, Y1 + 0.92], color="#b03a2e", lw=0.8, zorder=4)[0].set_gid("section")
sh.t(xA, Y1 + 0.42, "Galley power (one-line)", size=8, weight="bold", role="ref")
sh.t(xA, Y1 - 0.42, "CS-C1 cold store and ML-C1 mill stay on PNL-C1 (D-200).", size=6, role="ref", src=["D-200"])
T2 = FR["T2"]
yt2 = sh.table(0.45, Y1 - 0.75, ["Galley power case", "Power (kW)"], [("Every machine on at once", f1(T2["peak_all_kW"])), ("With the power manager PM-GAL-C1", f1(T2["proposed_limit_kW"])),
     ("Galley share of PNL-C1 before DR-54", f2(T2["d200_galley_kW"])), ("Highest burst in the 14-sol meal simulation", f1(E147S["caps"]["13.52"]["peak_kW"])), ("Energy above that share per sol (kWh)", f1(E147S["caps"]["13.52"]["kWh_above_per_sol"])), ("Average over a sol", f2(_kwh / 24.6))], [3.0, 0.9], src_rows=[s144, s144, ["D-200"], ["E-148"], ["E-148"], ["E-148"]], size=6.0, rowh=0.16, title=None)
sh.t(4.6, Y1 - 0.83, "Power manager priority: oven, one hob zone, one pressure cooker;", size=6, role="ref", src=s144)
sh.t(4.6, Y1 - 0.99, "dishwasher, hot water and the second cooker wait.", size=6, role="ref", src=s144)
sh.t(4.6, Y1 - 1.15, "Inverter loss about 5%: dc draw at the managed peak about 14.2 kW.", size=6, role="ref", src=s145)
resolved_new(sh, "Galley feed on D-200 and the Moon and Mars load-shed tiers", "(DR-54): lights give way in galley bursts")
sh.t(4.6, Y1 - 1.31, "DR-54: during a burst PM-GAL-C1 asks each CTL-Gn to dim its lights by the excess; meals keep their time.", size=6, role="ref", src=["E-146"])
sh.hold(4.6, Y1 - 1.65, "Products for the galley panel and dishwasher; steel sheller build; inverter mass", "OI-250", ha="left")
save(sh, "D-512_Galley_equipment_and_power", holdpos=(0.45, Y1 - 2.15), holdw=[0.6, 4.6, 0.7], keypos=None, keycols=1)
