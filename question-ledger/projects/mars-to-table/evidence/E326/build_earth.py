"""E-326: build the Earth twin structures scene from E-325's reviewed records only.
Usage: python3 build_earth.py <structures_earth.json> <out_dir>
Writes structures_earth.json and structures_earth.js (same schema as E-324's structures_mars).
Sizes are the printed values quoted in the records; every placement is illustrative [CL] and labelled so.
Coordinates in metres: y up from the ground.
"""
import json, sys

REC = json.load(open(sys.argv[1])); OUT = sys.argv[2]
R = {r["id"]: r for r in REC["records"]}
# printed values (D-402, D-407, D-408 and D-400 as quoted in the records)
CH_IN, CH_OUT, CH_LEN, RING = 7.64, 8.00, 13.6, 1.0          # T03
ROOM_D, FLOOR_W = 7.40, 6.94                                  # T05
LINER_ABOVE_FLOOR = 4.97                                      # D-400 Section A, quoted for the flight room in T05's reference
D_V, L_G, L_C, HEAD = 7.70, 17.52, 16.52, 1.93                # T02 (D-400)
RACK_W, AISLE, RUN, TIER = 0.575, 1.0, 4.87, (2.70, 4.47)     # flight room racks (D-400), as E-324

objs = []
def add(rec, kind, **k):
    assert rec in R, rec
    o = dict(rec=rec, kind=kind, status=R[rec]["status"]); o.update(k); objs.append(o); return o

# normal-air rooms in a row, arrangement illustrative [CL]
ROW = [("C1", L_C), ("G1", L_G), ("G2", L_G), ("G3", L_G)]
for i, (m, L) in enumerate(ROW):
    x = i * 8.7
    add("T02", "vessel", name=f"{m} normal-air room (arrangement in the building illustrative)", axis="z", d=D_V, len=L, cyl=round(L - 2 * HEAD, 3), head=HEAD, pos=[x, D_V / 2, L / 2])
BX0, BX1, BZ0, BZ1 = -6.0, 3 * 8.7 + 6.0, -4.0, L_G + 4.0
add("T01", "outlinebox", name="BLD-E-01 twin building (size not printed, HOLD 87; outline only)", pos=[(BX0 + BX1) / 2, 6.0, (BZ0 + BZ1) / 2], w=BX1 - BX0, h=12.0, l=BZ1 - BZ0)

# crew lock, then the chamber along x
LOCK = 2.0   # shape not printed; a 2 m cube is about the printed 7.9 m3 [CL]
lx = BX1 + 1.5 + LOCK / 2
AY = CH_OUT / 2 + 1.0     # axis height on the saddles, illustrative [CL]
cz = 10.0
add("T08", "box", name="AL-E-01 crew lock, 7.9 m3 (shape not printed)", pos=[lx, AY - 1.0, cz], w=LOCK, h=LOCK, l=LOCK)
add("T08", "hatch", name="HT-E-01 outer hatch", pos=[lx - LOCK / 2, AY - 1.0, cz], axis="x", d=1.0)
add("T08", "hatch", name="HT-E-02 inner hatch", pos=[lx + LOCK / 2, AY - 1.0, cz], axis="x", d=1.0)
x0 = lx + LOCK / 2 + 0.3; xc = x0 + CH_LEN / 2
add("T03", "chamber", name="VC-E-01 vacuum chamber", axis="x", d_in=CH_IN, d_out=CH_OUT, len=CH_LEN, pos=[xc, AY, cz])
n = int(CH_LEN // RING) + 1
for k in range(n):
    add("T03", "ring", name="VC-E-01 T ring", axis="x", d=CH_OUT, pos=[x0 + k * RING, AY, cz])
for s, xe in ((-1, x0), (1, x0 + CH_LEN)):
    add("T04", "endoutline", name="VC-E-01 end: head shape not decided (HOLD 115); chamber 13.6 m, room 13.67 m (HOLD 160)", axis="x", d=CH_OUT, pos=[xe, AY, cz])
for k, xs in enumerate((x0 + 3.0, x0 + CH_LEN - 3.0)):
    add("T06", "box", name=f"SD-E-0{k + 1} saddle, anchored (size not printed)", pos=[xs, (AY - CH_OUT / 2) / 2, cz], w=1.2, h=AY - CH_OUT / 2, l=5.0)
add("T07", "hatch", name="Chamber hatch, 1.0 m flat steel", pos=[x0, AY - 1.0, cz], axis="x", d=1.0)
for k, xv in enumerate((x0 + 4.0, x0 + 9.6)):
    add("T07", "viewport", name="Viewport, 0.6 m flat acrylic", pos=[xv, AY + 0.8, cz - CH_OUT / 2], d=0.6)
add("T07", "marker", name="RV-E-01 emergency repress valve, 150 mm", pos=[x0 + 1.0, AY + CH_OUT / 2 + 0.4, cz])
add("T10", "marker", name="HOLD 85, 117, 118: lock procedure, prebreathe, masks", pos=[lx, AY + 2.2, cz + 2.0])
add("T04", "marker", name="HOLD 86, 115, 160: chamber frames, code design, length", pos=[xc, AY + CH_OUT / 2 + 1.5, cz + 2.0])

# the true-pressure growth room inside, as a flight room
fy = AY - (LINER_ABOVE_FLOOR - ROOM_D / 2)
add("T05", "liner", name="True-pressure growth room liner, 7.40 m room circle (56.5 kPa, 34% oxygen)", axis="x", d=ROOM_D, len=CH_LEN - 0.4, pos=[xc, AY, cz])
add("T05", "floor", name="True-pressure room floor, 6.94 m", pos=[xc, fy, cz], w=FLOOR_W, l=CH_LEN - 0.6, axis="x")
xs, xx = [], -FLOOR_W / 2 + (FLOOR_W - (6 * RACK_W + 3 * AISLE)) / 2
for w, kind in ((RACK_W, "R"), (AISLE, "A"), (RACK_W, "R")) * 3:
    if kind == "R": xs.append(xx + w / 2)
    xx += w
for k, zo in enumerate(xs):
    for run in (-1, 1):
        add("T05", "rack", name=f"True-pressure room rack row {k + 1}", pos=[xc + run * (RUN / 2 + 0.5), fy + 1.125, cz + zo], w=RUN, h=2.25, l=RACK_W)
        if 1 <= k <= 4:
            add("T05", "rack", name=f"True-pressure room upper tier row {k}", pos=[xc + run * (RUN / 2 + 0.5), fy + sum(TIER) / 2, cz + zo], w=RUN, h=TIER[1] - TIER[0], l=RACK_W, tier=True)

# outside, positions illustrative
for k in range(3):
    add("T11", "box", name=f"CH-E-0{k + 1} air-cooled chiller, 137.8 kW (position illustrative)", pos=[k * 5.0, 1.0, BZ1 + 6.0], w=3.5, h=2.0, l=2.0)
add("T12", "box", name="DCB-E-01 dry cooler bank (position illustrative)", pos=[18.0, 1.0, BZ1 + 6.0], w=8.0, h=2.0, l=2.5)
add("T13", "marker", name="HOLD 119, 120: chiller selection, coolant temperature", pos=[8.0, 3.5, BZ1 + 6.0])
add("T09", "box", name="VP-E-01 vacuum pump, 100 m3/h (position illustrative)", pos=[lx, 0.6, cz - 4.0], w=1.2, h=1.2, l=1.2)
add("T09", "marker", name="O2-E-01 oxygen cylinders, outside (position illustrative)", pos=[lx - 2.0, 0.8, cz - 4.0])
add("T14", "marker", name="GEN-E-01 standby generator (no rating printed)", pos=[BX0 - 6.0, 0.8, BZ1 + 6.0])
add("T15", "marker", name="Site: Fresno area, layout and setbacks HOLD 87", pos=[BX0 - 6.0, 0.8, BZ0])

C = [(BX0 + x0 + CH_LEN) / 2, 0, (BZ0 + BZ1) / 2]
scene = dict(source="E-325 structures_earth.json", site="Earth twin", title="the Earth twin structures",
             intro="The Earth twin near Fresno: the normal-air rooms in their building, and the one true-pressure growth room inside a steel vacuum chamber with its crew lock, saddles and outside plant. Nothing here is a partner's design.",
             origin="metres, y up; every placement illustrative", base_centre=C,
             records={k: dict(item=v["item"], stated=v["stated"], sheet=v["sheet"], printed=v["printed"], status=v["status"]) for k, v in R.items()},
             status_key=REC["status_key"], out_of_scope=REC["out_of_scope"], objects=objs,
             views={"base": [[C[0] + 20, 38, C[2] + 55], [C[0], 3, C[2]]], "inside": [[x0 + 0.8, fy + 1.7, cz], [x0 + CH_LEN, fy + 1.5, cz]], "site": [[C[0] - 30, 70, C[2] + 80], [C[0], 0, C[2]]]},
             inside_label="Inside the true-pressure room",
             status="Design, from drawings D-402, D-407, D-408 and D-409 Rev EG. Records reviewed by AI (E-325), not by a human. Nothing here is built or measured.")
json.dump(scene, open(f"{OUT}/structures_earth.json", "w"), ensure_ascii=False, indent=1)
open(f"{OUT}/structures_earth.js", "w").write("export default " + json.dumps(scene, ensure_ascii=False) + ";\n")
print(len(objs), "objects")
