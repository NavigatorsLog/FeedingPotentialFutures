"""E-568 (run_E563_A8.py with the rule of joinrule.py): the whole test, in the order of the preregistration. Usage: python3 run_E563.py out.json. AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,math,numpy as np
out=sys.argv[1]; sys.argv=["x",__import__("os").environ.get("INPUTS","inputs_E563.json"),"o"]; exec(open("reach563_A8.py").read().split("def main")[0]); exec(open("/home/claude/e568w/joinrule.py").read()); from pole563_A8 import pole
res={"_about":"E-563 results. AI safety gate not yet passed; human review required (DR-25).","rooms":{}}; bodies=list(B)
STD=dict(ST); HI={"high step":V("high_step")}
def run(T,t,steps):
    ST.clear(); ST.update(steps); return best(T,t)
for g in __import__("os").environ.get("ROOMS","G1,G2,G3,G4").split(","):
    P,N=cloud(g); JOIN(g); hi=(N=="TEL-Gn")&(P[:,1]>2.5)&(np.abs(np.abs(P[:,0])-1.105)>.05); rb=(N=="GHR-Gn")&(np.abs(P[:,2])<1.5)&(P[:,1]>1.); full=cKDTree(P); low=cKDTree(P[~hi]); away=cKDTree(P[~(hi|rb)]); r={}
    def every(L,ways):
        o=[]
        for it in L:
            for t in it["at"]: o.append(dict(id=it["id"],at_=t,new=it.get("new",0),**ways(it,t)))
        return o
    r["things"]=every(V("things")[g],lambda it,t:run(full,t if not it.get("low") else [t[0],1.0,t[2]],STD)); r["floor_only"]=every(V("things")[g]+I["as_was"]["v"],lambda it,t:run(full,t if not it.get("low") else [t[0],1.0,t[2]],{}))
    r["as_was"]=every(I["as_was"]["v"],lambda it,t:run(low if it.get("lifts_down") else full,t,STD)); r["as_was_pole"]=every(I["as_was"]["pole"],lambda it,t:pole(low,body,B,CL,t,I)); r["pole"]=every(V("pole_things"),lambda it,t:pole(low,body,B,CL,t,I))
    r["top_lamps"]=[]
    for a,b in V("top_lamps"):
        u,w=run(away,a,HI),run(away,b,HI); r["top_lamps"].append(dict(id="row of top lamps",at_=a,**{k:(dict(u[k],end="inner") if u[k] else dict(w[k],end="rim") if w[k] else None) for k in bodies}))
    r["planted"]=every([dict(id="planted",at=V("planted")["things"])],lambda it,t:run(full,t,STD))+every([dict(id="planted for the pole",at=V("planted")["pole"])],lambda it,t:pole(low,body,B,CL,t,I)); res["rooms"][g]=r
    for k,v in r.items():
        bad=[(x["id"],x["at_"],b) for x in v for b in bodies if not x[b]]; print(g,k,len(v),"places; not reached:",len(bad),bad[:12] if k in("things","pole","top_lamps","planted") else "",flush=True)
# ---- the step: tipping, locks, strength
A=V("alloy"); L=V("lock"); F=V("push_N"); M=V("person_kg")[0]; G_=V("g"); tall,short=B["tall man"],B["short woman"]; W=.40
def tube(b,h,t): a=b*h-(b-2*t)*(h-2*t); return a,(b*h**3-(b-2*t)*(h-2*t)**3)/12/(h/2),(b*h**3-(b-2*t)*(h-2*t)**3)/12
def step(name,H,run_,top,stile,tread,W=.40,post_=(.030,.040,.003)):
    n=len(H); long=run_*(n-1)+top; a,Zs,Is=tube(*stile); at,Zt,It=tube(*tread); ap,Zp,_=tube(*post_); rail=math.hypot(H[-1],run_*(n-1)+.05); post=.95
    kg=A["rho"]*(2*rail*a+2*H[-1]*a+n*3*W*at+2*(long+W)*a+(2*.95+W)*ap)*1.15+4*.15   # slanted stiles, upright legs, three bars a tread, foot frame, hand post; 15% for brackets; four locks
    o=dict(kg=round(kg,1),long_m=round(long,2))
    for w,gg in G_.items():
        h=H[-1]+tall["sho"]; o.setdefault("tips_free_N",{})[w]=round(gg*(80+kg)*(W/2)/h,1)     # an 80 kg person on the top tread, step not locked
    h=H[-1]+tall["sho"]; up=(F*h-0)/W/2; o["lock_pull_N"]=round(up); o["lock_allow_N"]=round(2*math.pi*L["plate_r_m"]*L["core_m"]*L["core_shear_MPa"]*1e6/L["safety"]); o["lock_pull_rail_N"]=round(890*(H[-1]+.95)/W/2)
    P4=4*M*9.81; o["tread_MPa"]=round(P4*W/4/(3*Zt)/1e6,1); o["leg_MPa"]=round((P4/2)/a/1e6,1); o["leg_buckles_N"]=round(math.pi**2*A["E_GPa"]*1e9*Is/(H[-1]**2)); o["leg_load_N"]=round(P4/2)
    o["side_MPa"]=round((F*h/W)/a/1e6+F*.32/4/Zs/1e6,1); o["rail_post_MPa"]=round(890*.95/2/Zp/1e6,1); o["lock_break_N"]=round(2*math.pi*L["plate_r_m"]*L["core_m"]*L["core_shear_MPa"]*1e6); o["allow_MPa"]=A["fy_MPa"]*A["weld"]; return o
res["steps"]={"four treads":step("four",V("steps")["four treads"]["h"],.18,.28,(.025,.040,.002),(.030,.030,.002)),"two treads":step("two",V("steps")["two treads"]["h"],.20,.28,(.025,.040,.002),(.030,.030,.002)),"high step":step("high",V("high_step")["h"],.10,.30,(.030,.060,.0025),(.030,.030,.002),.52)}
# ---- lamp drivers in the cabinet
D=V("drivers"); C=V("cabinet_m"); E=json.load(open("/home/claude/e561w/final_E561.json"))["rooms"]; res["drivers"]={}; tot=0
for g in E:
    c=[x for x in E[g]["circuits"] if "LED" in x["what"]]; n=sum(math.ceil(x["kW"]/D["unit_kW"]-1e-9) for x in c); kw=sum(x["kW"] for x in c); vol=n*D["unit_kW"]*D["L_per_kW"]/1000; cab=C[0]*C[1]*C[2]; heat=kw*(1/D["eff"][0]-1); u=D["unit_kW"]*D["L_per_kW"]/1000; drop=max(x["drop"] for x in c)*(114/V("driver_out_V"))**2; amp=max(x["kW"]*1000/V("driver_out_V")/x["breaker"] for x in c)
    rows=math.floor((V("driver_rows_y")[1]-V("driver_rows_y")[0])/.14)+1; cols=math.floor(1.45/.17); tot+=n
    res["drivers"][g]=dict(circuits=len(c),units=n,kW=round(kw,1),kg=round(n*D["unit_kW"]*1000*D["kg_per_W"]),volume_share=round(vol/cab,3),with_converters=round(vol/cab+I["cabinet_m"]["used_share"],3),places_on_the_front=rows*cols,heat_kW=round(heat,2),air_m3_s=round(heat*1000/(V("room_air_kg_m3")*1005*V("air_rise_K")),2),worst_drop_pct=round(drop,2),amps_share_of_breaker=round(amp,2),least_light_left_when_one_fails=round(min(1-1/math.ceil(x["kW"]/D["unit_kW"]-1e-9) for x in c),2))
res["drivers_total"]=dict(units=tot,failures_500_sols=round(D["fail_500_sols"]*tot/D["units_then"],1),hours_500_sols=round(D["fail_500_sols"]*tot/D["units_then"]*D["swap_h"],1))
# ---- top lamps
q=[x for x in E["G4"]["circuits"] if "LED" in x["what"]]; top=max(x["kW"] for x in q)/2; row=top*V("lamp_kg_kW"); res["top_lamps"]=dict(rows=8,modules=64,row_kg=round(row,1),module_kg=round(row/8,1),pull_N={w:round(row*V("friction")*gg,1) for w,gg in G_.items()},fall_as_on_Earth_m={w:round(2.4*gg/9.81,2) for w,gg in G_.items()},low_step_fall_as_on_Earth_m={w:round(1.2*gg/9.81,2) for w,gg in G_.items()},failures_a_room_500_sols=round(46*.75*2e-6*12330*8/36,2))
json.dump(res,open(out,"w"),indent=1); print(json.dumps({k:res[k] for k in ("steps","drivers","drivers_total","top_lamps")},indent=1))
