"""E-328: build the Moon structures scene from E-327's reviewed records only.
Usage: python3 build_moon.py <structures_moon.json> <out_dir>
Same schema as E-324 and E-326. Vessel layout follows D-400 (the Moon base is D-400 unchanged, M01).
Placement choices not printed are Claude's [CL] and labelled on screen. Metres; x along the spine from HT-SP-01, y up.
"""
import json, sys, math

REC = json.load(open(sys.argv[1])); OUT = sys.argv[2]
R = {r["id"]: r for r in REC["records"]}
D_V, L_G, L_C, HEAD = 7.70, 17.52, 16.52, 1.93
D_SP, L_SP, HEAD_SP, PITCH = 3.44, 26.1, 0.86, 8.70
LOCK_L, LOCK_D = 1.6, 2.2                     # M08
AXIS_Y = D_V / 2; SP_NEAR = D_SP / 2 + 0.1    # as E-324 [CL]

objs = []
def add(rec, kind, **k):
    assert rec in R, rec
    o = dict(rec=rec, kind=kind, status=R[rec]["status"]); o.update(k); objs.append(o); return o

add("M01", "cyl", name="Spine SP", axis="x", d=D_SP, len=L_SP, pos=[L_SP / 2, AXIS_Y, 0])
add("M01", "head", name="Spine far-end head", axis="x", d=D_SP, depth=HEAD_SP, pos=[L_SP, AXIS_Y, 0], dir=1)
PL = {"C1": (0, -1, L_C), "G2": (1, -1, L_G), "G4": (2, -1, L_G), "G1": (0, 1, L_G), "G3": (1, 1, L_G)}
ends = {}
for m, (b, s, L) in PL.items():
    x = (b + 0.5) * PITCH; z0 = s * SP_NEAR; z1 = s * (SP_NEAR + L)
    add("M01", "vessel", name=m, axis="z", d=D_V, len=L, cyl=round(L - 2 * HEAD, 3), head=HEAD, pos=[x, AXIS_Y, (z0 + z1) / 2])
    ends[m] = (x, z1, s)
CX = 0.5 * 3 * PITCH
add("M02", "outline", name="Regolith cover, 75 g/cm2 (thickness not printed)", pos=[CX, 0, 0], w=3 * PITCH + 8, l=2 * (SP_NEAR + L_G) + 8)
xc, zc1, s = ends["C1"]
add("M03", "box", name="LK-C1-01 Lookout room (size not printed)", pos=[xc, AXIS_Y, zc1 + s * 1.5], w=2.4, h=2.5, l=3.0)
add("M03", "marker", name="WIN-C1-01 Lookout window, level toward Earth (-10 to 12 degrees)", pos=[xc, AXIS_Y + 0.5, zc1 + s * 3.1])
add("M07", "marker", name="TK-CO2-C1 CO2 buffer, 270 kg, in the C1 stores (position illustrative)", pos=[xc, 1.2, (SP_NEAR + L_C / 2) * -1])

# dust lock at the spine's habitat end, then the partner habitat
add("M08", "cyl", name="DL-M-01 dust lock, 1.6 m long, 2.2 m across", axis="x", d=LOCK_D, len=LOCK_L, pos=[-LOCK_L / 2, AXIS_Y, 0])
add("M08", "hatch", name="HT-DL-M-01 outer hatch", pos=[-LOCK_L, AXIS_Y, 0], axis="x", d=1.0)
add("M08", "hatch", name="HT-SP-01 inner hatch", pos=[0.0, AXIS_Y, 0], axis="x", d=1.0)
add("M09", "marker", name="HOLD 113, 114: dust lock structure, hatch sizes, cart fit, filter changes", pos=[-LOCK_L / 2, AXIS_Y + 2.2, 0])
HAB = dict(w=24.0, h=10.0, l=24.0); hx = -LOCK_L - 12.0 - HAB["w"] / 2
add("M10", "partner", name="Habitat (partner layout, not defined by Mars to Table; size not defined)", pos=[hx, HAB["h"] / 2, 0], **HAB)
add("M11", "route", name="Lock to habitat: arrangement not drawn (D-400 shows about 20 m)", pts=[[-LOCK_L, AXIS_Y, 0], [-LOCK_L - 6, AXIS_Y, 0], [hx + HAB["w"] / 2, AXIS_Y, 0]])

def at(km, bearing_deg, y=0.0):
    a = math.radians(bearing_deg); return [CX + km * 1000 * math.cos(a), y, -km * 1000 * math.sin(a)]
for i, br in enumerate((115, 135, 155, 175)):
    add("M04", "reactor", name=f"FSP-M-0{i + 1} fission unit, 3.06 km (direction illustrative)", pos=at(3.06, br), dist_km=3.06)
add("M05", "pad", name="LP-M-01 landing pad, 2,000 m (direction illustrative)", pos=at(2.0, 330), dist_km=2.0, d=60.0)
side = math.sqrt(144.0)
add("M06", "panel", name="RAD-EM-M1 emergency radiator, 140 to 144 m2 (drawn at 144; position illustrative)", pos=[CX + 30, 0.3, 40], w=side, l=side)

scene = dict(source="E-327 structures_moon.json", site="Moon", title="the Moon base structures",
             intro="The Moon base at the lunar south pole: the same vessels and spine as D-400 under regolith, the Lookout looking level toward Earth, the dust lock between the habitat and the spine, and outside the reactors, landing pad and emergency radiator. Inside, the Moon base is D-400 unchanged: see the Mars base and the growth-room walkthroughs for the inside.",
             reports=["E-327", "E-328"], data="structures_moon.json",
             origin="x along the spine from HT-SP-01, z across, y up; metres", base_centre=[CX, 0, 0],
             records={k: dict(item=v["item"], stated=v["stated"], sheet=v["sheet"], printed=v["printed"], status=v["status"]) for k, v in R.items()},
             status_key=REC["status_key"], out_of_scope=REC["out_of_scope"], objects=objs,
             views={"base": [[CX + 38, 30, 40], [CX - 6, 3, 0]], "inside": [[-4, 6, 13], [-1, 3.5, 0]], "site": [[CX - 400, 9000, 1400], [CX - 400, 0, -300]]},
             inside_label="The dust lock",
             status="Design, from drawings D-401 and D-406 Rev EG (base as D-400). Records reviewed by AI (E-327), not by a human. Nothing here is built or measured.")
json.dump(scene, open(f"{OUT}/structures_moon.json", "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/structures_moon.js", "w").write("export default " + json.dumps(scene, ensure_ascii=False) + ";\n")
print(len(objs), "objects")
