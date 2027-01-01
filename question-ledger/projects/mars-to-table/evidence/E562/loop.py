"""E-562: choose, judge, refuse what fails, choose again. python3 loop.py ROOM [START]. AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,subprocess,re,os,time
g=sys.argv[1]; rf=f"refused_{g}.json"; R=json.load(open(rf)) if os.path.exists(rf) else {g:{}}; t0=time.time(); k0=int(sys.argv[2]) if len(sys.argv)>2 else 0
for k in range(k0,k0+7):
    json.dump(R,open(rf,"w")); a=subprocess.run(["python3","pick562.py",g,f"q_{g}.json",rf,str(562+k)],capture_output=True,text=True).stdout; over=[x.strip()[:420] for x in a.splitlines() if "over:" in x]
    b=subprocess.run(["python3","judge562.py",f"jd_{g}.json",f"q_{g}.json"],capture_output=True,text=True); J=json.load(open(f"jd_{g}.json"))[g]
    print(f"== {g} round {k} seconds {time.time()-t0:.0f}:",b.stdout.splitlines()[0] if b.stdout else b.stderr[-300:],"| sums over:",len(over),flush=True); [print("   ",x) for x in over]
    for x in J["bad"][:14]+J["too_far_apart"]: print("   ",x)
    sys.stdout.flush()
    if J["pass"] and not over: print("DONE",g); break
    for n,role,who,mm,at in J["bad"]:
        if " @ " in n:
            l,u=n.rsplit(" @ ",1); Y=json.load(open(f"q_{g}.json")); h=[h["u"] for q in Y["lines"] if q["line"]==l for h in q["holds"] if abs(h["u"]-float(u))<.006]; h=[v+w for v in h for w in (-.03,-.01,0,.01,.03)]; R[g].setdefault(l,[]).extend(h)
    for x in over:   # a hold that is pushed too hard is refused too
        m=re.search(r"\(\('([^']+)', ([\d.]+)\), \(([\d.]+)",x)
        if m and not x.startswith("over: [("): R[g].setdefault(m[1],[]).extend([float(m[2])+w for w in (-.02,-.01,0,.01,.02)])
