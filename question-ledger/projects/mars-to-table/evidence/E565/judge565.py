import sys; A_=sys.argv[:]; sys.argv=["x"]; exec(open("fine.py").read().split('if __name__')[0]); L0=lamps(A_[2]); RES={}; import ast
for CROPS in (True,):
    for g in ("G1","G2","G3","G4"):
        shapes(g); SF,T,W=fixed(A_[1],g); SL=small(np.concatenate([T,PO["rest lifts"]])); q,b=points(PP,g); L=[l for l in L0 if l[0]==g]; A=light(SL,L,q,b); v=verdict(A); E,M=full(SL,L,q,b); U=under(q,b); E=np.where(U,99,E); D=np.where(U,99,E-M); bad=(E.min(-1)<1.1)|(D.min(-1)<.55)
        i=np.unravel_index(E.argmin(),E.shape); j=np.unravel_index(D.argmin(),D.shape); nm=lambda i:[float(XS[i[1]]),float(list(SH)[i[0]][0]),float(ZS[i[2]]),list(SH)[i[0]][1]]; RES[g]=dict(rest=v,places=int(bad.size),places_failing=int(bad.sum()),least=round(float(E.min()),2),least_robot=nm(i),least_point=q[i[3]].round(2)[[0,2]].tolist(),one_dead=round(float(D.min()),2),dead_robot=nm(j),dead_point=q[j[3]].round(2)[[0,2]].tolist(),average=round(float(np.where(U,0,E).sum((-1)).__truediv__((~U).sum(-1)).min()),1),ratio=round(float((np.where(U,0,E).max(-1)/E.min(-1)).max()),1))
        for k in ('least','one_dead','average','ratio'): print(g,k,RES[g][k],end=' | ')
        print('crops' if CROPS else 'no crops',g,v,'| robot places failing',int(bad.sum()),'points',int(((E.min((0,1,2))<1.1)|(D.min((0,1,2))<.55)).sum()),'masts',sum(w.startswith('TEL') for w in W),'crop tris',sum(w.startswith('crop') for w in W))

if len(A_)>3: json.dump(RES,open(A_[3],'w'),indent=1); [json.dump({g:r[k] for g,r in RES.items()},open(o,'w')) for k,o in (('least_robot','pose_least.json'),('dead_robot','pose_dead.json'))]
