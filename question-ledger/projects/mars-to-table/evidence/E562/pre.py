import sys, numpy as np, json, time; import firm562 as F
for g in sys.argv[1:]:
    t=time.time(); P,N,n=F.points(g,c=.018,v=.016); np.savez(f"/home/claude/e562w/pts_{g}.npz",P=P,N=N); json.dump(n,open(f"/home/claude/e562w/pts_{g}.json","w")); print(g,len(P),round(time.time()-t),flush=True)
