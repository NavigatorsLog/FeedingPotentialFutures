"""E-566 rules 4, 5, 7, 8, 9: air round the digester, arrestor, food, floor, weight. python3 check566.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,math,sys,io,contextlib,re
I={k:v["v"] for k,v in json.load(open("inputs_E566.json")).items() if k!="_about"}; D=json.load(open("digester.json")); EV='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/'; O={}
# 4 air: inside of the box less everything in it
X0,X1,Y0,Y1,Z0,Z1=-3.325,-1.83,0,2.71,.815,2.175; V=(X1-X0)*(Y1-Y0)*(Z1-Z0); r=I["BR-C1"]["r"]; dig=math.pi*r*r*1.91+2*(2/3)*math.pi*r*r*.25; inn=0.
for e in D["parts"]:
    c=e[4:7]
    if not(X0<c[0]<X1 and Y0<c[1]<Y1 and Z0<c[2]<Z1) or e[1] in("EN-C1-03","BR-C1"): continue
    inn+=e[7]*e[8]*e[9] if e[0]=="b" else math.pi*((e[7]+e[10])/2)**2*e[8]
air=V-dig-inn; q0,q1=I["extraction_m3_h"]; gas=I["biogas_peak_m3_h"]; ms=I["methane_share"]; up=8.8/7.33
O["air"]=dict(box_m3=V,digester_m3=dig,small_things_m3=inn,free_m3=air,changes_h=[q0/air,q1/air],leak_methane_share=[gas*ms/q0,gas*up*ms/q1],limit=I["lean_limit"]*I["lean_share"],leak_h2s_ppm=[h*gas/q0 for h in I["h2s_ppm"]]); O["air"]["pass"]=q0/air>=I["air_changes"] and max(O["air"]["leak_methane_share"])<=O["air"]["limit"]
# 5 arrestor: pipe from its lower face to the wall of the burner box, then to the burner [CL: 0.25 m inside]
p=next(l for l in D["lines"] if l[0]=="OG-C1-02c")[4]; L=sum(math.dist(a,b) for a,b in zip(p,p[1:]))/1000+.25; lim=I["arrestor_LD"]*I["og_pipe_mm"]/1000
OLD=math.dist((-2.58,2.5,1.71),(-2.58,2.72,2.01))+math.dist((-2.58,2.72,2.01),(-1.22,2.72,1.86))+1.12+.25; O["arrestor"]=dict(pipe_m=L,limit_m=lim,widths=L/I["og_pipe_mm"]*1000,**{"planted: before the scrubber, old pipe, m":OLD,"planted fails":OLD>lim}); O["arrestor"]["pass"]=L<=lim
# 7 food
S=re.search(r"const BACK = ([\d.]+)",open("/home/claude/e502_walk/src/commons.js").read()); back=float(S[1])+6.2; upm=.55*2.3*((3.76-.57)+2*1.45+2.085+1.55); was=.55*2.3*(4.31+3*1.45+2.085+1.55); fr=22.570596; b=back*I["food_back_m3_per_m"]
O["food"]=dict(check_upstairs_before_m3=was,upstairs_m3=upm,front_m3=fr,back_m=back,back_m3=b,total_m3=upm+fr+b,need_m3=I["food_m3"]); O["food"]["spare_m3"]=O["food"]["total_m3"]-I["food_m3"]; O["food"]["pass"]=O["food"]["spare_m3"]>=0
# 8 floor: E-537's frame, its stronger beams at the digester
import os; cwd=os.getcwd(); os.chdir(EV+"E537"); sys.argv=["x",EV+"E503","/tmp/e537_x.json"]; src=open("run_E537.py").read(); G={"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,"run_E537.py","exec"),G)
os.chdir(cwd); E,sl,ver,full,one=G["E"],G["slice_"],G["verdict"],G["full"],G["one"]; strong=dict(E.ibeam(.10,.08,.004,.003)) if 0 else None
fl=lambda x0,x1,kg:[x0,x1,kg]; boxkg=I["walls_kg_m2"]*2*(1.5+1.4)*2.7/1.4
SL={"z 1.5, digester, box, nitrifier, hopper":[fl(-3.23,-1.93,2300),fl(-3.35,-1.80,boxkg+40),fl(-1.79,-1.40,110),fl(-1.37,-.64,560*.545/.73),fl(.36,.96,120),fl(2.84,3.44,250)],
"z 2.5, edge of nitrifier and mushrooms":[fl(-3.23,-1.93,2300*.15),fl(-1.37,-.64,560*.185/.73),fl(-3.44,-.60,350),fl(.36,1.06,180),fl(2.84,3.44,250)],
"z 0.5, burner, press":[fl(-3.40,-2.55,I["TOX-C1"]["kg"]*.765/.9+30),fl(-1.035,-.669,(I["PR-C1"]["kg"]+60)*.744/1.22),fl(-3.23,-1.93,2300*.09),fl(.36,.96,250),fl(2.64,3.44,300)],
"z -0.5, ash tank, bottle, racks":[fl(-3.40,-2.84,369*.45+20),fl(-2.54,-1.98,I["TK-RN-C1"]["kg"]),fl(-1.96,-1.72,65),fl(-1.035,-.669,70),fl(2.0,3.0,250)]}
O["floor"]={}
for n,l in SL.items():
    for site,g in(("Earth",9.81),("Mars",3.71),("Moon",1.62)):
        for bn,bm,xp in(("usual beam, two posts",None,(-1.075,1.075)),("beam 100 x 80, one more post",dict(h=.10,b=.08),(-2.58,-1.075,1.075))):
            k={} if bm is None else dict(beam=next(x for x in [E.ibeam(.10,.08,t,w) for t,w in((.003,.002),(.004,.002),(.004,.003),(.005,.003),(.006,.003),(.006,.004))] if x))
            r=ver(sl(l,one,g,xp=xp,**k),site); O["floor"][f"{n} | {site} | {bn}"]={q:(round(v,1) if isinstance(v,float) else v) for q,v in r.items()}
# 9 weight
kg=dict(box=round(I["walls_kg_m2"]*2*(1.5+1.4)*2.7+I["walls_kg_m2"]*1.5*1.4,0),press=I["PR-C1"]["kg"]+25,ash_tank=25,ash_tank_water=190,hopper=I["hopper of BR-C1"]["kg"],scrubber=I["SCR-C1"]["kg"],catalyst=I["CAT-C1"]["kg"],sorbent=I["SB-C1"]["kg"],arrestors=I["FA"]["kg"]+I["FA-C1-02"]["kg"],fans=I["FN-C1-02"]["kg"]+3,pumps=3*8,filters=I["F-RN-C1"]["kg"]*2,mill_cleaner=I["F-DX-C1"]["kg"],explosion_stop=8,bottle=65,grease_filter=12,kit=I["KIT-CO2-C1"]["kg"],extinguisher=8,vents=5*9+20,valves=32*1.5,cutter_sheller=18)
lk=0.
for t,p,m,r,P,b in D["lines"]: l=sum(math.dist(a,c) for a,c in zip(P,P[1:]))/1000; w={"duct":.0008}.get(m,.0012); lk+=l*2*math.pi*r/1000*w*7900*(1.1)
kg["pipes and ducts, steel"]=round(lk,0); O["weight"]=dict(kg=kg,sum_t=sum(kg.values())/1000,of_it_water_t=.19,already_counted="nitrifier, digester and burner stand in other lines of the register")
json.dump(O,open(sys.argv[2] if 0 else "check_E566.json","w"),indent=1,default=float)
for k in("air","arrestor","food"): print(k,{a:(round(b,4) if isinstance(b,float) else b) for a,b in O[k].items()})
for k,v in O["floor"].items(): print(k,v)
print(O["weight"])
