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

HATCH = A("hatch size not printed; drawn this size so it can be seen")
RULES = {
 "mars": {
  ("S01", "cyl"): {"d": S(), "len": S()},
  ("S02", "head"): {"d": S("S01"), "depth": S()},
  ("S02", "hatch"): {"d": HATCH}, ("S03", "hatch"): {"d": HATCH}, ("S07", "hatch"): {"d": HATCH},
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
  ("T11", "box"): {"w": A("chiller size not printed"), "h": A("chiller size not printed"), "l": A("chiller size not printed")},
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
  ("M08", "cyl"): {"d": S(), "len": S()}, ("M08", "hatch"): {"d": HATCH},
  ("M10", "partner"): {"w": PH("habitat by others; size not defined"), "h": PH("habitat by others; size not defined"), "l": PH("habitat by others; size not defined")},
 },
}
REACTOR = (8.0, 8.0)   # moved out of the page code into the data

def tag(site, o):
    if o["kind"] in SYMBOLS: o["symbol"] = True; return
    if o["kind"] == "reactor": o.setdefault("d", REACTOR[0]); o.setdefault("h", REACTOR[1])
    key = (o["rec"], "rack_tier" if o.get("tier") else o["kind"])
    rule = RULES[site].get(key)
    if rule is None: raise SystemExit(f"{site}: no provenance rule for {key}")
    geo = {}
    for k in SIZE_KEYS:
        if k not in o: continue
        r = rule.get(k, "MISSING")
        if r == "MISSING": raise SystemExit(f"{site} {o['name']}: size {k} has no rule")
        if r is None and k == "cyl":   # vessels whose overall length varies by room
            r = DV(f"{o['len']} - 2 * {o['head']}", "overall minus two heads")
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
    return [{"hold": f"HOLD {h}", "records": sorted(v)} for h, v in sorted(hs.items())]

if __name__ == "__main__":
    D = sys.argv[1]
    for site in ("mars", "earth", "moon"):
        p = f"{D}/structures_{site}.json"; sc = json.load(open(p))
        for o in sc["objects"]: tag(site, o)
        sc["schema"] = SCHEMA; sc["holds"] = holds(sc)
        sc["provenance_key"] = {"source": "printed in the record, or in the record named", "derived": "worked out from printed values; the formula is shown",
                                "assumption": "chosen by Claude so the object can be seen; not from the drawings", "placeholder": "stands for something undecided or someone else's; its size means nothing"}
        json.dump(sc, open(p, "w"), ensure_ascii=False, indent=1)
        open(f"{D}/structures_{site}.js", "w").write("export default " + json.dumps(sc, ensure_ascii=False) + ";\n")
        n = sum(1 for o in sc["objects"] if "geo" in o); print(site, len(sc["objects"]), "objects,", n, "with sizes,", len(sc["holds"]), "HOLDs")
