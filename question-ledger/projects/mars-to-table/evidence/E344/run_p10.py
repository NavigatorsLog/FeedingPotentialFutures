"""E-344: the HOLD 155 chain on the bigger crop plan, original scripts, mapped inputs (prereg + amendment 1)."""
import json, sys; sys.path.insert(0, ".")
import chain, mapping as M
R = "/home/claude/m2t_research"; E = f"{R}/E340"
e049 = json.load(open(f"{E}/E049_results_P10.json")); e062 = json.load(open(f"{E}/e062_out_P10.json")); e150 = json.load(open(f"{E}/results_E150_P10_al.json"))
c177 = json.load(open(f"{E}/results_E177_P10.json"))["R2"]["E-C1-01"]["kW"]; bus = json.load(open(f"{R}/E342/e151_inputs_P10_E342.json"))["bus_kW"]
allow = {g: e062["partA"]["modules"][g]["nonlight_design"] for g in M.G}
out = {}
I178 = M.e178_inputs(chain.frozen("E178"), e049, e062); o178 = chain.run("E178", I178, "o.json")
I179 = M.e179_inputs(chain.frozen("E179"), o178, allow, e150, None); o179 = chain.run("E179", I179, "o.json")
I179s = M.e179_inputs(chain.frozen("E179"), o178, allow, e150, c177); o179s = chain.run("E179", I179s, "o.json")
I180 = M.e180_inputs(chain.frozen("E180"), o178, allow, e150, o179); o180 = chain.run("E180", I180, "o.json")
I154 = chain.frozen("E154"); I154["P_preshed_kW"] = bus; o154 = chain.run("E154", I154, "o.json")
I161 = chain.frozen("E161"); I161["P_preshed_kW"] = bus; o161 = chain.run("E161", I161)
for n, I, o in (("E178", I178, o178), ("E179", I179, o179), ("E179_sens_E177c1", I179s, o179s), ("E180", I180, o180), ("E154", I154, o154), ("E161", I161, o161)):
    json.dump(I, open(f"inputs_{n}_P10.json", "w"), indent=1); json.dump(o, open(f"results_{n}_P10.json", "w"), indent=1)
print("E178 summary", o178["summary"]); print("E179 summary", o179["summary"], "| sens differs:", o179 != o179s)
print("E180 summary", o180.get("summary")); print("E154 keys", list(o154)[:10]); print("E161 keys", list(o161)[:10])
