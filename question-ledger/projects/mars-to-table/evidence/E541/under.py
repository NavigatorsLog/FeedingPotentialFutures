"""What stands under the floor of a growth room, on a 5 cm grid, and where a rack of bottles fits. python3 under.py DL_DIR"""
import json,sys,numpy as np
D=sys.argv[1]
def grid(r,y0,y1,c=.05):
    T=np.load(f'{D}/{r}.npy'); J=json.load(open(f'{D}/{r}.json')); i=0; G=np.zeros((int(17/c),int(5.2/c)),int); names={}
    for m in J['meshes']:
        t=T[i:i+m['n']]; i+=m['n']; p=(m['part'] or '?')
        if p.startswith('SHL') or 'person' in p: continue
        lo=t.min(1); hi=t.max(1); k=(hi[:,1]>y0)&(lo[:,1]<y1)
        if not k.any(): continue
        t=t[k]; 
        if p.startswith('TK-TM') or p=='?' : pass
        # sample
        a,b,q=t[:,0],t[:,1],t[:,2]; L=np.maximum(np.linalg.norm(b-a,axis=1),np.maximum(np.linalg.norm(q-a,axis=1),np.linalg.norm(q-b,axis=1))); n=np.clip(np.ceil(L/(c*.7)).astype(int),1,80)
        for nn in np.unique(n):
            s=t[n==nn]; u=[(x/nn,y/nn) for x in range(nn+1) for y in range(nn+1-x)]
            for x,y in u:
                P=s[:,0]+(s[:,1]-s[:,0])*x+(s[:,2]-s[:,0])*y; g=(P[:,1]>y0)&(P[:,1]<y1); P=P[g]; iz=((P[:,2]+8.5)/c).astype(int); ix=((P[:,0]+2.6)/c).astype(int); o=(iz>=0)&(iz<G.shape[0])&(ix>=0)&(ix<G.shape[1]); 
                if o.any():
                    code=names.setdefault(p,len(names)+1); G[iz[o],ix[o]]=code
    return G,names
if __name__=='__main__':
    for r in ('G1','G4'):
        G,N=grid(r,-2.22,-.47); inv={v:k for k,v in N.items()}; print(r,{k:v for k,v in N.items()})
        for iz in range(0,G.shape[0],4):
            row=G[iz:iz+4].max(0); print(f'{-8.5+iz*.05:6.2f}',''.join('.' if x==0 else chr(64+x) for x in [row[j:j+2].max() for j in range(0,G.shape[1],2)]))
