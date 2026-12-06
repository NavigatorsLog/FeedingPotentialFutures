"""E-302: commons meal CO2 with E-191's own post-hoc model, design case at 670 m3/h (frozen)."""
import json, math
I = json.load(open("inputs_e191.json"))
n = I["P_kPa"]*1000/(8.314*(I["T_C"]+273.15)); pp = lambda m: m/7.50062/I["P_kPa"]*1e6
gp = I["crew_co2_kg_d"]/I["crew"]/24/0.04401; gm = I["mush_co2_kg_d"]/24/0.04401
xh = I["hab_co2_ppm"]
def run(Q, people, T=137/60, dt=1/600):
    Gm = people*gp+gm; Gb = I["base_crew"]*gp+gm
    x = xh+Gb/(Q*n)*1e6; xs = xh+Gm/(Q*n)*1e6; tau = I["V_m3"]/Q; tr=[]; t=0
    while t < T+1e-9: tr.append(x); x = xs+(x-xs)*math.exp(-dt/tau); t += dt
    w=int(round(1/dt)); roll=max(sum(tr[i-w:i])/w for i in range(w,len(tr)+1))
    return round(roll), round(tr[-1])
c = run(300, 15); d = run(670, 10)
alarm_ppm = pp(2.35); err = 30 + 0.03*d[1]
out = {"control_end_ppm": c[1], "control_pass": c[1]==5241, "design_670_10": {"worst_1h_avg_ppm": d[0], "end_of_meal_ppm": d[1]},
       "alarm_ppm": round(alarm_ppm), "R2_pass": d[1]+err < alarm_ppm, "end_mmHg": round(d[1]*I["P_kPa"]*7.50062/1e6,2)}
json.dump(out, open("e302_co2.json","w"), indent=1); print(json.dumps(out, indent=1))
