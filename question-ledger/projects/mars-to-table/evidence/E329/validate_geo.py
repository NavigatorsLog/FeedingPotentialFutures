"""E-329 checks G1 to G4 and G6 on the scene files (prereg_E329.md). Usage: python3 validate_geo.py <data_dir> [decoy_file]
Source values are looked up in the object's record or the record it names, across all three sites, plus DR-46 for the upper tier."""
import json, sys, math, re
D = sys.argv[1]
SIZE_KEYS = ("d", "w", "h", "l", "len", "d_in", "d_out", "depth", "cyl", "head")
scenes = {s: json.load(open(f"{D}/structures_{s}.json")) for s in ("mars", "earth", "moon")}
if len(sys.argv) > 2: scenes = {"decoy": json.load(open(sys.argv[2]))} | {k: v for k, v in scenes.items() if k != "mars"}
POOL = {}
for sc in scenes.values():
    for rid, r in sc["records"].items(): POOL[rid] = r["stated"] + " " + r["printed"]
def forms(v):
    return {f"{v:g}", f"{v:.2f}", f"{v:.1f}", f"{v:,.0f}" if v >= 1000 else f"{v:g}"}
out = {}
for site, sc in scenes.items():
    g1, g2, g3, g4 = [], [], [], []
    for o in sc["objects"]:
        sizes = [k for k in SIZE_KEYS if k in o]
        if o.get("symbol"):
            if sizes: g1.append((o["name"], "symbol with sizes"))
            continue
        geo = o.get("geo", {})
        for k in sizes:
            t = geo.get(k)
            if not t: g1.append((o["name"], k)); continue
            if abs(t["v"] - o[k]) > 1e-9: g1.append((o["name"], k, "tag value differs from drawn value"))
            if t["tag"] == "source":
                txt = POOL.get(t["ref"], "")
                if not any(f in txt for f in forms(o[k])): g2.append((o["name"], k, o[k], t["ref"]))
            elif t["tag"] == "derived":
                try: val = eval(t["expr"], {"math": math})
                except Exception as e: g3.append((o["name"], k, str(e))); continue
                if abs(val - o[k]) > 0.005: g3.append((o["name"], k, round(val, 3), o[k]))
            elif t["tag"] in ("assumption", "placeholder"):
                if not t.get("why") or (t["tag"] == "assumption" and "[CL]" not in t["why"]): g4.append((o["name"], k))
            else: g1.append((o["name"], k, "unknown tag " + t["tag"]))
    held = {f"HOLD {h}" for r in sc["records"].values() for h in re.findall(r"HOLD (\d+)", r["stated"] + " " + r["printed"])}
    listed = {h["hold"] for h in sc.get("holds", [])}
    out[site] = {"schema": sc.get("schema"), "G1_untagged": g1, "G2_source_not_in_record": g2, "G3_formula": g3, "G4_no_reason": g4, "G6_holds_missing": sorted(held - listed), "holds": len(listed)}
print(json.dumps(out, indent=1))
