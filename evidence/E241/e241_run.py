import json
R="/home/claude/m2t_research"
E21=json.load(open(f"{R}/E021/E021_results.json"))["cases"]["nominal"]["bvad"]["C"]["esm"]["U"]
E240=json.load(open(f"{R}/E240/results_E240.json"))
PT={"moon":(76,102),"mars":(87,146)}; site={"moon":"moon_fission","mars":"mars"}
out={}
for b in ("moon","mars"):
    P,T=PT[b]; loop_kw=E21[site[b]]["parts_t"]["power"]*1000/(P+T)
    old=E240[b]["restated"]; lo0,hi0=old["range_t"]; c2_old=old["c2"]
    new_c2=[-(loop_kw-1.29)*P/1000, -(loop_kw-1.29)*P/1000+0.36*P/1000]
    lo=lo0-c2_old[0]+new_c2[0]; hi=hi0-c2_old[1]+new_c2[1]
    back=[lo-new_c2[0]+c2_old[0], hi-new_c2[1]+c2_old[1]]
    out[b]=dict(loop_kW=round(loop_kw,4),C1_pass=abs(loop_kw-2.187)<=0.01,item2_new_t=[round(x,4) for x in new_c2],range_t=[round(lo,3),round(hi,3)],
                C2_back=[round(x,3) for x in back],C2_pass=abs(back[0]-lo0)<=0.001 and abs(back[1]-hi0)<=0.001)
out["verdict"]="VOID" if not all(out[b]["C1_pass"] and out[b]["C2_pass"] for b in ("moon","mars")) else "PASS"
print(json.dumps(out,indent=1))
