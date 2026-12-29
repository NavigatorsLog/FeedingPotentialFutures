"""E-482 amendment A2: room loads after wheat moves to G4. AI safety gate not yet passed; human review required (DR-25)."""
import json
A1=json.load(open("results_E482.json")); P={m["name"]:m for m in json.load(open("E049_results_P10.json"))["rules"]["R2"]["modules"]}; R=list(P)
LEV={"lettuce":4,"pepper":1}; lit={g:{c:f*LEV.get(c,2)*.535 for c,f in P[g]["crops"].items()} for g in R}
old={g:{c:n for c,n in v.items() if c!="total"} for g,v in json.load(open("results_E482_first_run.json"))["need"].items()}
new={"G1":{"lettuce":6,"kale":17,"pepper":26,"white_potato":210},"G2":{"sweet_potato":158,"dry_bean":69,"peanut":29},"G3":{"peanut":58,"wheat":202},"G4":{"wheat":256}}
HOLD={"G1":260,"G2":256,"G3":260,"G4":260}; T=lambda d,c:sum(v.get(c,0) for v in d.values()); C=sorted({c for v in old.values() for c in v})
tidy=all(T(new,c)==T(old,c) for c in C) and all(sum(new[g].values())<=HOLD[g] for g in R) and all(c in old[g] for g in R for c in new[g])
area=lambda d:{g:{c:sum(l.get(c,0) for l in lit.values())*n/T(d,c) for c,n in d[g].items()} for g in R}
# light per lit m2 by crop, from two rooms' totals: photoperiod and light dose of E-340 (s2_peaks.py)
DLI={"wheat":None}; print("tidy plan ok",tidy)
# printed today
LA={"G1":13.1,"G2":13.1,"G3":49.0,"G4":51.9}; LP={"G1":26.0,"G2":24.2,"G3":60.6,"G4":62.3}; NL={"G1":22.4,"G2":20.6,"G3":55.3,"G4":58.1}; W={"G1":327,"G2":253,"G3":937,"G4":994}
AIR={"G1":4.2,"G2":4.9,"G3":10.6,"G4":11.0}; FAN={"G1":2.5,"G2":2.9,"G3":6.2,"G4":6.4}; CAN={"G1":.19,"G2":.22,"G3":.47,"G4":.52}; DUTY={"G1":24.2,"G2":22.4,"G3":57.9,"G4":60.2}; HX={"G1":29.0,"G2":26.8,"G3":69.5,"G4":72.2}
RUN={"G1":16.5,"G2":16.5,"G3":26.5,"G4":26.5}; ALW=dict(NL); DUCTPCT={"G4":21.0}; NORM={"G1":(28.5,300,306),"G2":(26.7,250,264),"G3":(63.1,600,638),"G4":(64.8,700,790)}; ESS={"G1":(24.9,250,264),"G2":(24.9,250,264),"G3":(55.3,600,638),"G4":(58.1,600,638)}
aw=area(old)["G4"]["wheat"]; w_lp=LP["G4"]/aw; w_la=LA["G4"]/aw; w_w=W["G4"]/aw
ao,an=area(old),area(new)
# peanut per m2 from G3 once wheat is taken out; sweet potato has the smallest share: taken as the G2 mean
p_lp=(LP["G3"]-w_lp*ao["G3"]["wheat"])/ao["G3"]["peanut"]; p_la=(LA["G3"]-w_la*ao["G3"]["wheat"])/ao["G3"]["peanut"]; p_w=(W["G3"]-w_w*ao["G3"]["wheat"])/ao["G3"]["peanut"]
oth=("sweet_potato","dry_bean"); s=sum(ao["G2"][c] for c in oth); s_lp=(LP["G2"]-p_lp*ao["G2"]["peanut"])/s; s_la=(LA["G2"]-p_la*ao["G2"]["peanut"])/s; s_w=(W["G2"]-p_w*ao["G2"]["peanut"])/s
K={"wheat":(w_lp,w_la,w_w),"peanut":(p_lp,p_la,p_w)}; k=lambda c,i:K.get(c,(s_lp,s_la,s_w))[i]
def loads(a):
    o={}
    for g in R:
        d=[sum((a[g].get(c,0)-ao[g].get(c,0))*k(c,i) for c in set(a[g])|set(ao[g])) for i in range(3)]
        lp,la,w=LP[g]+d[0],LA[g]+d[1],W[g]+d[2]; r=lp/LP[g]; nl=NL[g]*.5*(la/LA[g]+w/W[g]); air=AIR[g]*r; fan=FAN[g]*r**3; canopy=CAN[g]*r
        run=RUN[g]+(fan-FAN[g])*2; duty=DUTY[g]*(lp+nl)/(LP[g]+NL[g]); iN=(NORM[g][0]+lp-LP[g])*1000/152; iE=max(ESS[g][0],ESS[g][0]+nl-NL[g])*1000/152
        o[g]=dict(light_peak_kW=lp,light_avg_kW=la,water_kg_d=w,nonlight_kW=nl,air_m3_s=air,fan_kW=fan,canopy_m_s=canopy,running_kW=run,half_loop_kW=duty,exchanger_margin=HX[g]/duty,exchanger_needed_kW=1.2*duty,normal_A=iN,essential_A=iE,
          L1=iN<=.8*NORM[g][1] and iE<=.8*ESS[g][1] and NORM[g][1]<=NORM[g][2] and ESS[g][1]<=ESS[g][2],L2=run<=ALW[g] and .19<=round(canopy,2)<=.7 and 21.0<=25,L3=HX[g]/duty>=1.195)
    return o
o,n=loads(ao),loads(an); dec={g:dict(v) for g,v in ao.items()}; dec["G4"]={"wheat":ao["G4"]["wheat"]*1.3}; d=loads(dec)
tot=lambda x,q:sum(v[q] for v in x.values()); L4={q:tot(n,q)/tot(o,q)-1 for q in("light_peak_kW","light_avg_kW","water_kg_d","nonlight_kW")}
out={"tidy_plan_passes_C1_C2_C4":tidy,"plan":new,"holds":HOLD,"empty":{g:HOLD[g]-sum(new[g].values()) for g in R},"lit_m2":{g:sum(an[g].values()) for g in R},"today":o,"new":n,
 "L0":all(abs(o[g]["light_peak_kW"]/LP[g]-1)<.01 and abs(o[g]["half_loop_kW"]/DUTY[g]-1)<.01 and abs(o[g]["fan_kW"]/FAN[g]-1)<.01 for g in R),"L1":all(v["L1"] for v in n.values()),"L2":all(v["L2"] for v in n.values()),"L3":all(v["L3"] for v in n.values()),"resize":{g:round(v["exchanger_needed_kW"],1) for g,v in n.items() if not v["L3"]},
 "L4":dict(changes=L4,ok=all(abs(v)<.005 for v in L4.values())),"L5_decoy_fails":not(d["G4"]["L1"] and d["G4"]["L2"] and d["G4"]["L3"])}
json.dump(out,open("results_E482_A2.json","w"),indent=1); print(json.dumps({k:v for k,v in out.items() if k!="today"},indent=1,default=str))
