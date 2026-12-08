"""E-333 post-review revision (R2). Applies both blind reviewers' agreed points to the
frozen candidates. holds_E333.json stays as frozen; output is holds_E333_r2.json plus
reconcile_E333.json (every reviewer point, how it was checked, verified or not, action).
Disclosed as a post-review change: the revised text gets a confirming blind look."""
import json, hashlib

H = json.load(open("holds_E333.json"))
R = json.loads(json.dumps(H))  # copy

# ---- HOLD 164 arithmetic, every number traceable --------------------------------
duty_EH = 275.5            # E-138 chiller duty (from E-094), printed on D-409
connected_EH = 272.7       # D-202 food system connected design load (pre-DR-87)
steady_EH = 267.8          # D-202 steady design row = E-213 O0 design power
steady_O1 = 283.4          # E-213 O1 design power (DR-87 chose O1)
light_pct = 0.075          # E-213 O1 crop light +7.5%
chiller_each = 137.8       # D-409, three chillers
site_EH = 388.6            # D-202/D-409 site load, design day (about 389 kW)
chillers_power_EH = 101.0  # D-202 note: chillers add about 101 kW

d_kw = steady_O1 - steady_EH                 # +15.6 kW design power (E-213, DR-87)
ratio = steady_O1 / steady_EH                # 1.058
duty_lo = round(duty_EH + d_kw, 1)           # every added kW becomes heat to reject
duty_hi = round(duty_EH * (1 + light_pct), 1)  # if heat tracks crop light (+7.5%)
conn_new = round(connected_EH + d_kw, 1)
two_of_three = round(2 * chiller_each, 1)
each_needed = (round(duty_lo / 2, 1), round(duty_hi / 2, 1))
ch_pow = (round(chillers_power_EH * duty_lo / duty_EH, 0), round(chillers_power_EH * duty_hi / duty_EH, 0))
site = (round(site_EH + d_kw + ch_pow[0] - chillers_power_EH, 0), round(site_EH + d_kw + ch_pow[1] - chillers_power_EH, 0))
calc = dict(d_kw=round(d_kw, 1), ratio=round(ratio, 4), duty=(duty_lo, duty_hi), connected_new=conn_new,
            two_of_three=two_of_three, each_needed=each_needed, chiller_power=ch_pow, site=site)

# ---- HOLD 162 --------------------------------------------------------------------
b = R["162"]
b["P1"] = ("Clear opening (m) of HT-G1-01 to HT-G4-01, HT-C1-01, HT-SP-02, HT-SP-03, HT-SP-04, the crossover "
           "hatches HT-XO-01A to HT-XO-03B and the Lookout hatch HT-LK-01 (DR-38; internal, no size printed). "
           "Not HT-SP-01, which is HOLD 93.")
b["P3"] = ("At least 0.80 m (IDSS passage: trays and crew pass, a 0.6 by 0.9 m cart does not; E-139). Upper end not "
           "established. Records already assume three different things: 800 mm hatches carts cannot pass (DR-72), "
           "a 1.2 m clear hatch passage (E-181 [CL], behind DR-70's cabinet layout) and a 0.6 by 0.9 m cart through "
           "the entry with 2.1 m headroom (E-116 [CL], behind DR-43). The Earth chamber hatch is 1.0 m (E-098), "
           "for comparison only.")
b["P6"] = b["P6"] + " If the size differs from what each assumed: DR-72 (hand carry, no carts), DR-70 (panel cabinets 1.2 m apart beside the hatch), DR-43 (cart route)."
b["P8"] = ("Three records rest on a module hatch size that no record decides: DR-72 (800 mm), E-181/DR-70 (1.2 m "
           "clear passage), E-116/DR-43 (cart and 2.1 m headroom). Each is reopened if the decided size differs. "
           "Anything new states the open range.")

# ---- HOLD 163 --------------------------------------------------------------------
c = R["163"]
c["P1"] = ("Length (m), route, pressure structure, owner and interface values (pressure, power, data, fluids) of "
           "the connector from HT-SP-01 to the habitat. The HT-SP-01 hatch size is HOLD 93, not this hold.")
c["P8"] = ("D-700's egress formula adds a flat 20 m to every path (D-700 note 1), so its egress times and the "
           "'within limits' result against REQ-026 (16 min nominal, 30 min conservative; longest 24.0 min) rest "
           "on the unsourced 20 m. They carry the connector length as unknown until it is set.")

# ---- HOLD 164 --------------------------------------------------------------------
d = R["164"]
d["P1"] = ("Food-system design load (kW), chiller duty (kW), chiller size and count so that two of three (or the "
           "chosen n-1) still carry the duty, and site service (kW) for the Earth twin. Solar sizes are HOLD 83, "
           "not this hold.")
d["P2"] = (f"D-202 ({connected_EH} kW connected) and D-409 (duty {duty_EH} kW, three {chiller_each} kW chillers) are on "
           f"the load before DR-87. Two chillers carry {two_of_three} kW against {duty_EH} kW now, so any increase "
           "removes the spare chiller outright: on the range below, two of three no longer carry the duty.")
d["P3"] = (f"Duty {duty_lo} to {duty_hi} kW [CL]: low end adds E-213's +{calc['d_kw']} kW design power to E-138's "
           f"{duty_EH} kW; high end scales the duty by E-213's +7.5% crop light. Each of three chillers would need "
           f"{each_needed[0]} to {each_needed[1]} kW for two to carry it (or a fourth chiller). Connected food-system "
           f"load about {conn_new} kW ({connected_EH} + {calc['d_kw']}); E-213's {steady_O1} kW is the steady design "
           f"figure, the counterpart of D-202's {steady_EH} kW row. Chiller power about {int(ch_pow[0])} to "
           f"{int(ch_pow[1])} kW and site load about {int(site[0])} to {int(site[1])} kW against {site_EH} kW, "
           "scaled with the duty [CL].")
d["P4"] = ("Claude reruns E-138's method on the P10 loads (E-213, E-216); Christopher decides chiller count and "
           "service size; chiller makers for the selection (HOLD 119).")
d["P5"] = "OI-433 (new), a child of OI-262 (DR-87's follow-on work, whose list does not name the Earth twin cooling)."
d["P8"] = (f"Any Earth twin site load, chiller power, service size or energy figure taken from D-202 or D-409 "
           f"carries these ranges until re-sized: duty {duty_lo} to {duty_hi} kW, site load about {int(site[0])} to "
           f"{int(site[1])} kW.")

json.dump(R, open("holds_E333_r2.json", "w"), indent=1, ensure_ascii=False)

REC = {
 "calc_164": calc,
 "points": [
  # source, label, point, check, verdict, action
  ["both", "H-A", "Decoy duplicates HOLD 119 (OI-243)", "register 119 = chiller selection", "verified", "decoy rejected by both: R2 pass"],
  ["opus", "H-A", "OI-243 text numbers its holds one lower than the register (115,117,118,119 vs 116,118,119,120)", "catalog OI-243 vs E333_holds_rev_EH.json", "verified", "side finding: correct OI-243 text by strike-through"],
  ["sonnet", "H-B", "DR-72 assumes 800 mm module hatches", "decisions.json DR-72 text: 'carts cannot pass the 800 mm hatches'", "verified", "P3, P6, P8 name DR-72"],
  ["opus", "H-B", "E-181 assumed a 1.2 m hatch passage", "E-181 disclosures: '1.2 m clear hatch passage ... my assumptions [CL]'", "verified", "P3, P6, P8 name E-181/DR-70"],
  ["opus", "H-B", "E-116 assumed cart size and headroom", "catalog E-116 assumptions: 0.6 x 0.9 m cart, 2.1 m entry headroom [CL]", "verified", "P3, P6, P8 name E-116/DR-43"],
  ["sonnet", "H-B", "Say why HT-LK-01 is left out", "draw_ei.py: HT-LK-01 internal pressure hatch, no size", "verified (omission)", "HT-LK-01 added to P1"],
  ["sonnet", "H-B", "Confirm HOLD number", "register ends 161; NEWH 162", "verified", "162"],
  ["opus", "H-B", "0.80 to 1.0 m range omits 1.2 m", "as above", "verified", "P3 now 'at least 0.80 m, upper end not established' (amendment 2) plus the three assumptions"],
  ["both", "H-C", "D-700 adds a flat 20 m to every egress path; P8 false", "manifest_D-700 note: '... x 1.3 + 20 m'; REQ-026 limits 16/30 min", "verified", "P8 rewritten"],
  ["both", "H-C", "Drop hatch from P1 (HOLD 93)", "HOLD 93 = HT-SP-01", "verified", "P1 rewritten"],
  ["opus", "H-C", "E-332 F2 untraceable", "E-332.html findings table lists F2 (D-400 connector 'about 20 m': no source, no HOLD; status known)", "refuted", "citation kept"],
  ["opus", "H-D", "Two chillers 275.6 vs 275.5 kW: spare lost outright, not 'may be'", "D-409: 3 x 137.8 kW; duty 275.5 kW", "verified", "P2 rewritten"],
  ["opus", "H-D", "Solar already held by HOLD 83", "register 83", "accepted", "solar removed from P1"],
  ["both", "H-D", "286 kW lower bound not traceable", "recomputed", "verified", "P3 range now derived in calc_164"],
  ["opus", "H-D", "283.4 kW scales the 267.8 steady row, not 272.7 connected", "E-213 O0 design power 267.8 = D-202 steady design row", "verified", "P3 states which row; connected recomputed"],
  ["both", "H-D", "P3 and P8 need site, chiller power and service ranges", "-", "accepted", "added, marked [CL]"],
  ["sonnet", "H-D", "P4 should name Christopher as decider", "-", "accepted", "P4 rewritten"],
  ["opus", "H-D", "Consider OI-262 instead of a new OI", "DR-87: follow-on work OI-262 lists area, menu, load-shed, interface; not Earth cooling", "partly accepted [CL]", "new OI-433 kept, linked as child of OI-262"]
 ]
}
json.dump(REC, open("reconcile_E333.json", "w"), indent=1, ensure_ascii=False)
for f in ("holds_E333_r2.json", "reconcile_E333.json", "revise_r2.py"):
    print(f, hashlib.sha256(open(f, "rb").read()).hexdigest()[:12])
print(json.dumps(calc))
