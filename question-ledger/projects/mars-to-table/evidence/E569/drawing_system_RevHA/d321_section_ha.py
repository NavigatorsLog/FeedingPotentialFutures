# ---------------- D-321 (E-195): module coolant loop sizing ----------------
R195 = json.load(open("../E485/tables/E195.json")); I195 = json.load(open("../E485/tables/E195_in.json")); _s5 = ["E-195", "E-485"]   # E-366: bigger crop plan
_W = R195["fluids"]["W"]["by_module"]; _H = R195["HX"]; _T = R195["temps"]
sh = S("D-321"); head(sh, "Module coolant half loops on D-320, sized per half loop on the bigger crop plan: liquid, temperatures, pump flow and head, interface exchanger (E-195, E-366).")
_rows = []
for g in G:
    w = _W[g]; h = _H[g]
    _rows.append((g, f"{I195['heat_peak_kW'][g] / 2:.1f}", f"{w['V_L_min']:.0f}", f"{w['D_mm']:.1f}", f"{w['v_m_s']:.2f}", f"{w['dp_kPa']:.0f}", f"{w['pump_kW']:.2f}", f"{h['duty_kW']:.1f}", f"{h['area_m2']:.1f}", f"{h['hab_flow_kg_s']:.2f}", f"{R195['inventory_L_per_half_loop'][g]:.0f}"))
y = sh.table(0.45, 9.75, ["Module", "Half-loop duty (kW)", "Flow (L/min)", "Pipe bore (mm)", "Speed (m/s)", "Pump rise (kPa)", "Pump input (kW)", "HX-CW-Gn duty (kW)", "HX-CW-Gn area (m2)", "Habitat side (kg/s)", "Liquid per half loop (L)"],
             _rows, [0.7, 1.0, 0.8, 0.9, 0.8, 0.9, 0.9, 1.1, 1.1, 1.1, 1.2], src_rows=[_s5] * 4, size=6.2, rowh=0.19, title="Per half loop (water; each module has two)")
_f = R195["fluids"]; _fr = []
for k in ("W", "PG35", "PG50", "EG40", "HFE"):
    r = _f[k]; F = I195["fluids"][k]
    _fr.append((r["name"], f"{F['freeze_C']:.0f}", f"{F['burst_C']:.0f}", "yes" if r["K48_pass"] else ("no, toxic" if not F["nontoxic"] else ("no, out of production" if not F["in_production"] else "no")),
                f"{100 * r['by_module']['G1']['pump_frac']:.2f}", "yes" if r["K49_pass"] else "no", "no"))
y2 = sh.table(0.45, y - 0.45, ["Liquid", "Freezes (degC)", "Burst safe to (degC)", "Normal use", "Pump, G1 (% of duty)", "Pump rule", "Survives cold soak"], _fr, [2.6, 0.9, 1.1, 1.5, 1.2, 0.8, 1.2], src_rows=[_s5] * 5, size=6.2, rowh=0.19, title="Liquids tested against the rules")
sh.t(11.3, 9.75, "Loop temperatures", size=7.5, weight="bold")
for _i, (_a, _b) in enumerate((("TCS-HAB supply (CW-SP-01)", f"{_T['hab_supply']:.0f} degC"), ("TCS-HAB return (CW-SP-02)", f"{_T['hab_return']:.0f} degC"), ("Half loop supply to HX-Gn", f"{_T['mod_supply']:.0f} degC"), ("Half loop return from HX-Gn", f"{_T['mod_return']:.0f} degC"), ("HX-CW-Gn approach", f"{I195['approach_K']:.0f} degC"), ("Supply air, room 23 degC", "at least 13 degC"))):
    sh.t(11.3, 9.45 - 0.2 * _i, _a, size=6.3, src=_s5); sh.t(14.6, 9.45 - 0.2 * _i, _b, size=6.3, src=_s5)
R196 = json.load(open("../E485/tables/E196.json")); _s6 = ["E-196"]; _g6 = R196["gas_per_half_loop"]; _dr = R196["drain"]
from matplotlib.patches import Rectangle as _RB
def _bx(x, y, tag, sub, w=1.25):
    sh.ax.add_patch(_RB((x - w / 2, y - 0.2), w, 0.4, fill=False, ec="k", lw=1.0, zorder=5)); sh.t(x, y + 0.03, tag, size=6.3, ha="center", weight="bold", in_symbol=True); sh.t(x, y - 0.13, sub, size=6, ha="center", role="ref", in_symbol=True)
def _ar(p, q, c="#555555"): sh.ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=c, lw=0.9), zorder=4)
_y0 = y2 - 0.75
sh.t(11.3, 7.9, "Detail A: drain-down with no power (typical half loop, E-196)", size=7.5, weight="bold")
_bx(12.0, 7.3, "CYL-N2-Gn-A", f"{_g6['bottle_L']:.1f} L at 10 MPa"); _bx(13.7, 7.3, "PCV-CW-Gn-A", "self-acting, +50 kPa"); _bx(15.4, 7.3, "FPV-CW-Gn-A2", "opens at 2 degC")
_bx(15.4, 6.3, "Half loop A", "high point to low point"); _bx(15.4, 5.3, "FPV-CW-Gn-A1", "opens at 2 degC, 25 mm"); _bx(13.7, 5.3, "TK-DB-Gn-A", "drain tank, open (DR-92)"); _bx(12.0, 5.3, "VO-DB-Gn-A", "vent outlet, under the floor")
_ar((12.63, 7.3), (13.07, 7.3), "#6c3483"); _ar((14.33, 7.3), (14.77, 7.3), "#6c3483"); sh.t(14.55, 7.55, "nitrogen", size=6, ha="center", role="ref")
_ar((15.4, 7.1), (15.4, 6.5), "#6c3483"); _ar((15.4, 6.1), (15.4, 5.5), "#ca6f1e"); _ar((14.77, 5.3), (14.33, 5.3), "#ca6f1e"); sh.t(14.55, 5.05, "water", size=6, ha="center", role="ref"); _ar((13.07, 5.3), (12.63, 5.3), "#6c3483"); sh.t(12.85, 5.55, "nitrogen", size=6, ha="center", role="ref")
sh.t(11.3, 4.85, "Vent outlet at least 1.7 m from any work or walk position (E-243)", size=6, role="ref", src=["E-243"])
sh.t(11.3, 4.6, "Same on half loop B (suffix B). No power is used: both valves open on falling water temperature.", size=6, role="ref", src=_s6)
sh.hold(11.3, 4.3, "Drain-down completeness in HX-Gn coil and HX-CW-Gn plates proven by test", "OI-138")
sh.hold(11.3, 4.0, "Vent outlet placed in the room; room O2 analyzers powered in a power loss", "OI-303")
notes(sh, 0.45, y2 - 0.45, [
    ("Liquid (E-195): water, the only liquid that passed both the normal-use rule (freezes at least 3 K below the 4 degC habitat supply, non-toxic, in production) and the pump rule (pump at most 2% of duty). Propylene glycol at 35% by volume missed the pump rule narrowly (about " + f"{100 * R195['fluids']['PG35']['by_module']['G1']['pump_frac']:.1f}" + "% on G1, on planning viscosity); ethylene glycol is toxic in the cabin; HFE-7200 is no longer made.", _s5),
    ("Temperatures: the habitat supplies 4 degC, as the ISS low-temperature loop does; with a 4 K approach the half loop supplies 8 degC, leaving 5 K to the 13 degC supply air. The LED cold plates stay at 19 degC or warmer through a jet with a self-acting valve; its nozzle takes 16% of the flow and 0.05 to 0.13 kW a room (D-427, E-564).", _s5),
    ("HX-CW-Gn is sized for 1.2 times the half-loop peak. The habitat loop must carry about " + f"{R195['hab_total_kW']:.0f}" + " kW at peak from G1 to G4 with every light on, about " + f"{R195['hab_total_flow_kg_s']:.1f}" + " kg/s at a 6 K rise (interface D-100).", _s5),
    ("Cold soak: no liquid tested is burst-safe down to the dead-module sinks (Mars -100 degC, Moon -170 degC; E-068); standard glycol tables list burst protection to -51 degC, and the strongest maker claim found is below -73 degC (corrected), both short of the sinks. Water bursts at 0 degC. So protection with no power must come from draining or keeping the half loops warm, not from the liquid (HOLD 51 on D-320).", _s5),
    ("Freeze protection with no power (E-196, Detail A): when the water nears freezing, FPV-CW-Gn-A1 opens at the loop low point and FPV-CW-Gn-A2 admits nitrogen from CYL-N2-Gn-A through PCV-CW-Gn-A, pushing the water into TK-DB-Gn-A (filled at most two thirds). Gravity alone takes up to about 158 min to empty a loop on Mars, against a 25 min limit; with the push, 12 min or less. On the Moon gravity alone would do (up to about 359 min against a 371 min limit). Refilling and venting the loop afterwards is a repair task.", _s6),
    ("Nitrogen vent (DR-92): each drain tank is open, so the pushing nitrogen leaves through VO-DB-Gn-A into the room while its fans are off. The whole room stays within NASA limits, but near the outlet the gas is close to pure nitrogen, so the outlet lies under the floor, 2.5 m to the side of the middle and 2 m from the lane, at least 1.7 m from any work or walk position (E-243, D-430; until E-569 it was put at the air inlet of the cooler, where people walk past). After a room power loss or drain-down, crew enter with a portable O2 monitor, do not work at the drain tanks alone, and restore ventilation first; tank and outlet are labelled.", ["E-243", "E-242", "DR-92"]),
    ("Pump speed (DR-80, E-202): P-CW-Gn-A and P-CW-Gn-B run on variable speed; CTL-Gn sets their speed to follow the room heat load, so they slow as the lights dim; on loss of CTL-Gn, DFR-Gn runs them at fixed speed (SF-24).", ["E-202"]),
    ("Interface IR-11: the habitat-side water in each HX-CW-Gn must be protected from freezing by the habitat (by others).", _s6),
    ("Planning values: viscosity, component pressure drop, pipe length, pump efficiency, exchanger coefficient, approach and temperature rise, drain head and bore, push pressure. The eight pumps add about " + f"{2 * sum(R195['fluids']['W']['by_module'][g]['pump_kW'] for g in G):.1f}" + " kW at peak.", _s5 + _s6)], w=10.6, size=6.3)
resolved_new(sh, "Per-room light, air, water and feeder tables after wheat moves to G4 (E-482)", "(E-485, DR-199): refitted plan on 15 sheets"); sh.t(11.75, 10.47, "per-room figures: refitted crop plan (E-482, E-485)", size=6, role="ref", va="center", src=["E-485"])
save(sh, "D-321_Module_coolant_loop_sizing", keypos=(0.45, 1.15), keycols=3, keycolw=3.4)
