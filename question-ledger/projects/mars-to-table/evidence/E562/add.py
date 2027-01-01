import pickle,sys,os,json,place562 as P
g,name,z=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]); R=P.Room(g); a=next(x for x in R.L if x.name.startswith(name)); w=R.cands(a,(),.007,[tuple(q) for q in z])
D=pickle.load(open(f"cand_{g}.pkl","rb")); C={round(float(c[0]),4):c for c in D["lines"][a.name]["C"]}; k=len(C)
for c in w: C.setdefault(round(float(c[0]),4),(float(c[0]),float(c[1]),c[2],int(c[3]),float(c[4]),c[5]))
D["lines"][a.name]["C"]=[C[q] for q in sorted(C)]; pickle.dump(D,open(f"cand_{g}.tmp","wb")); os.replace(f"cand_{g}.tmp",f"cand_{g}.pkl"); print(g,a.name,k,"->",len(C),[q for q in sorted(C) if any(x<=q<=y for x,y in z)])
