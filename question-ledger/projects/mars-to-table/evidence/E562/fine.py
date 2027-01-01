import pickle,sys,os,place562 as P,pick562 as K
g=sys.argv[1]; R=P.Room(g); new={}
for a in R.L:
    if a.kind=="fire": new[a.name]=[c for q in K.corners(a) for c in R.cands(a,(),.009,[(q[0]-.40,q[0]+.40)])]
D=pickle.load(open(f"cand_{g}.pkl","rb"))
for n,w in new.items():
    C={round(float(c[0]),4):c for c in D["lines"][n]["C"]}; k=len(C)
    for c in w: C.setdefault(round(float(c[0]),4),(float(c[0]),float(c[1]),c[2],int(c[3]),float(c[4]),c[5]))
    D["lines"][n]["C"]=[C[k_] for k_ in sorted(C)]; print(g,n,k,"->",len(C))
pickle.dump(D,open(f"cand_{g}.tmp","wb")); os.replace(f"cand_{g}.tmp",f"cand_{g}.pkl")
