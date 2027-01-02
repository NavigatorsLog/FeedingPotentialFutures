"""E-566 A1: does one named floor layout pass the same test as pack566.py? python3 place566.py LAYOUT.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
I={k:v["v"] for k,v in json.load(open("inputs_E566.json")).items() if k!="_about"}; S=.01; WP,PA=I["work_place_m"],I["path_m"]
def test(L):
    X0,X1,Z0,Z1=L["zone"]; nx,nz=int(round((X1-X0)/S)),int(round((Z1-Z0)/S)); g=np.zeros((nx,nz),bool); cl=lambda v,n:max(0,min(n,v))
    for n,(x0,x1,z0,z1) in L["things"].items():
        a,b,c,d=[int(f(v)) for f,v in((np.floor,(x0-X0)/S+1e-6),(np.ceil,(x1-X0)/S-1e-6),(np.floor,(z0-Z0)/S+1e-6),(np.ceil,(z1-Z0)/S-1e-6))]
        if g[cl(a,nx):cl(b,nx),cl(c,nz):cl(d,nz)].any(): return {"clash":n}
        g[cl(a,nx):cl(b,nx),cl(c,nz):cl(d,nz)]=1
    c=np.zeros((nx+1,nz+1),int); c[1:,1:]=g.cumsum(0).cumsum(1); free=lambda s:(c[s:,s:]-c[:-s,s:]-c[s:,:-s]+c[:-s,:-s])==0; pa,wp=int(np.ceil(PA/S-1e-9)),int(np.ceil(WP/S-1e-9)); P=free(pa); reach=np.zeros_like(P); st=[(P.shape[0]-1,q) for q in range(P.shape[1]) if P[-1,q]]
    for s in st: reach[s]=1
    while st:
        p,q=st.pop()
        for u,v in((p+1,q),(p-1,q),(p,q+1),(p,q-1)):
            if 0<=u<P.shape[0] and 0<=v<P.shape[1] and P[u,v] and not reach[u,v]: reach[u,v]=1; st.append((u,v))
    r2=np.zeros((nx,nz),bool)
    for p,q in zip(*np.where(reach)): r2[p:p+pa,q:q+pa]=1
    W=free(wp); out={}
    for n,(x0,x1,z0,z1,side) in L["fronts"].items():   # the free place must touch this edge, with at least half of its width along it
        a,b,c_,d=[int(f(v)) for f,v in((np.floor,(x0-X0)/S+1e-6),(np.ceil,(x1-X0)/S-1e-6),(np.floor,(z0-Z0)/S+1e-6),(np.ceil,(z1-Z0)/S-1e-6))]; best=None; hx,hz=min((b-a+1)//2,wp//2),min((d-c_+1)//2,wp//2); RX,RZ=range(a-wp+hx,b-hx+1),range(c_-wp+hz,d-hz+1); rng=[(u,c_-wp) for u in RX] if side=="z-" else [(u,d) for u in RX] if side=="z+" else [(a-wp,u) for u in RZ] if side=="x-" else [(b,u) for u in RZ]
        for u,v in sorted(rng,key=lambda q:abs(q[0]-(a+b-wp)/2)+abs(q[1]-(c_+d-wp)/2)):
            if 0<=u<W.shape[0] and 0<=v<W.shape[1] and W[u,v] and r2[u:u+wp,v:v+wp].all(): best=[round(X0+u*S,2),round(Z0+v*S,2)]; break
        out[n]=best
    return out
if __name__=="__main__":
    L=json.load(open(sys.argv[1])); R={k:test(v) for k,v in L.items() if not k.startswith("_")}; json.dump(R,open(sys.argv[2],"w"),indent=1)
    for k,v in R.items(): print(k,v)
