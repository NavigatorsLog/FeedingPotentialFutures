"""E-324: build the Mars structures walkthrough scene data from E-323's reviewed records only.
Usage: python3 build_structures.py <structures_mars.json> <out_dir>
Writes <out_dir>/structures_mars.json (scene) and structures_mars.js (same data as a JavaScript module).
Every object carries the record id it comes from. Sizes are the printed values quoted in the records.
Placement choices not printed on the sheets are Claude's [CL] and are labelled on screen.
Coordinates in metres: x along the spine from the habitat end (HT-SP-01), z across (negative = upper side of
the D-400 plan, where C1, G2, G4 sit), y up from the ground.
"""
import json, sys, math

REC = json.load(open(sys.argv[1])); OUT = sys.argv[2]
R = {r["id"]: r for r in REC["records"]}

# printed values (D-400 vessel schedule and notes, as quoted in the records)
D_V, L_G, L_C, CYL_G, CYL_C, HEAD = 7.70, 17.52, 16.52, 13.7, 12.7, 1.93   # S04, S05
D_SP, L_SP, HEAD_SP, PITCH, GAP = 3.44, 26.1, 0.86, 8.70, 1.0            # S01, S02, S06
FLOOR_W, UNDER, CLEAR, RUN = 6.94, 2.54, 2.55, 4.87                      # S10, S11
TIER = (2.70, 4.47)                                                      # D-400 Section A (DR-46), within S11's upper tier
RACK_W, AISLE = 0.575, 1.0                                               # S11

AXIS_Y = D_V / 2            # vessels resting on the ground: height illustrative [CL]
SP_NEAR = D_SP / 2 + 0.1    # module head starts 0.1 m beyond the spine skin, as drawn (D-400 plan) [CL: drawn, not printed]

objs = []
def add(rec, kind, **k):
    assert rec in R, rec
    o = dict(rec=rec, kind=kind, status=R[rec]["status"]); o.update(k); objs.append(o); return o

# spine and its hatches
add("S01", "cyl", name="Spine SP", axis="x", d=D_SP, len=L_SP, pos=[L_SP / 2, AXIS_Y, 0])
add("S02", "head", name="Spine far-end head", axis="x", d=D_SP, depth=HEAD_SP, pos=[L_SP, AXIS_Y, 0], dir=1)
for i, (tag, x) in enumerate((("HT-SP-01", 0.0), ("HT-SP-02", PITCH), ("HT-SP-03", 2 * PITCH))):
    add("S03", "hatch", name=tag, pos=[x, AXIS_Y, 0], axis="x", d=1.2)
add("S02", "hatch", name="HT-SP-04", pos=[L_SP + HEAD_SP, AXIS_Y, 0], axis="x", d=1.2)

# modules: bay b (0..2), side -1 upper (C1, G2, G4), +1 lower (G1, G3)
PL = {"C1": (0, -1, L_C, CYL_C, "S04"), "G2": (1, -1, L_G, CYL_G, "S05"), "G4": (2, -1, L_G, CYL_G, "S05"),
      "G1": (0, 1, L_G, CYL_G, "S05"), "G3": (1, 1, L_G, CYL_G, "S05")}
ends = {}
for m, (b, s, L, cyl, rec) in PL.items():
    x = (b + 0.5) * PITCH; z0 = s * SP_NEAR; z1 = s * (SP_NEAR + L); zc = (z0 + z1) / 2
    add(rec, "vessel", name=m, axis="z", d=D_V, len=L, cyl=round(L - 2 * HEAD, 3), head=HEAD, pos=[x, AXIS_Y, zc])   # attempt 2: cylinder from the printed overall and head (13.7 and 12.7 are rounded), so overall stays 17.52 and 16.52
    add("S06", "placement", name=f"{m} in bay {b + 1}", pos=[x, 0.05, zc], w=D_V, l=L)
    add("S07", "hatch", name=f"HT-{m}-01", pos=[x, AXIS_Y, z0], axis="z", d=1.0)
    add("S12", "psv", name=f"PSV on {m}", pos=[x, D_V + 0.2, zc])
    ends[m] = (x, z0, z1, s)
    if m != "C1":
        add("S24", "marker", name=f"CMB-{m} burner box (size not printed)", pos=[x, 0.6, z1 + s * 0.8])
        # room section: floor, racks, upper tier (S10, S11), along the cylinder
        fy = UNDER
        add("S10", "floor", name=f"{m} floor", pos=[x, fy, zc], w=FLOOR_W, l=cyl)
        xs, xx = [], -FLOOR_W / 2 + (FLOOR_W - (6 * RACK_W + 3 * AISLE)) / 2
        for w, kind in ((RACK_W, "R"), (AISLE, "A"), (RACK_W, "R")) * 3:
            if kind == "R": xs.append(xx + w / 2)
            xx += w
        for k, xo in enumerate(xs):
            for run in (-1, 1):
                add("S11", "rack", name=f"{m} rack row {k + 1}", pos=[x + xo, fy + 1.125, zc + run * (RUN / 2 + 0.5)], w=RACK_W, h=2.25, l=RUN)
                if 1 <= k <= 4:
                    add("S11", "rack", name=f"{m} upper tier row {k}", pos=[x + xo, fy + (TIER[0] + TIER[1]) / 2, zc + run * (RUN / 2 + 0.5)], w=RACK_W, h=TIER[1] - TIER[0], l=RUN, tier=True)

# crossovers between neighbours, at 0.62 of the cylinder as drawn [CL]
for tag, (a, b) in (("XO-01", ("C1", "G2")), ("XO-02", ("G2", "G4")), ("XO-03", ("G1", "G3"))):
    xa, za0, _, s = ends[a]; xb = ends[b][0]
    z = s * (SP_NEAR + HEAD + 0.62 * min(CYL_C if "C1" in (a, b) else CYL_G, CYL_G))
    add("S08", "cyl", name=tag, axis="x", d=1.2, len=GAP + 0.6, pos=[(xa + xb) / 2, UNDER + 1.0, z])

# Lookout room at the far head of C1 (drawn about 2.4 m by 3.0 m on the plan, not dimensioned)
xc, _, zc1, s = ends["C1"]
add("S09", "box", name="LK-C1-01 Lookout room (size not printed)", pos=[xc, AXIS_Y, zc1 + s * 1.5], w=2.4, h=2.5, l=3.0)
add("S09", "marker", name="WIN-C1-01 Lookout window", pos=[xc, AXIS_Y + 0.5, zc1 + s * 3.1])

# connectors and habitat (partner)
add("S13", "cyl", name="Connector to habitat (about 20 m, not to scale)", axis="x", d=D_SP, len=20.0, pos=[-10.0, AXIS_Y, 0])
HAB = dict(w=24.0, h=10.0, l=24.0)   # schematic box, size not defined [CL]
add("S15", "partner", name="Habitat (partner layout, not defined by Mars to Table; size not defined)", pos=[-20.0 - HAB["w"] / 2, HAB["h"] / 2, 0], **HAB)
add("S14", "route", name="Second connector, about 48 m (route HOLD 64)", pts=[[L_SP + HEAD_SP, AXIS_Y, 0], [L_SP + 6, AXIS_Y, -14], [-20.0 - HAB["w"] / 2, AXIS_Y, -HAB["l"] / 2 - 4]])

# gas bank revetments at least 10 m beyond the G3 end
xg, _, zg, s = ends["G3"]
for dx, tag in ((-3, "RVT-G3-OX"), (3, "RVT-G3-ME")):
    add("S16", "marker", name=f"{tag} gas bank (at least 10 m from any shell)", pos=[xg + dx, 0.75, zg + s * 10.5])

# cover and undecided structure details
CX = 0.5 * 3 * PITCH
add("S17", "outline", name="Regolith cover (thickness not established)", pos=[CX, 0, 0], w=3 * PITCH + 8, l=2 * (SP_NEAR + L_G) + 8)
add("S25", "marker", name="HOLD 60, 61, 65: frames, floor structure, vessel gap access, pressure margin", pos=[PITCH, AXIS_Y + 4.5, -SP_NEAR - 4])

# site (D-403): distances printed, bearings illustrative [CL]; bearings in degrees from +x, counter-clockwise seen from above
def at(km, bearing_deg, y=0.0):
    a = math.radians(bearing_deg); return [CX + km * 1000 * math.cos(a), y, -km * 1000 * math.sin(a)]
for i, br in enumerate((115, 135, 155, 175)):   # post-pass presentation change: spread wider so the four can be told apart (still illustrative)
    add("S18", "reactor", name=f"FSP-MA-0{i + 1} fission unit, 3.06 km (direction illustrative)", pos=at(3.06, br), dist_km=3.06)
add("S19", "pad", name="LP-MA-01 landing pad, 2.0 km (direction illustrative)", pos=at(2.0, 330), dist_km=2.0, d=60.0)
side = math.sqrt(250.0)
add("S20", "panel", name="RAD-EM-01 emergency radiator, about 250 m2 (position illustrative)", pos=[CX + 30, 0.3, 40], w=side, l=side)
side2 = math.sqrt(1480.0)
add("S21", "partnerflat", name="Habitat radiator field, 817 to 1,480 m2, by others (drawn at 1,480 m2; position illustrative)", pos=[-45, 0.2, 45], w=side2, l=side2)
add("S22", "box", name="CO2-MA-01 outside air intake and CMP-CO2-MA1 (position illustrative)", pos=[CX + 20, 1.0, -40], w=2.0, h=2.0, l=2.0)
add("S23", "partnerflat", name="Shallow ground ice, by others (extent not defined)", pos=[-60, 0.1, -60], w=40, l=40)

scene = dict(source="E-323 structures_mars.json", site="Mars", origin="x along the spine from HT-SP-01, z across, y up; metres",
             base_centre=[CX, 0, 0], records={k: dict(item=v["item"], stated=v["stated"], sheet=v["sheet"], printed=v["printed"], status=v["status"]) for k, v in R.items()},
             status_key=REC["status_key"], out_of_scope=REC["out_of_scope"], objects=objs,
             status="Design, from drawings D-400 and D-403 Rev EG. Records reviewed by AI (E-323), not by a human. Nothing here is built or measured.")
json.dump(scene, open(f"{OUT}/structures_mars.json", "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/structures_mars.js", "w").write("export default " + json.dumps(scene, ensure_ascii=False) + ";\n")
print(len(objs), "objects")
