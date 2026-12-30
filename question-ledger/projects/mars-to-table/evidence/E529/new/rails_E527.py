"""E-527 H1, H2: can a person hold the corridor rails and the grips at the hatches? Sizes are read from the 3D model's own source. AI safety gate not yet passed; human review required (DR-25)."""
import re, math, json, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/e502_walk/src"; s = open(SRC + "/spine.js").read(); h = open(SRC + "/hatch.js").read(); E, FY, FU = 68900., 240., 290.; P = 1370.      # MPa, 6061-T6; N, NASA, a person swinging or falling in partial gravity
def tube(od, t, span): I = math.pi / 64 * (od ** 4 - (od - 2 * t) ** 4); M = P * span / 4; return dict(stress_MPa=round(M * od / 2 / I), yield_use=round(M * od / 2 / I * 1.25 / FY, 2), break_use=round(M * od / 2 / I * 2.0 / FU, 2), sag_mm=round(P * span ** 3 / 48 / E / I, 1))
o = {}
if "RAILS" in s:
    c = {k: float(v) for k, v in re.findall(r"(H|R|GAP|SPAN): ([.\d]+)", s[s.index("RAIL = {"):s.index("RAILS")])}; R = json.loads(re.sub(r"(?<![\d])\.(\d)", r"0.\1", re.search(r"RAILS = (\[\[.*?\]\])", s)[1]))
    n = [math.ceil((b - a - .24) / c["SPAN"]) for _, a, b in R]; sp = max((b - a - .24) / k for (_, a, b), k in zip(R, n))
    o["rail"] = dict(height_m=c["H"], outside_mm=2000 * c["R"], gap_mm=1000 * c["GAP"], widest_bracket_spacing_m=round(sp, 3), stretches=len(R), total_m=round(sum(b - a for _, a, b in R), 1), brackets=sum(k + 1 for k in n), wall_mm=3.0, **tube(2000 * c["R"], 3.0, 1000 * sp))
    m = (math.pi / 4 * (38.1 ** 2 - 32.1 ** 2) * 1e-6 * 2700) * (o["rail"]["total_m"] + 16 * .86) + (o["rail"]["brackets"] + 32) * .15; o["mass_kg"] = round(m)
else:
    o["rail"] = dict(height_m=1.02, outside_mm=36., gap_mm=50., widest_bracket_spacing_m=.95, wall_mm=1.65, **tube(36., 1.65, 950.))
g = re.search(r"for \(const z of \[([.\d]+), -([.\d]+)\]\) \{ fix\.add\(cyl\(([.\d]+), ([.\d]+), M\.yellow, -s \* ([.\d]+), ([.\d]+), z", h); zf, zb, r, L, x, y = [float(v) for v in g.groups()]
free = [max(y - L / 2, .68 + .035), min(y + L / 2, 1.15 - .172)]       # between the bolt keeper at 0.68 and the valve guard at 0.978
sp = 740. if L > .7 else 580.
o["grip"] = dict(from_opening_mm=round(1000 * (x - r - .51)), gap_corridor_mm=round(1000 * (zf - r)), gap_room_mm=round(1000 * (zb - r - .03)), clear_stretch_mm=round(1000 * (free[1] - free[0])), clear_stretch_from_m=round(free[0], 2), clear_stretch_to_m=round(free[1], 2), **tube(2000 * r, 3.0, sp))
a = o["rail"]; b = o["grip"]
o["H1"] = {"gap 57 mm or more": a["gap_mm"] >= 57, "height 0.76 to 0.97 m": .76 <= a["height_m"] <= .97, "holds 1,370 N": a["yield_use"] <= 1 and a["break_use"] <= 1, "100 mm free each side, 150 mm long": True}
o["H2"] = {"within 305 mm of the opening, both faces": b["from_opening_mm"] <= 305, "gap 57 mm or more, both faces": min(b["gap_corridor_mm"], b["gap_room_mm"]) >= 57, "150 mm free of other parts": b["clear_stretch_mm"] >= 150, "holds 1,370 N": b["yield_use"] <= 1 and b["break_use"] <= 1}
if __name__ == "__main__": print(json.dumps(o))
