"""E-546 part 3 (after the runs, reported only): how much more soil and how many more days, and the load on the frames that keep the openings free. python3 add_E546.py add_E546.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = json.load(open("inputs_E546.json")); R, A = 3.85, 1.275; GY = A - R; row = I["geometry"]["row_height_m"]["v"]; rho = 1500; bag = .25; L = 13.67
def bed(face):   # one side of a room: soil between the shell and the ground out to x = 3.02, then the slope down to the filled second row
    S = json.load(open("results_E546.json"))["ways"]["E three rows laid, two filled, 1 in 1.8"]; x = S["Mars" if face < 4 else "Moon"]["width_m"] / 2; top = S["Mars" if face < 4 else "Moon"]["top_of_kerb_m"]
    under = R * x - (x / 2 * math.sqrt(R * R - x * x) + R * R / 2 * math.asin(x / R)); edge = R - math.sqrt(R * R - x * x); return under, (edge + top) / 2 * (face - x), x, edge
o = {}
for n, f in (("Mars", 3.93), ("Moon", 4.075)):
    u, s, x, e = bed(f); old, _ = R * 3 - (3 / 2 * math.sqrt(R * R - 9) + R * R / 2 * math.asin(3 / R)), 0; more = 2 * (u + s - old) * L; o[n] = dict(contact_half_width_m=round(x, 3), bed_edge_deep_m=round(e, 2), soil_per_room_m3=round(2 * (u + s) * L, 1), more_than_before_m3=round(more, 1), more_phase_1_m3=round(3 * more), more_whole_base_m3=round(5 * more))
rate = 102 / 14   # E-501: 102 m3 more took about 14 days with eight diggers
for n in o: o[n]["more_days_phase_1_eight_diggers"] = round(o[n]["more_phase_1_m3"] / rate)
# the wall at the near end: rows c, half width w, an opening rows 4 to 11, 1.925 m to each side
rr = 1.72 + .08; vol = 0; c = 0
while GY + (c + .5) * row < A + rr + .13:
    y = GY + (c + .5) * row - (0 if c else .05); w = math.sqrt(max(.2, (rr + .2) ** 2 - max(0, y - A) ** 2)); w2 = max(0, w - 4 * 3.85 / 8) if 4 <= c <= 11 else w; vol += 2 * w2 * row * .5; c += 1
o["near_end_wall"] = dict(rows=c, volume_m3=round(vol, 1), bags=math.ceil(vol / bag), tonnes=round(vol * rho / 1000, 1))
# the head beam of each frame: every row above the opening rests on it; steel box 120 x 120 x 6 mm
def box(h, t): i = (h ** 4 - (h - 2 * t) ** 4) / 12; return i, i / (h / 2)
Iz, Z = box(.12, .006)
for n, span, rows in (("far frame", 2 * 3 * 3.85 / 8, 2), ("near frame", 2 * 4 * 3.85 / 8, 1)):
    for s, g in (("Mars", 3.71), ("Moon", 1.62)):
        q = rows * row * .5 * rho * g; M = q * span ** 2 / 8; o.setdefault(n, {})[s] = dict(span_m=round(span, 2), rows_above=rows, load_N_m=round(q), moment_kNm=round(M / 1e3, 2), stress_MPa=round(M / Z / 1e6, 1), sag_mm=round(5 * q * span ** 4 / (384 * 200e9 * Iz) * 1e3, 1))
o["frame_kg_each"] = {n: round((2 * h + 2 * w) * 7850 * (.12 ** 2 - .108 ** 2)) for n, w, h in (("far", 2.89, 2.89), ("near", 3.85, 3.85))}; o["note"] = "The frames are reported against 150 MPa, the limit for plain steel used in E-547; no rule was set for them in advance."
json.dump(o, open(sys.argv[1], "w"), indent=1); print(json.dumps(o, indent=0))
