"""E-566 rule 8, A4: what holds the floor under the digester now that the nitrifier, the box and the hopper are counted? python3 floor566.py   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,io,contextlib,os
EV='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/'; cwd=os.getcwd(); os.chdir(EV+"E537"); sys.argv=["x",EV+"E503","/dev/null"]; G={"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("run_E537_A1.py").read().split("# 3 way out")[0],"r","exec"),G)
os.chdir(cwd); E,sl,ver,full,one,beam,post,RC,A0,HC=[G[k] for k in("E","slice_","verdict","full","one","beam","post","RC","A0","HC")]; import math
W=6.0*2*(1.5+1.4)*2.7/1.4+40
def L(nit,box,old=False): return [[-3.23,-1.93,2300],[.36,.96,120],[2.84,3.44,250]]+([] if old else [[-3.35,-1.80,box],[-1.79,-1.40,110*1.0],[-1.37,-.64,nit]])
CASES={"E-537, as it was judged":L(0,0,True),"E-537 with the nitrifier it left out":[[-3.23,-1.93,2300],[.36,.96,120],[2.84,3.44,250],[-1.585,-.855,560*.35/.73],[-1.67,-.77,150*.85/.85]],"now":L(560*.545/.73,W)}
S=(("Earth",9.81),("Mars",3.71),("Moon",1.62)); LIFT=[("no cellar",[]),("cellar full",full),("full, back row",one)]; O={}
def runs(c,xp,b): return {f"{s} | {n}":ver(sl(c,k,g,xp=xp,beam=b),s) for s,g in S for n,k in LIFT}
def show(r): f=[k for k,v in r.items() if v["fails"]]; w=max(r.values(),key=lambda v:v["beam_MPa"]); return dict(fails=f,beam_max_MPa=round(float(w["beam_MPa"]),1),ring_max_MPa=round(max(float(v["ring_MPa"]) for v in r.values()),1),sag_Mars_mm=round(max(float(v["sag_mm"]) for k,v in r.items() if "Mars" in k),1),post_kN=round(max(float(v["post_kN"]) for v in r.values()),1))
b537=E.ibeam(.10,.08,.005,.002); P3=(-2.58,-1.075,1.075); P4=(-2.58,-1.80,-1.075,1.075)
for n,c in CASES.items(): O[n]=dict(show(runs(c,P3,b537)),beam="100 x 80 x 5/2",posts=P3); print(n,O[n],flush=True)
O["now, one more post at 1.80"]=dict(show(runs(CASES["now"],P4,b537)),beam="100 x 80 x 5/2",posts=P4); print("4 posts",O["now, one more post at 1.80"],flush=True)
def search(c,xp,hmax):
    n=0
    for b in E.BEAMS:
        if b["h"]>hmax+1e-6 or b["A"]<b537["A"]*.8 or b["h"]<.0799: continue
        n+=1
        if ver(sl(c,one,9.81,xp=xp,beam=b),"Earth")["fails"] or ver(sl(c,one,3.71,xp=xp,beam=b),"Mars")["fails"]: continue
        r=runs(c,xp,b); s=show(r)
        if not s["fails"]: return dict(s,beam=" x ".join(str(round(1000*b[k],1)) for k in("h","b","tf","tw")),kg_m=2700*b["A"],posts=xp)
    return dict(fails=["none of %d passes"%n])
for n,xp in(("three posts, stronger beam",P3),("four posts, beam searched",P4),("two posts under the digester",(-3.05,-2.10,-1.075,1.075))): O[n]=search(CASES["now"],xp,.1201); print(n,O[n],flush=True)
json.dump(O,open("floor_E566.json","w"),indent=1,default=float)
for n,xp in(("four posts, at most 100 mm high",P4),("three posts, at most 100 mm high",P3)): O[n]=search(CASES["now"],xp,.1001); print(n,O[n],flush=True)
json.dump(O,open("floor_E566.json","w"),indent=1,default=float)
