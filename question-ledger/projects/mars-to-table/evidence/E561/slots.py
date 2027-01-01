"""E-561 scouting: free upright and cross slots for the drops. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np,sys
D={}
def hits(s,a,b,g=.010):
    if s not in D: d=np.load(f'cloud_{s}.npz',allow_pickle=True); D[s]=(d['P'],d['N'],list(d['K']))
    P,N,K=D[s]; m=np.ones(len(P),bool)
    for i in range(3): m&=(P[:,i]>min(a[i],b[i])-g)&(P[:,i]<max(a[i],b[i])+g)
    o={}
    for k in np.unique(N[m]): q=P[m&(N==k)]; o[K[k]]=[len(q)]+[round(float(v),2) for i in range(3) for v in (q[:,i].min(),q[:,i].max())]
    return o
if __name__=='__main__':
    for s in ('G4',):
        for sx in (1,-1):
            for z in (-6.30,-6.26,-6.14,1.34,1.46,1.50):
                h=hits(s,(sx*1.105-.022,.98,z-.008),(sx*1.105+.022,4.25,z+.008)); print(s,'drop',sx,z,{k:v for k,v in h.items()})
        for sx in (1,-1):
            print('strip',sx,hits(s,(sx*3.575,1.95,-6.4),(sx*3.625,2.05,6.9)))
            for z in (-6.28,-6.12,1.34,1.47): print('outer post',sx,z,hits(s,(sx*3.30-.02,1.0,z-.008),(sx*3.30+.02,2.0,z+.008)))
