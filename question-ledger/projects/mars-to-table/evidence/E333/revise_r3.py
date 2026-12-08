"""E-333 R3: applies the confirming blind look (verdicts_E333c_sonnet.json) to holds_E333_r2.json.
Every point was checked against the record before it was applied (reconcile_E333_r3.json).
holds_E333.json (frozen) and holds_E333_r2.json stay as they are."""
import json, hashlib

R = json.load(open("holds_E333_r2.json"))
calc = json.load(open("reconcile_E333.json"))["calc_164"]

# ---- HOLD 164 arithmetic, corrected: chiller power from D-202's 100.6 kW row, not "about 101" ----
duty_EH, ch_EH, site_EH, d_kw = 275.5, 100.6, 388.6, calc["d_kw"]
lo, hi = calc["duty"]
chp = (round(ch_EH * lo / duty_EH, 1), round(ch_EH * hi / duty_EH, 1))          # 106.3, 108.2
site = (round(site_EH + d_kw + chp[0] - ch_EH, 0), round(site_EH + d_kw + chp[1] - ch_EH, 0))
calc_r3 = dict(calc, chiller_power=chp, site=site, chiller_power_basis="D-202 row 'Chillers, design day' 100.6 kW (E-138), constant efficiency")

b = R["162"]
b["P3"] = ("No decided range. 0.80 m is a planning value, not an established floor: it is the IDSS passage E-139 "
           "checked for HT-SP-01 only (trays and crew pass, a 0.6 by 0.9 m cart does not), and the 800 mm in DR-72. "
           "Records already assume three different things: 800 mm hatches carts cannot pass (DR-72), a 1.2 m clear "
           "hatch passage (E-181 [CL], behind DR-70's cabinet layout) and a 0.6 by 0.9 m cart through the entry with "
           "2.1 m headroom (E-116 [CL], behind DR-43). The Earth chamber hatch is 1.0 m (E-098), for comparison only.")
b["P5"] = "OI-432 (new); related OI-113 (hatch and penetration detail sheet, open) and OI-431 (asked for this hold)."
b["P6"] = ("D-400 hatch symbols and section; D-700 egress (three hatch passages in each time); D-415 carry routes and "
           "hatch times; the walkthrough's hatch objects (to do: tag each as a placeholder naming HOLD 162, then the "
           "decided size). If the size differs from what each assumed: DR-72 (hand carry, no carts), DR-70 and E-182 "
           "(panel cabinets beside the hatch, including PNL-C1 at the C1 hatch end), DR-43 (cart route).")
b["P7"] = ("HOLD bubble on D-400 beside HT-Gn-01 (typical). To do: in the walkthrough, tag each hatch size as a "
           "placeholder naming HOLD 162.")
b["P8"] = ("Records that rest on a module hatch size no record decides: DR-72 (800 mm), E-181/DR-70 and E-182 "
           "(1.2 m clear passage), E-116/DR-43 (cart and 2.1 m headroom), D-415 hatch times and D-700's hatch "
           "passages. Rule [CL]: each is rechecked when the size is decided. Anything new states the open range.")

c = R["163"]
c["P3"] = ("No range on record: 'about 20 m' has no source (E-332 F2). Only bound: REQ-026 caps the farthest "
           "working point at 330 m walking from the shelter door with at most 4 hatches, and the connector counts "
           "toward it. For comparison only, the second connector is about 48 m (DR-15, HOLD 64).")
c["P6"] = ("D-400 plan label; D-610 interface rows; D-700 egress table (every fire-case row) and the 'longest 24.0 min' "
           "note. Shelter location is HOLD 73 (by others), the other end of the same walk.")
c["P8"] = ("D-700's egress formula adds a flat 20 m to every path (D-700 note 1). The note does not say the 20 m is "
           "this connector; it is taken here to be [CL], since it matches the unsourced 'about 20 m'. On that reading "
           "the egress times and the 'within limits' result against REQ-026 (16 min target, 30 min limit; longest "
           "24.0 min) rest on it, and carry the connector length as unknown until set. Routes through HT-SP-04 use "
           "the same flat 20 m although the second connector is about 48 m: that share is HOLD 64's, not this hold's.")

d = R["164"]
d["P2"] = (f"D-202 (272.7 kW connected) and D-409 (duty {duty_EH} kW, three 137.8 kW chillers) are on the load before "
           f"DR-87. Two chillers carry 275.6 kW against {duty_EH} kW, a 0.1 kW margin, so any increase above 0.1 kW "
           "removes the spare chiller: on the range below, two of three no longer carry the duty.")
d["P3"] = (f"Duty {lo} to {hi} kW [CL]: low end adds E-213's +{d_kw} kW design power to E-138's {duty_EH} kW; high end "
           f"scales the duty by E-213's +7.5% crop light. Each of three chillers would need {calc['each_needed'][0]} to "
           f"{calc['each_needed'][1]} kW for two to carry it (or a fourth chiller). Connected food-system load about "
           f"{calc['connected_new']} kW (272.7 + {d_kw}); E-213's 283.4 kW is the steady design figure, the counterpart "
           f"of D-202's 267.8 kW row. First scaling, not E-138's full rerun: chiller power about {chp[0]} to {chp[1]} kW "
           f"(D-202's 100.6 kW at the same efficiency, which assumes HOLD 119's selection and HOLD 120's 10 degC coolant "
           f"unchanged) and site load about {int(site[0])} to {int(site[1])} kW against {site_EH} kW.")
d["P4"] = ("Claude reruns E-138's method on the P10 loads (E-213, DR-87); Christopher decides chiller count and "
           "service size; chiller makers for the selection (HOLD 119).")
d["P6"] = ("D-202 load table and service size, including the energy per year and solar-to-match rows, which derive "
           "from the 267.8 kW row (solar sizing itself is HOLD 83); D-409 chiller table, site load and note; possibly "
           "HOLD 119's selection. HOLD 84 (standby generator) carries the survival loads only, which do not grow with "
           "the crop plan [CL]; confirm when re-sized.")
d["P8"] = (f"Any Earth twin site load, chiller power, service size, energy or solar figure taken from D-202 or D-409 "
           f"carries these ranges until re-sized: duty {lo} to {hi} kW, site load about {int(site[0])} to {int(site[1])} kW.")

json.dump(R, open("holds_E333_r3.json", "w"), indent=1, ensure_ascii=False)
rec = {"calc_164_r3": calc_r3, "points": [
 ["C-1", "decoy: P8 false (DR-72, E-181, E-116 assume sizes)", "planted error", "caught: reject (R2 confirm pass)"],
 ["C-2", "0.80 m is HT-SP-01's IDSS figure, not a module floor", "E-139 / OI-226 scope", "verified; P3 reworded as planning value"],
 ["C-2", "walkthrough claims untraceable in the folder", "walkthrough data not given to reviewer", "accepted; marked to do"],
 ["C-2", "P8 'reopened' is a proposed rule", "-", "accepted; marked rule [CL]"],
 ["C-2", "E-182/HOLD 144, D-415 hatch times, D-700 hatch passages, OI-113, OI-431 missing", "register 144 RESOLVED (E-182) at C1 hatch end; D-700 note 'three hatch passages'", "verified; added"],
 ["C-3", "D-700 note does not say the 20 m is the connector", "D-700 note text", "verified; P8 states the reading as [CL]"],
 ["C-3", "REQ-026 330 m / 4 hatches", "catalog REQ-026", "verified; added to P3"],
 ["C-3", "HOLD 73 and HOLD 64's share", "register 73, 64", "verified; added"],
 ["C-4", "chiller power 107 to 109 does not recompute; 106.3 to 108.2", "D-202 row 100.6 kW; my script used 'about 101'", "verified (my error); corrected"],
 ["C-4", "'any increase' should be 'above 0.1 kW'", "275.6 vs 275.5", "verified; reworded"],
 ["C-4", "E-216 is the Moon and Mars load-shed run", "catalog E-216", "verified; removed from P4"],
 ["C-4", "HOLD 84, D-202 energy and solar rows, HOLD 120 assumption", "D-202 rows; register 84, 120", "verified; added"],
 ["C-4", "no hold number given", "candidate format", "noted: numbers are 162 to 164 in the register (blind copy withheld them)"]]}
json.dump(rec, open("reconcile_E333_r3.json", "w"), indent=1, ensure_ascii=False)
for f in ("holds_E333_r3.json", "reconcile_E333_r3.json", "revise_r3.py"):
    print(f, hashlib.sha256(open(f, "rb").read()).hexdigest()[:12])
print(calc_r3)
