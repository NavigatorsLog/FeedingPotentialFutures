"""E-556 and E-558: what is added to the mass register (M-66, v1.23). AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, math
W = json.load(open("weights_E558.json")); duct = 4.04 * math.pi * .25 * .00064 * 2680
parts = {"clamps, feet, hoops, lugs, racks, bellows (weigh_E558.py)": round(W["total_kg"], 1), "six small spring dampers with their drives (E-556)": 5.8, "twelve drain cocks with handles, 0.25 kg each [CL]": 3.0, "4.0 m more of the duct that takes the air back, 0.64 mm sheet (D-805)": round(duct, 1), "straps, pins and wires for lamps, signs and boxes [CL]": 2.0}
s = sum(parts.values()); add = [round(s / 1000, 2), round(1.6 * s / 1000, 2)]; rows = list(csv.reader(open("/home/claude/e553w/mass_register_v1_22.csv", encoding="utf-8")))
def rng(x): x = x.replace(",", "").split(" to "); return float(x[0]), float(x[-1])
def tot(R):
    o = []
    for c in (3, 4):
        v = []
        for r in R[1:]:
            if r[2].startswith("yes"):
                try: v.append(rng(r[c]))
                except ValueError: pass
        o.append([round(sum(a for a, _ in v), 3), round(sum(b for _, b in v), 3)])
    return o
print("v1.22 adds up to", tot(rows)); rows.append(["M-66", "Corridor: clamps, feet, racks, bellows at the inner walls, small spring dampers, drain cocks, 4 m more of the duct back", "yes", f"{add[0]} to {add[1]}", f"{add[0]} to {add[1]}", "E-556, E-558, D-423", "1", "Counted piece by piece in the 3D model with planning weights; high end 1.6 times [CL]. The high end of M-62 already had something for brackets", "Claude", "Costed as a range (E-558)", "services"])
T = tot(rows); O = json.load(open("/home/claude/draw_build/E554/register_total.json")); B = tot(rows[:-1]); print("v1.23", T)
import io
b = io.StringIO(); csv.writer(b, lineterminator="\n").writerow(rows[-1]); t = open("/home/claude/e553w/mass_register_v1_22.csv", encoding="utf-8").read(); open("mass_register_v1_23.csv", "w", encoding="utf-8").write(t + ("" if t.endswith("\n") else "\n") + b.getvalue())
# the register also lists parts of its first line for information; what is added now is added to the published total
off = [[round(B[w][e] - O[k][e], 1) for e in (0, 1)] for w, k in ((0, "moon_t"), (1, "mars_t"))]; N = {k: [round(T[w][e] - off[w][e], 1) for e in (0, 1)] for w, k in ((0, "moon_t"), (1, "mars_t"))}; print("off", off, "new", N)
json.dump(N, open("register_total.json", "w")); json.dump(dict(parts_kg=parts, sum_kg=round(s, 1), add_t=add), open("mass_GR.json", "w"), indent=1); print(parts, add)
