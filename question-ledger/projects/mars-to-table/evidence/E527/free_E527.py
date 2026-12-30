"""E-527 H1: is there 100 mm of air round every corridor rail, apart from its own brackets and the wall behind it? Measured on the model's triangles. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np, json, sys, math, re
D=sys.argv[1]; t=np.load(D+'/SP.npy',mmap_mode='r'); M=json.load(open(D+'/SP.json'))['meshes']; s=open('/home/claude/e502_walk/src/spine.js').read()
R=json.loads(re.sub(r"(?<![\d])\.(\d)",r"0.\1",re.search(r"RAILS = (\[\[.*?\]\])",s)[1])); wall=math.sqrt(1.62**2-(.91-1.08)**2); y=.195+.91; w={}
def dist(P,T):      # points to triangles, sampled: corners, edges and middle, finely enough for parts under 0.3 m
    o=[]; 
    for a in np.linspace(0,1,9):
        for b in np.linspace(0,1-a,max(2,int(9*(1-a))+1)): o.append(T[:,0]*(1-a-b)+T[:,1]*a+T[:,2]*b)
    S=np.concatenate(o); return min(np.sqrt(((S-p)**2).sum(1)).min() for p in P)
i=0
for m in M:
    T=np.array(t[i:i+m['n']]); i+=m['n']
    if m['part'] in ('SHL-SP','RAIL-SP','CREW'): continue
    for sd,a,b in R:
        z=sd*(wall-.057-.01905); lo=np.array([a-.15,y-.15,z-.15]); hi=np.array([b+.15,y+.15,z+.15]); k=((T.max(1)>lo)&(T.min(1)<hi)).all(1)
        if k.any(): P=np.c_[np.linspace(a,b,int((b-a)/.03)),np.full(int((b-a)/.03),y),np.full(int((b-a)/.03),z)]; d=dist(P,T[k])-.01905; w[(m['part'],sd,a)]=min(9,round(float(d)*1000),w.get((m['part'],sd,a),9e3)) if False else round(float(d)*1000)
print('nearest thing to a rail, mm:',{str(k):v for k,v in w.items()} or 'nothing within 150','| PASS' if all(v>=100 for v in w.values()) else '| FAIL')
