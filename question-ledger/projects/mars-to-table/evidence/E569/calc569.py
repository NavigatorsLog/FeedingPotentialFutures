"""E-569 sums: warm panels and pumpless loop, small tanks, water left, standby cold. python3 calc569.py inputs_E569.json results_calc.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,math,numpy as np
I=json.load(open(sys.argv[1])); V=lambda k:I[k]["v"]; R={}
G=V("glycol50"); gp=lambda k,t:float(np.interp(t,G["T"],G[k])); mu=lambda t:float(np.exp(np.interp(t,G["T"],np.log(G["mu"]))))
def face(Ts,Ta,H,g):
    Tf=(Ts+Ta)/2+273.15; p=V("pressure_kPa")*1000; rho=p/(286*Tf); m=1.716e-5*(Tf/273.15)**1.5*(273.15+111)/(Tf+111); k=.0241*(Tf/273.15)**.82; cp=1006; nu=m/rho; al=k/(rho*cp); Pr=nu/al
    Ra=g/Tf*abs(Ts-Ta)*H**3/(nu*al); Nu=(.825+.387*Ra**(1/6)/(1+(.492/Pr)**(9/16))**(8/27))**2; hr=V("emissivity")*5.67e-8*((Ts+273.15)**2+(Ta+273.15)**2)*(Ts+Ta+546.3); return Nu*k/H,hr
P=V("panel_m"); A=2*P["length"]*P["height"]*P["count"]; D=V("pipe"); s=math.pi*D["bore_m"]**2/4; n=P["count"]
def give(Tm,g): hc,hr=face(Tm,V("room_C"),P["height"],g); return (hc+hr)*A*V("fin_efficiency")*(Tm-V("room_C")),hc,hr
def loop(Q,g):
    lo,hi=V("room_C")+.01,95
    for _ in range(80):
        m=(lo+hi)/2
        if give(m,g)[0]<Q: lo=m
        else: hi=m
    Tm=(lo+hi)/2; best=None
    a,b=.05,60.   # spread hot minus cold
    for _ in range(80):
        d=(a+b)/2; M=Q/(gp("cp",Tm)*d)/n; v=M/(gp("rho",Tm)*s); drive=(gp("rho",Tm-d/2)-gp("rho",Tm+d/2))*g*V("rise_m"); fr=0
        for T in(Tm-d/2,Tm+d/2):
            Re=gp("rho",T)*v*D["bore_m"]/mu(T); f=64/Re if Re<2300 else .316/Re**.25; fr+=(f*D["run_m_each_way"]/D["bore_m"]+D["minor_K"]/2)*gp("rho",T)*v*v/2
        if drive>fr: b=d
        else: a=d
    hc,hr=give(Tm,g)[1:]; return dict(mean_C=round(Tm,1),hot_C=round(Tm+d/2,1),cold_C=round(Tm-d/2,1),flow_kg_s_each=round(M,3),speed_m_s=round(v,3),push_Pa=round(drive,1),Re=round(Re),h_air=round(hc,2),h_glow=round(hr,2))
g=V("g"); R["panel_face_m2"]=round(A,1); R["heater"]={k:loop(q*1000,g[k.split()[0]]) for k,q in V("heat_kW").items()}; A0=A; A=A*I.get("moon_share",{"v":1})["v"]; R["heater_moon_short"]=loop(V("heat_kW")["Moon need"]*1000,g["Moon"]); A=A0; R["heater_ok"]={k:v["hot_C"]<=V("hot_limit_C") for k,v in R["heater"].items()}
half=dict(P); R["control_half_the_panels"]={}; A0=A; A=A/2; R["control_half_the_panels"]=loop(V("heat_kW")["Mars burner"]*1000,g["Mars"]); A=A0
pipe_L=2*n*D["run_m_each_way"]*s*1000; pan_L=P["length"]*P["height"]*n*1.5; box_L=6; L=pipe_L+pan_L+box_L; ex=L*(gp("rho",10)/gp("rho",V("hot_limit_C"))-1); R["glycol"]=dict(litres=round(L),grows_L=round(ex,1),tank_L=round(1.5*ex+2,1))
w=V("water_rho"); pc=V("loop_kPa"); R["expansion"]={}
for r,l in V("loop_L").items():
    grow=l*(w["2"]/w["45"]-1); spare=l*V("leak_margin"); pa=V("pressure_kPa"); p1,p2=pc["charge"]+pa,pc["relief"]*.9+pa; gas=grow*p2/(p2-p1); R["expansion"][r]=dict(grows_L=round(grow,2),spare_L=round(spare,1),gas_L=round(gas,1),tank_L=round(gas+spare+1,1))
R["catch_L"]=dict(need=round(max(V("loop_L").values())*.10,1),why="a tenth of the biggest half loop [CL]: ten times what a warm-up pushes out; then LS in it alarms")
q=V("panels"); left=q["all_L"]*(q["count"]-2)/q["count"]; R["water_left_L"]=round(left); R["water_ok"]={k:left>=v for k,v in q["need_L"].items()}; left3=q["all_L"]*(q["count"]-4)/q["count"]; R["control_four_panels_out"]={k:left3>=v for k,v in q["need_L"].items()}
S=V("standby"); U=S["wrap_k"]/S["wrap_m"]; loss=U*S["box_m2"]*(S["room_C"]-S["mars_C"]); R["standby"]=dict(loss_W_Mars=round(loss),tie_W_K_for_0C=round(U*S["box_m2"]*(0-S["mars_C"])/S["room_C"],1),untied_box_C=S["mars_C"],glycol_freezes_C=G["freezes_C"])
R["lioh_L"]=round(V("lioh")["kg"]/V("lioh")["bulk_kg_L"],1)
json.dump(R,open(sys.argv[2],"w"),indent=1); print(json.dumps(R,indent=1))
