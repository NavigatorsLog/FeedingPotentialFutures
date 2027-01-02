"""E-565 A4: which points of the floor lie inside a solid thing (no open direction within 1.5 m upward)? AI safety gate not yet passed; human review required (DR-25)."""
import sys; exec(open("ray565.py").read().split('if __name__')[0]); rng=np.random.default_rng(1); d=rng.normal(size=(6000,3)); d[:,1]=abs(d[:,1]); d/=np.linalg.norm(d,axis=1)[:,None]; d=d[d[:,1]>.35].astype(np.float32)
P=json.load(open("see_GV.json"))["P"]; R={}
for s in sorted({p[0] for p in P}):
    S,W,T=scene('/tmp/dl_564',s); q,b=points(P,s); o=[]
    for c in q:
        t=S.run(np.repeat(c[None],len(d),0).astype(np.float32),d,dists=np.full(len(d),1.5,np.float32),query="INTERSECT"); o.append(float((t<0).mean()))
    o=np.array(o); R[s]=dict(points=len(q),inside=[q[i].round(2).tolist() for i in np.where(o<.001)[0]],under5=int((o<.05).sum())); print(s,R[s],flush=True)
json.dump(R,open('inside_E565.json','w'),indent=1)
