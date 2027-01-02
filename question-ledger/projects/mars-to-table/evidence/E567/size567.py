"""E-567 rules 2, 3, 4, 7 and the choice: size, drop, fill, halves, votes, light circuits, weight and heat of every cable. python3 size567.py ROUTES_O.json ROUTES_U.json OUT.json [plant]   AI safety gate not yet passed; human review required (DR-25)."""
import json,math,sys
EV="/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; I1=json.load(open(EV+"E561/inputs_E561.json")); A3=json.load(open(EV+"E561/inputs_A3.json")); I=json.load(open("inputs_E567.json")); M=json.load(open("inputs_E567_A1.json")); v=lambda k:I1[k]["v"]; w=lambda k:I[k]["v"]; m1=lambda k:M[k]["v"]
AMP=dict(v("copper_75C_A"),**m1("copper_75C_A")); OHM=dict(v("ohm_km"),**m1("ohm_km")); GM=dict(v("copper_g_m"),**m1("copper_g_m")); OD=dict(v("cable_od_mm"),**m1("cable_od_mm")); BRK=v("breakers_A")+m1("breakers_A"); G=list(AMP); HEAT=w("heat_t_per_kW"); SL=m1("slack")
def size(kW,L,ph=0,duty=1.,thin=0,most=3.):   # ph 0: dc 114 V; 1: 230 V; 3: 400 V
    U=v("volt") if ph==0 else w("volt_ac")["one" if ph==1 else "three"]; pf=1 if ph==0 else w("power_factor"); a=kW*1000/(U*pf*(math.sqrt(3) if ph==3 else 1)); b=next(x for x in BRK if x>=1.25*a-1e-9); f=math.sqrt(3) if ph==3 else 2; n={0:2,1:3,3:5}[ph]
    drop=lambda g:f*L*OHM[g]/1000*a*pf/U*100; ok=lambda g:AMP[g]*v("air_factor")>=b and v("small_max_A").get(g,1e9)>=b and drop(g)<=most; kg=lambda g:L*n*GM[g]*v("insul_factor")/1000; loss=lambda g:(3 if ph==3 else 2)*L*OHM[g]/1000*a*a
    S=[i for i,g in enumerate(G) if ok(g)]; i=min(S,key=lambda i:kg(G[i])/1000+duty*loss(G[i])/1000*HEAT); i=max(0,i-thin); g=G[i]; return dict(A=round(a,1),breaker=b,AWG=g,drop=round(drop(g),2),ok=ok(g),kg=round(kg(g),2),loss_W=round(loss(g),1),od_mm=round(OD[g]*{0:1,1:1.12,3:1.35}[ph],1),cores=n)
DUTY=m1("duty")
def whole(R,S,thin=0,moved=None,onelight=False):
    P=json.load(open("places_E567.json")); C={}; T=R["trays"]; run=R["cables"]; kind=lambda k:P[k]["kind"]
    for k,p in P.items():
        if k=="E-GAL-C1": continue   # drawn with the inverter
        r=run.get(k); t=(moved or {}).get(k,p["tray"]); ln=lambda q:sum(math.dist(a,b) for a,b in zip(q,q[1:])); lk=R.get("link",{})
        if k=="INV-GAL-C1": e=run.get("E-GAL-C1"); t="R"; L=SL*(m1("fallback_m")["INV-GAL-C1 in the kitchen"] if S=="S1" or not e else e["drop"]+ln(lk["E-GAL-C1"]["way"])+12.0); LK=SL*(ln(lk["INV-GAL-C1"]["way"])+.4 if "INV-GAL-C1" in lk else m1("link_m"))
        else: L=(r["in_tray"]+r["drop"])*SL
        if k=="INV-GAL-C1":
            if S=="S1": C[k]=dict(size(w("galley_most_kW")/(1-w("inverter_loss")),L,0,DUTY[k]),tray=t,L=round(L,1),section="N")
            else: C["INV-GAL-C1 dc link"]=dict(size(w("galley_most_kW")/(1-w("inverter_loss")),LK,0,DUTY[k]),tray=None,L=round(LK,1),section="N"); C["E-GAL-C1 400 V"]=dict(size(w("galley_most_kW"),L,3,DUTY[k]),tray=t,L=round(L,1),section="N")
        elif kind(k) in("dc","both","light"): C[k]=dict(size(p["kW"],L,0,DUTY.get(k,DUTY["rest"])),tray=t,L=round(L,1),section={"both":"A or B"}.get(kind(k),"N"))
        elif kind(k)=="ac": C[k]=dict(size(p["kW"],L,int(p["group"]),DUTY["kitchen"],thin=thin if k=="DW-C1" else 0),tray=t,L=round(L,1),section="kitchen")
        else: C[k]=dict(signal=True,tray=t,L=round(L,1),kg=round(L*v("signal_cable")["g_m"]/1000,3),od_mm=v("signal_cable")["od_mm"],loss_W=0,ok=True,drop=0)
    if moved and "section B" in moved: C["section B"]=dict(size(1.,12.),tray=moved["section B"],L=12,section="B")
    C["A to the left cabinet"]=dict(size(1.02,m1("cross_m")*SL),tray=None,L=round(m1("cross_m")*SL,1),section="A")
    fill={}
    for t in [t for t in T if not T[t].get("of")]:
        q=[c for c in C.values() if c["tray"]==t]; pw=sum(math.pi/4*(c["od_mm"]/10)**2 for c in q if not c.get("signal")); sg=sum(math.pi/4*(c["od_mm"]/10)**2 for c in q if c.get("signal"))
        def wid(a): return 0 if a==0 else next(x for x in m1("half_widths_mm") if x*.3>=a/(1-v("tray_free")))   # NEC 392.22(A) as in E-561: 30 cm2 of cable in a tray 100 mm wide
        W=wid(pw/1)+wid(sg/1); ln=sum(math.dist(a,b) for a,b in zip(T[t]["way"],T[t]["way"][1:])); fill[t]=dict(power=sum(not c.get("signal") for c in q),signals=sum(bool(c.get("signal")) for c in q),power_cm2=round(pw,1),signal_cm2=round(sg,1),width_mm=W,m=round(ln,1),kg=round(ln*m1("tray_extra")*(m1("tray_kg_m_per_100mm")*max(W,50)/100+(m1("wall_kg_m") if pw and sg else 0)),1))
    for t in [t for t in T if T[t].get("of")]:   # the channels that go down: is their width enough for what leaves there?
        q=[C[k if k!="E-GAL-C1" else "E-GAL-C1 400 V"] for k,r in run.items() if r.get("leaves")==t and (k in C or "E-GAL-C1 400 V" in C)]; q+=[C["E-GAL-C1 400 V"]] if t=="R-inverter" and "E-GAL-C1 400 V" in C else []; pw=sum(math.pi/4*(c["od_mm"]/10)**2 for c in q if not c.get("signal")); sg=sum(math.pi/4*(c["od_mm"]/10)**2 for c in q if c.get("signal")); ln=sum(math.dist(a,b) for a,b in zip(T[t]["way"],T[t]["way"][1:])); W=1000*T[t]["w"]; fill[t]=dict(power=sum(not c.get("signal") for c in q),signals=sum(bool(c.get("signal")) for c in q),power_cm2=round(pw,1),signal_cm2=round(sg,1),width_mm=round(W) if W*.3*(1-v("tray_free"))>=pw+sg else 999,m=round(ln,1),kg=round(ln*m1("tray_extra")*(m1("tray_kg_m_per_100mm")*max(W,50)/100+(m1("wall_kg_m") if pw and sg else 0)),1))
    votes=[[P[k]["tray"] if k not in(moved or {}) else moved[k] for k in g] for g in w("votes")+w("pairs")]; lg={}
    for k,p in P.items():
        if p["kind"]=="light": lg.setdefault("all" if onelight else p["group"].split()[0]+("" if onelight else " "+p["group"].split()[1]),[]).append(k)
    LW={k:l["W"] for k,l in json.load(open("lamps_E567.json")).items()}; tot={r:sum(LW[k] for k in LW if (not 10<int(k[-2:])<17)==(r=="room")) for r in("room","cellar")}
    dark={g:max(round(sum(LW[k] for k in ks if (not 10<int(k[-2:])<17)==(r=="room"))/tot[r],2) for r in tot) for g,ks in lg.items()}
    sec={}
    for c in C.values(): sec.setdefault(c["tray"],set()).add(c.get("section"))
    R_={"R2 size":all(c["ok"] for c in C.values()),"R2 5% in all":max((C[k]["drop"] for k in C if C[k].get("section")=="kitchen"),default=0)+(C.get("E-GAL-C1 400 V") or C.get("INV-GAL-C1") or {"drop":0})["drop"]<=5,"R3 fill":all(f["width_mm"]<=m1("widest_mm") for f in fill.values()),"R4 halves":not any({"N","B"}<=s or {"A","B"}<=s for s in sec.values()),"R4 votes":all(len(set(g))==len(g) for g in votes),"R7 light":max(dark.values())<=w("half_light")}
    sk=w("sensor_kg"); n=lambda f:sum(1 for p in P.values() if p["body"] and f(p)); kg=dict(power=sum(c["kg"] for c in C.values() if not c.get("signal")),signals=sum(c["kg"] for c in C.values() if c.get("signal")),trays=sum(f["kg"] for f in fill.values()),sensors=sk["detector"]*n(lambda p:p["kind"]=="signal"),sockets=sk["socket"]*n(lambda p:p["kind"]=="ac")); loss=sum(c["loss_W"] for c in C.values())
    ks=[c for k,c in C.items() if c.get("section")=="kitchen"]; most=sum(c["loss_W"] for c in C.values() if c.get("section")!="kitchen")+sum(sorted((c["loss_W"] for c in ks),reverse=True)[:3])
    return dict(rules=R_,PASS=all(R_.values()),kg={k:round(x,1) for k,x in kg.items()},total_kg=round(sum(kg.values()),1),loss_W_everything_on=round(loss),loss_W_at_most=round(most),equal_kg=round(sum(kg.values())+most/1000*HEAT*1000,1),dark=dark,fill=fill,worst_drop=sorted(((c["drop"],k,c["AWG"]) for k,c in C.items() if not c.get("signal")),reverse=True)[:4],cables=C)
if __name__=="__main__":
    P0=json.load(open("places_E567.json"))
    O,U=[json.load(open(f)) for f in sys.argv[1:3]]; out={"_about":"E-567. AI safety gate not yet passed; human review required (DR-25).","options":{}}
    for a,R in(("O",O),("U",U)):
        for s in("S1","S2"): out["options"][s+a]=whole(R,s)
    out["planted"]={"section B in the tray of normal power":not whole(O,"S2",moved={"section B":"R"})["rules"]["R4 halves"],"dishwasher cable two sizes too thin":not whole(O,"S2",thin=2)["rules"]["R2 size"],"one light circuit for the whole room":not whole(O,"S2",onelight=True)["rules"]["R7 light"],"two of three smoke detectors in one tray":not whole(O,"S2",moved={"AT-C1-416":P0["AT-C1-415"]["tray"]})["rules"]["R4 votes"]}
    json.dump(out,open(sys.argv[3],"w"),indent=1)
    for k,x in out["options"].items(): print(k,x["PASS"],x["kg"],x["total_kg"],"kg; heat at most",x["loss_W_at_most"],"W; equal",x["equal_kg"],x["worst_drop"][:3],[r for r,b in x["rules"].items() if not b])
    print(out["planted"]); print({k:(f["width_mm"],f["power"],f["signals"],f["power_cm2"],f["signal_cm2"]) for k,f in out["options"]["S2O"]["fill"].items()},out["options"]["S2O"]["dark"])
