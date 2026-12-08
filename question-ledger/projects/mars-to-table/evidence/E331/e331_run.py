"""E-331: rerun E-138's chamber rule (R1) for the DR-88 room. Imports E-138's frozen inputs; changes only the room cylinder and the candidate length."""
import json, math, copy, sys
I0 = json.load(open("/home/claude/m2t_research/E138/inputs_frozen.json"))
pub = json.load(open("/home/claude/m2t_research/E138/results_E138.json"))["R1"]
g = 9.81
def r1(I, L):
    bearing = lambda W: W * 1000 * g / (I["saddles"] * I["saddle_area_m2"]) / 1000
    D = I["chamberD_13m"]; per_m = (D["shell_t"] + D["rings_t"]) / D["length_m"]
    W = D["W_t"] + per_m * (L - D["length_m"])
    return dict(length_m=L, room_cyl_m=I["room_cyl_m"], W_t=round(W, 2), added_t=round(W - D["W_t"], 2), bearing_kPa=round(bearing(W), 1),
                lateral_kN=round(I["SDS_g"] * W * g, 0), gas_m3=round(D["volume_m3"] * L / D["length_m"], 0),
                adopt=bool(bearing(W) <= I["bearing_limit_kPa"]), limit_kPa=I["bearing_limit_kPa"])
rule = lambda room: math.ceil(round(room * 10, 6)) / 10      # E-138: room cylinder rounded up to 0.1 m
R = {}
c = r1(I0, I0["chamber_len_candidate_m"])
R["C1_control"] = dict(c, published=pub, pass_=all(c[k] == pub[k] for k in ("length_m", "room_cyl_m", "W_t", "added_t", "bearing_kPa", "lateral_kN", "gas_m3")) and rule(I0["room_cyl_m"]) == 13.6)
I = copy.deepcopy(I0); I["room_cyl_m"] = 13.67; I["src_room"] = "DR-88 (E-214): growth cylinder 13.54 to 13.67 m"
L = rule(I["room_cyl_m"])
R["R1"] = r1(I, L); R["R1"]["added_vs_13_6_t"] = round(R["R1"]["W_t"] - pub["W_t"], 2); R["R1"]["spare_m"] = round(L - I["room_cyl_m"], 2)
R["R1"]["verdict"] = f"ADOPT {L} m" if R["R1"]["adopt"] else "HOLD 160 stays open"
json.dump(R, open("results_E331.json", "w"), indent=1); print(json.dumps(R, indent=1))
