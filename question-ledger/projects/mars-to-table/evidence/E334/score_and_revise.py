"""E-334 scoring (rules C1 to C3, prereg_E334.md) and R4 texts for E-335.
Every reviewer point was checked against the record by Claude before scoring; see 'checks'."""
import json, hashlib
from decimal import Decimal, ROUND_HALF_UP
def r1(x): return float(Decimal(str(round(x, 6))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))

H = json.load(open("holds_E334.json"))
results = {
 "experiment": "E-334", "date": "2026-12-08",
 "C1_sensitivity": "pass: both reviewers rejected K-2 (planted 'REQ-026 caps the connector at 30 m')",
 "holds": {
  "162": {"C2": "pass", "checks": [
     "walkthrough 'modelling choices' untraceable to reviewers: traced by Claude, E333/provenance_ei.py tags S02, S03, S07 hatches HATCH162",
     "P4 'after the trial (HOLD 125)': not false (decider is Christopher); reworded as disclosed C3 edit",
     "'HOLD 162 assumed before assigned': not false (register numbering withheld from the blind copy)"],
     "C3_added": ["D-400 note 10 seal-break assist and equalization valve (E-084 R5)", "E-149 D-415 hatch times and escape columns", "E-068 and E-049 egress records", "HOLD 113 and HOLD 75 named as different hatches or layout questions", "covers Moon and Mars alike (one set of tags)", "hatch count per route is also a planning value (D-700 three passages, REQ-026 at most 4)"]},
  "163": {"C2": "FAIL", "checks": [
     "'second connector about 48 m (DR-15, HOLD 64)': DR-15 text gives no length (verified in decisions.json); the 48 m appears only on D-400 and D-700 labels citing DR-15. Verified untraceable citation.",
     "'Routes through HT-SP-04 use the same flat 20 m': supported by D-700 note 1 (every path); kept"]},
  "164": {"C2": "FAIL", "checks": [
     "site load high end 412 kW mixes bases: duty rises 20.7 kW at the high end but only 15.6 kW of load was added; consistent value 416.9 kW. Verified arithmetic error (Claude's).",
     "'0.1 kW margin': on printed values 2 x 137.8 - 275.5 = 0.1; reworded to say the printed margin is 0.1 kW, about zero",
     "+7.5% high end is a [CL] pessimistic guess, not a ceiling: text already said how it was built; reworded"]}},
 "side_findings": ["D-400 and D-700 print the second connector as 'about 48 m (DR-15)'; DR-15 gives no length: same defect as the 20 m (new OI)"],
 "verdict": "HOLD 162 passes and may be drawn. HOLD 163 and HOLD 164 fail C2; corrected texts go to E-335 under the same rule. Rev EI is not published until E-335 is scored."}
json.dump(results, open("results_E334.json", "w"), indent=1, ensure_ascii=False)

R = json.loads(json.dumps(H))
b = R["162"]
b["P1"] = b["P1"] + " Applies to the Moon and Mars sets alike (one set of tags). Not the dust lock hatches (HOLD 113) or the spine penetration layout (HOLD 75)."
b["P4"] = ("Christopher, with the timed tray carry and hatch trial (HOLD 125), which times passages for a given size and "
           "so informs but cannot set it; HT-SP-04 with the habitat partner if the second connector is theirs (HOLD 64).")
b["P8"] = ("Records that rest on a module hatch size no record decides: DR-72 (800 mm), E-181/DR-70 and E-182 (1.2 m "
           "clear passage), E-116/DR-43 (cart and 2.1 m headroom), D-400 note 10 (seal-break assist and equalization "
           "valve, E-084 R5), D-415 hatch times and escape columns (E-149), D-700's hatch passages (E-068, E-049). The "
           "hatch count per route is also a planning value (D-700 uses three passages; REQ-026 allows at most 4). "
           "Rule [CL]: each is rechecked when the size is decided. Anything new states the open range.")

c = R["163"]
c["P3"] = ("No range on record: 'about 20 m' has no source (E-332 F2). Only bound: REQ-026 caps the farthest working "
           "point at 330 m walking from the shelter door with at most 4 hatches, and the connector counts toward it. "
           "For comparison only, D-400 and D-700 print the second connector as about 48 m citing DR-15, whose text "
           "gives no length (side finding, E-334); that length is HOLD 64's.")
c["P6"] = ("D-400 plan label; D-610 interface rows; D-700 egress-time table and fire-case rows and the 'longest 24.0 "
           "min' note; D-415 escape columns (E-149). Shelter location is HOLD 73 (by others), the other end of the walk.")
c["P8"] = ("D-700's egress formula adds a flat 20 m to every path (D-700 note 1). The note does not say the 20 m is "
           "this connector; it is taken here to be [CL], since it matches the unsourced 'about 20 m'. On that reading "
           "the D-700 egress times, D-415's escape columns (E-149) and the REQ-026 checks (E-068, E-049: 16 min "
           "target, 30 min limit, longest 24.0 min; 330 m walk) rest on it and carry the connector length as unknown "
           "until set. Routes through HT-SP-04 use the same flat 20 m; the second connector's length is HOLD 64's.")

# HOLD 164: one basis for both ends. Every added kW of food-system load becomes heat to reject.
duty0, ch0, site0, conn0, chiller_each = 275.5, 100.6, 388.6, 272.7, 137.8
rises = {"low": 283.4 - 267.8, "high": round(duty0 * 0.075, 1)}   # E-213 design power; [CL] crop-light share
calc = {}
for k, dq in rises.items():
    duty = duty0 + dq; chp = ch0 * duty / duty0
    calc[k] = dict(rise=round(dq, 1), duty=round(duty, 1), chiller_power=round(chp, 1), condenser_heat=round(duty + chp, 1),
                   connected=round(conn0 + dq, 1), site=round(site0 + dq + chp - ch0, 1), per_chiller_two_of_three=r1(r1(duty) / 2))
L, Hh = calc["low"], calc["high"]
d = R["164"]
d["P2"] = (f"D-202 ({conn0} kW connected) and D-409 (duty {duty0} kW, three {chiller_each} kW chillers) are on the load "
           f"before DR-87. On the printed values two chillers carry {round(2 * chiller_each, 1)} kW against {duty0} kW, a "
           "0.1 kW margin, about zero: any rise removes the spare chiller, and on the range below two of three no "
           "longer carry the duty.")
d["P3"] = (f"One basis [CL]: every added kW of food-system load becomes heat to reject. Rise {L['rise']} to {Hh['rise']} kW: "
           f"the low end is E-213's design power rise for DR-87 (283.4 - 267.8); the high end is a pessimistic guess, "
           f"E-138's duty times E-213's +7.5% crop light, not a ceiling. Duty {L['duty']} to {Hh['duty']} kW; each of three "
           f"chillers {L['per_chiller_two_of_three']} to {Hh['per_chiller_two_of_three']} kW for two to carry it (or a fourth "
           f"chiller). Connected food-system load {L['connected']} to {Hh['connected']} kW; E-213's 283.4 kW is the steady "
           f"design figure, the counterpart of D-202's 267.8 kW row. First scaling, not E-138's full rerun: chiller power "
           f"{L['chiller_power']} to {Hh['chiller_power']} kW (D-202's 100.6 kW at the same efficiency, assuming HOLD 119's "
           f"selection and HOLD 120's 10 degC coolant unchanged), condenser heat {L['condenser_heat']} to "
           f"{Hh['condenser_heat']} kW against 376.1 kW, and site load {L['site']} to {Hh['site']} kW against {site0} kW, "
           "with harvest and fan loads unchanged.")
d["P6"] = ("D-202 load table, notes and service size, including the target, energy per year and solar-to-match rows "
           "(they derive from the 267.8 kW row; E-094; solar sizing itself is HOLD 83); D-409 chiller table, condenser "
           "heat row, dry cooler bank DCB-E-01 and free-cooling changeover, site load and notes; D-402 building and "
           "cooling note; E-138 R2 and R4; possibly HOLD 119's selection (OI-243). HOLD 84 (standby generator) carries "
           "the survival loads only, which do not grow with the crop plan [CL]; confirm when re-sized.")
d["P8"] = (f"Any Earth twin site load, chiller power, condenser heat, service size, energy or solar figure taken from "
           f"D-202, D-409 or D-402 carries these ranges until re-sized: duty {L['duty']} to {Hh['duty']} kW, site load "
           f"{L['site']} to {Hh['site']} kW.")
R.pop("162")   # passed E-334; only 163 and 164 go to E-335
json.dump(R, open("../E335/holds_E335.json", "w"), indent=1, ensure_ascii=False)
json.dump({"162": b}, open("hold_162_final.json", "w"), indent=1, ensure_ascii=False)
json.dump(calc, open("../E335/calc_164.json", "w"), indent=1)
for f in ("results_E334.json", "hold_162_final.json", "../E335/holds_E335.json", "../E335/calc_164.json", "score_and_revise.py"):
    print(f, hashlib.sha256(open(f, "rb").read()).hexdigest()[:12])
print(json.dumps(calc))
