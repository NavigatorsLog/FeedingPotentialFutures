"""E-505 drawing check: is the floor (DR-203) on the sheets as sized, and do the old figures leave? Reads texts and holds from a build's manifests and the results files, never the drawing program. Usage: check_drawings_E505.py BUILD_DIR E503.json E505.json"""
import json, os, sys
D = sys.argv[1]; A, B = (json.load(open(p)) for p in sys.argv[2:4]); F = A["floor_layouts"]["two posts"]; M = A["base_t"]; rng = lambda v, d=1: f"{v[0]:.{d}f} to {v[1]:.{d}f}"
def txt(s):
    p = os.path.join(D, f"manifest_{s}.json"); return " ".join(t["text"] for t in json.load(open(p, encoding="utf-8"))["texts"]) if os.path.exists(p) else ""
has = lambda s, *w: all(x in txt(s) for x in w); no = lambda s, *w: bool(txt(s)) and all(x not in txt(s) for x in w); r = {}; b, p = F["beam_mm"], F["post_mm"]
r["the beam and post as sized"] = has("D-803", f"beam {b[0]:.0f} x {b[1]:.0f} mm, flanges {b[2]:.0f} mm, web {b[3]:.1f} mm", f"square tube {p[0]:.0f} x {p[0]:.0f} x {p[1]:.0f} mm")
r["heavier beams under the rack ends"] = has("D-803", "have 5 mm flanges and their posts a 2.5 mm wall")
r["loads by case"] = has("D-803", *[f"{F['loads_kN'][k]:.1f}" for k in ("arrive mixed", "Earth mixed", "down2g mixed", "Mars mixed", "Moon mixed")])
r["masses by part"] = has("D-803", rng(M["floors"]), rng(M["rack frames"]), rng(M["bolted joints, five rooms and the corridor"]), rng(M["escape tunnels, six hatches"]), rng(A["sum_t"]), f"{A['sum_with_25pct_t'][1]:.1f}")
r["sag and beat"] = has("D-803", f"sags {F['sag_Mars_mm']:.1f} mm", f"about {F['hz_Mars']:.0f} beats")
r["the ride in the ship is asked for"] = has("D-803", "floor facing the pressed side", "HOLD 186") and has("D-005", "ride in the ship")
r["G4's ducts miss the racks"] = has("D-803", "21 mm into the upper racks", "outer corner cut off")
r["vessel sheet uses the sized structure"] = has("D-400", rng(A["R3"]["structure_total_t"], 0)) and no("D-400", "until floors")
r["whole-base mass, both worlds"] = has("D-205", rng(B["new_base_t"]["Moon"], 0), rng(B["new_base_t"]["Mars"], 0)) and no("D-205", "230 to 260", "243 to 281")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
