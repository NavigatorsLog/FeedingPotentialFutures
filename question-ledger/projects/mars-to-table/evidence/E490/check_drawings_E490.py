"""E-490 drawing check: are HOLD 182, 183 and 184 worked into the sheets, and do the old figures leave? Reads tags, line ids and texts from a build's manifests, never the drawing program. Usage: check_drawings_E490.py BUILD_DIR"""
import json, sys, os
D = sys.argv[1]; M = {}
def m(s):
    if s not in M: M[s] = json.load(open(os.path.join(D, f"manifest_{s}.json"), encoding="utf-8"))
    return M[s]
ids = lambda s: [l.get("id") for l in m(s)["lines"] if l.get("id")]
T = lambda s: [t["text"] for t in m(s)["texts"]]
txt = lambda s: " ".join(T(s))
has = lambda s, *w: all(x in txt(s) for x in w)
no = lambda s, *w: all(x not in txt(s) for x in w)
r = {}
r["nutrient, condensate and recovered-nutrient tanks sized; hold 183 gone"] = has("D-301", "0.80 m3 gross", "normal level about 265 L", "0.12 m3; 0.19 m3") and no("D-300", "HOLD 183")
r["pump duty by room"] = has("D-301", "4.4 to 8.3 L/s by room")
r["commons condensate drawn at both ends; hold 182 gone"] = "CD-C1-01" in ids("D-501") and "CD-C1-01" in ids("D-300") and no("D-501", "HOLD 182") and has("D-501", "TK-WW-C1 through an air gap")
r["coil duty agrees on two sheets"] = has("D-501", "17 kW at the cooking peak") and has("D-610", "about 17 kW at the cooking peak") and no("D-610", "about 16 kW")
r["habitat told about the commons condensate"] = has("D-610", "83 kg/d C1 condensate")
r["safety feeders and battery breakers listed; hold 184 gone"] = has("D-205", "E-EM-01", "E-SYSA-01", "CB-RT-01", "1600") and no("D-210", "HOLD 184")
r["freeze hold at the tank's normal level"] = has("D-400", "108 to 114 h", "7.0 to 7.3 h", "46 L/m2") and no("D-400", "117 to 122")
r["shell figure follows today's shorter rooms"] = has("D-400", "9.9 to 12.3 kg/m3") and no("D-400", "9.7 to 12.0")
r["whole-base mass on the feeder sheet's cost table"] = has("D-205", "224 to 252", "243 to 281") and no("D-205", "Total now, Moon")
r["start-up sheet names the right tank"] = has("D-801", "reserve tank 560 to 595 L", "nutrient tanks about 265 L")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
