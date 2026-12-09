"""E-329: tag every drawn size in the structures scenes with its provenance (prereg_E329.md).
Usage: python3 provenance.py <data_dir>   (rewrites structures_{mars,earth,moon}.json and .js in place, adds schema and holds)
Tags: source (printed in the record or a named record), derived (formula of printed values, re-checked),
assumption (Claude's choice so the object can be seen [CL]), placeholder (stands for something undecided or a partner's).
"""
import json, sys, re, math

SCHEMA = "structures/2"
SIZE_KEYS = ("d", "w", "h", "l", "len", "d_in", "d_out", "depth", "cyl", "head")
SYMBOLS = {"marker", "psv", "route"}          # drawn as symbols; no size
S = lambda ref=None: ("source", ref)
def A(why): return ("assumption", why + " [CL]")
def PH(why): return ("placeholder", why)
def DV(expr, why): return ("derived", expr, why)

HATCH = A("hatch size not printed; drawn this size so it can be seen")   # E-329, kept where no hold sizes the hatch (Earth crew lock T08)
# ~~HATCH162 = PH("hatch clear opening undecided (HOLD 162: at least 0.80 m, upper end not established; E-139); drawn this size so it can be seen")   # E-333~~ superseded by E-334
HATCH162 = PH("hatch clear opening undecided (HOLD 162: no decided range; 0.80 m is a planning value from E-139 and DR-72, not a floor; E-181 assumed 1.2 m); drawn this size so it can be seen")   # E-334
HATCH93 = PH("habitat hatch size undecided (HOLD 93: IDSS passage or larger, partner's choice; E-139); drawn this size so it can be seen")   # E-333
HATCH113 = PH("dust lock hatch sizes undecided (HOLD 113); drawn this size so it can be seen")   # E-333
NAME_RULES = {("mars", "HT-SP-01"): {"d": HATCH93}}   # E-333: per-object override where one record holds hatches under different holds
RULES = {
 "mars": {
  ("S01", "cyl"): {"d": S(), "len": S()},
  ("S02", "head"): {"d": S("S01"), "depth": S()},
  ("S02", "hatch"): {"d": HATCH162}, ("S03", "hatch"): {"d": HATCH162}, ("S07", "hatch"): {"d": HATCH162},
  ("S04", "vessel"): {"d": S(), "len": S(), "head": S(), "cyl": DV("16.52 - 2 * 1.93", "overall minus two heads (S04)")},
  ("S05", "vessel"): {"d": S(), "len": S(), "head": S(), "cyl": DV("17.52 - 2 * 1.93", "overall minus two heads (S05)")},
  ("S06", "placement"): {"w": S("S05"), "l": S("S05")},
  ("S08", "cyl"): {"d": A("crossover tunnel size not printed"), "len": A("the printed 1.0 m vessel gap plus 0.3 m into each shell")},
  ("S09", "box"): {"w": A("room drawn about this size on the D-400 plan; not dimensioned"), "l": A("room drawn about this size on the D-400 plan; not dimensioned"), "h": A("room height not printed")},
  ("S10", "floor"): {"w": S(), "l": S("S05")},
  ("S11", "rack"): {"w": S(), "l": S(), "h": A("rack height not printed")},
  ("S11", "rack_tier"): {"w": S(), "l": S(), "h": DV("4.47 - 2.70", "upper tier 2.70 to 4.47 m above the floor (DR-46)")},
  ("S13", "cyl"): {"d": A("connector size not printed; drawn at the spine's diameter"), "len": S()},
  ("S15", "partner"): {"w": PH("habitat by others; size not defined"), "h": PH("habitat by others; size not defined"), "l": PH("habitat by others; size not defined")},
  ("S17", "outline"): {"w": PH("cover extent not printed; outline drawn round the vessels"), "l": PH("cover extent not printed; outline drawn round the vessels")},
  ("S18", "reactor"): {"d": A("unit size not printed; drawn so it can be seen"), "h": A("unit size not printed; drawn so it can be seen")},
  ("S19", "pad"): {"d": A("pad size not printed")},
  ("S20", "panel"): {"w": DV("math.sqrt(250)", "printed area about 250 m2, drawn as a square (shape assumed)"), "l": DV("math.sqrt(250)", "printed area about 250 m2, drawn as a square (shape assumed)")},
  ("S21", "partnerflat"): {"w": DV("math.sqrt(1480)", "top of the printed 817 to 1,480 m2, drawn as a square (shape assumed)"), "l": DV("math.sqrt(1480)", "top of the printed 817 to 1,480 m2, drawn as a square (shape assumed)")},
  ("S22", "box"): {"w": A("intake size not printed"), "h": A("intake size not printed"), "l": A("intake size not printed")},
  ("S23", "partnerflat"): {"w": PH("ice extent not defined"), "l": PH("ice extent not defined")},
 },
 "earth": {
  ("T01", "outlinebox"): {"w": PH("building size not printed (HOLD 87)"), "h": PH("building size not printed (HOLD 87)"), "l": PH("building size not printed (HOLD 87)")},
  ("T02", "vessel"): {"d": S(), "len": S(), "head": S("S05"), "cyl": None},   # cyl filled per object below
  ("T03", "chamber"): {"d_in": S(), "d_out": S(), "len": S()},
  ("T03", "ring"): {"d": S()},
  ("T04", "endoutline"): {"d": S("T03")},
  ("T05", "liner"): {"d": S(), "len": A("drawn 0.2 m inside each chamber end")},
  ("T05", "floor"): {"w": S(), "l": A("drawn 0.3 m inside each chamber end")},
  ("T05", "rack"): {"w": S("S11"), "l": S("S11"), "h": A("rack height not printed")},
  ("T05", "rack_tier"): {"w": S("S11"), "l": S("S11"), "h": DV("4.47 - 2.70", "upper tier 2.70 to 4.47 m above the floor (DR-46)")},
  ("T06", "box"): {"w": A("saddle size not printed"), "h": A("axis height above ground not printed"), "l": A("saddle size not printed")},
  ("T07", "hatch"): {"d": S()}, ("T07", "viewport"): {"d": S()},
  ("T08", "box"): {"w": A("lock shape not printed; a 2 m cube is about the printed 7.9 m3"), "h": A("lock shape not printed; a 2 m cube is about the printed 7.9 m3"), "l": A("lock shape not printed; a 2 m cube is about the printed 7.9 m3")},
  ("T08", "hatch"): {"d": HATCH},
  ("T09", "box"): {"w": A("pump size not printed"), "h": A("pump size not printed"), "l": A("pump size not printed")},
  ("T11", "box"): {"w": PH("chiller size not printed; selection (HOLD 119) undecided; duty re-sized for the bigger crop plan (E-339: 291.2 kW, three units of 145.6 kW)"), "h": PH("chiller size not printed; selection (HOLD 119) undecided; duty re-sized for the bigger crop plan (E-339: 291.2 kW, three units of 145.6 kW)"), "l": PH("chiller size not printed; selection (HOLD 119) undecided; duty re-sized for the bigger crop plan (E-339: 291.2 kW, three units of 145.6 kW)")},   # E-333
  ("T12", "box"): {"w": A("dry cooler size not printed"), "h": A("dry cooler size not printed"), "l": A("dry cooler size not printed")},
 },
 "moon": {
  ("M01", "cyl"): {"d": S(), "len": S()},
  ("M01", "head"): {"d": S(), "depth": S("S02")},
  ("M01", "vessel"): {"d": S(), "len": S(), "head": S("S05"), "cyl": None},
  ("M02", "outline"): {"w": PH("cover extent not printed; outline drawn round the vessels"), "l": PH("cover extent not printed; outline drawn round the vessels")},
  ("M03", "box"): {"w": A("room drawn about this size on the D-400 plan; not dimensioned"), "l": A("room drawn about this size on the D-400 plan; not dimensioned"), "h": A("room height not printed")},
  ("M04", "reactor"): {"d": A("unit size not printed; drawn so it can be seen"), "h": A("unit size not printed; drawn so it can be seen")},
  ("M05", "pad"): {"d": A("pad size not printed")},
  ("M06", "panel"): {"w": DV("math.sqrt(144)", "top of the printed 140 to 144 m2, drawn as a square (shape assumed)"), "l": DV("math.sqrt(144)", "top of the printed 140 to 144 m2, drawn as a square (shape assumed)")},
  ("M08", "cyl"): {"d": S(), "len": S()}, ("M08", "hatch"): {"d": HATCH113},
  ("M10", "partner"): {"w": PH("habitat by others; size not defined"), "h": PH("habitat by others; size not defined"), "l": PH("habitat by others; size not defined")},
 },
}
STATUS = {"earth": "Design, from drawings D-402, D-407, D-408 and D-409 Rev EL (chamber 13.7 m, E-331; loads and cooling re-sized for the bigger crop plan, E-339).",
          "mars": "Design, from drawings D-400 and D-403 Rev EL (records taken from Rev EG; D-400 changed since only by holds 162 and 163 and its cost table, which the scene does not draw, E-333; cylinders from D / 4 heads, E-338).",
          "moon": "Design, from drawings D-401 and D-406 Rev EL (base as D-400; records taken from Rev EG; these sheets changed only their revision letter since, E-331, E-333, E-337)."}
REACTOR = (8.0, 8.0)   # moved out of the page code into the data

def tag(site, o):
    if o["kind"] in SYMBOLS: o["symbol"] = True; return
    if o["kind"] == "reactor": o.setdefault("d", REACTOR[0]); o.setdefault("h", REACTOR[1])
    key = (o["rec"], "rack_tier" if o.get("tier") else o["kind"])
    rule = NAME_RULES.get((site, o["name"])) or RULES[site].get(key)
    if rule is None: raise SystemExit(f"{site}: no provenance rule for {key}")
    if o.get("kind") == "vessel" and "head" in o and "len" in o:   # E-338 (OI-431 F3): head from D / 4, as the drawing generator does
        o["head"] = round(o["d"] / 4, 4); o["cyl"] = round(o["len"] - 2 * o["head"], 4)
    geo = {}
    for k in SIZE_KEYS:
        if k not in o: continue
        r = rule.get(k, "MISSING")
        if r == "MISSING": raise SystemExit(f"{site} {o['name']}: size {k} has no rule")
        if r is None and k == "cyl":   # vessels whose overall length varies by room
            r = DV(f"{o['len']} - 2 * {o['head']}", "overall minus two heads")
        if o.get("kind") == "vessel" and k == "head": r = DV(f"{o['d']} / 4", "2:1 head depth D / 4, as the drawing generator uses (printed rounded, 1.93 for 1.925)")   # E-338
        if o.get("kind") == "vessel" and k == "cyl": r = DV(f"{o['len']} - 2 * {o['d']} / 4", "overall minus two 2:1 heads of depth D / 4")   # E-338
        if r[0] == "source":
            ref = r[1] or o["rec"]
            if o["rec"] == "S06" and o["name"].startswith("C1") and ref == "S05": ref = "S04"   # the commons' own record
            geo[k] = {"v": o[k], "tag": "source", "ref": ref}
        elif r[0] == "derived": geo[k] = {"v": o[k], "tag": "derived", "expr": r[1], "why": r[2]}
        else: geo[k] = {"v": o[k], "tag": r[0], "why": r[1]}
    o["geo"] = geo

def holds(scene):
    hs = {}
    for rid, r in scene["records"].items():
        for h in re.findall(r"HOLD (\d+)", r["stated"] + " " + r["printed"]):
            hs.setdefault(int(h), set()).add(rid)
    for o in scene["objects"]:   # E-333: holds named by placeholder tags count too, so the list matches what the objects cite
        for g in (o.get("geo") or {}).values():
            if g.get("tag") == "placeholder":
                for h in re.findall(r"HOLD (\d+)", g.get("why", "")): hs.setdefault(int(h), set()).add(o["rec"])
    return [{"hold": f"HOLD {h}", "records": sorted(v)} for h, v in sorted(hs.items())]

if __name__ == "__main__":
    D = sys.argv[1]
    for site in ("mars", "earth", "moon"):
        p = f"{D}/structures_{site}.json"; sc = json.load(open(p))
        for o in sc["objects"]: tag(site, o)
        if site == "earth":   # E-339: chillers re-sized for the bigger crop plan (D-409 Rev EL prints 145.6 kW each)
            r = sc["records"]["T11"]; r["stated"] = r["stated"].replace("137.8 kW of cooling each", "145.6 kW of cooling each (Rev EL, E-339; was 137.8)")
            for o in sc["objects"]:
                if o.get("rec") == "T11" and "137.8 kW" in o["name"]: o["name"] = o["name"].replace("137.8 kW", "145.6 kW")
        sc["schema"] = SCHEMA; sc["holds"] = holds(sc)
        if site in STATUS: sc["status"] = STATUS[site] + sc["status"][sc["status"].index(". Records") + 1:]   # E-333: status line set here, not by hand (E-332 F4, F5)
        sc["provenance_key"] = {"source": "printed in the record, or in the record named", "derived": "worked out from printed values; the formula is shown",
                                "assumption": "chosen by Claude so the object can be seen; not from the drawings", "placeholder": "stands for something undecided or someone else's; its size means nothing"}
        json.dump(sc, open(p, "w"), ensure_ascii=False, indent=1)
        open(f"{D}/structures_{site}.js", "w").write("export default " + json.dumps(sc, ensure_ascii=False) + ";\n")
        n = sum(1 for o in sc["objects"] if "geo" in o); print(site, len(sc["objects"]), "objects,", n, "with sizes,", len(sc["holds"]), "HOLDs")
