"""E-562: looks for places again on named lines and puts them into cand_ROOM.pkl. python3 redo.py ROOM PREFIX,PREFIX [lo-hi]. AI safety gate not yet passed; human review required (DR-25)."""
import pickle,sys,time,place562 as P
g=sys.argv[1]; pre=sys.argv[2].split(","); t0=time.time(); D=pickle.load(open(f"cand_{g}.pkl","rb")); R=P.Room(g)
for a in R.L:
    if not any(a.name.startswith(q) for q in pre): continue
    r=D["lines"][a.name]; C={c[0]:c for c in r["C"]}; n=len(C); zone=[(0,a.len)] if a.kind!="half loop" else None
    if a.part[:2]=="SV": zone=[(0.,4.2),(a.len-4.,a.len)]
    if a.kind=="half loop": C={}
    C={k:c for k,c in C.items() if c[3]<0 or R.F[c[3]][0]!="own rail" or R.lo[c[3]][1]<2}
    if a.part=="SV-W" and R.names[R.N[R.T.query(a.P[-1])[1]]].startswith("A-Gn") or a.part=="SV-W" and "CO2" in a.name: r["ends"]=[r["ends"][0],"machine"]   # the CO2 pipe ends in a boss on the air duct
    new=R.cands(a,(),.03 if a.kind=="half loop" else .05,zone)
    if a.kind=="fire": new+=R.cands(a,(),.017,[(0,1.3),(a.len-1.3,a.len)])
    for c in new: C[round(float(c[0]),4)]=(float(c[0]),float(c[1]),c[2],int(c[3]),float(c[4]),c[5])
    r["C"]=[C[k] for k in sorted(C)]; us=[0.]+[c[0] for c in r["C"]]+[a.len]; print(g,a.name,n,"->",len(C),"largest gap",round(max(y-x for x,y in zip(us,us[1:])),2),"span",r["span"],round(time.time()-t0),flush=True)
D["rails"], D["F"] = P.RAILS, R.F
pickle.dump(D,open(f"cand_{g}.pkl","wb"))
