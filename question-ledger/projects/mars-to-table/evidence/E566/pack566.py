"""E-566: where can the machines of the digester corner stand? Floor plan only. python3 pack566.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
I={k:v["v"] for k,v in json.load(open("inputs_E566.json")).items() if k!="_about"}; S=.05; WP,PA=I["work_place_m"],I["path_m"]; X0,X1=I["zone_m"]["x"]; Z1=I["zone_m"]["z"][1]; ZN=I["zone_m"]["z"][0]; B=I["BR-C1"]; G=I["EN-C1-03 wall gap"]
BOX=(X0,B["x"]+B["r"]+G+.05,B["z"]-B["r"]-G,Z1)   # box around the digester, against the outer wall
def lay(items,grow,tries,seed):
    """items: name -> (w,d). Every one stands somewhere with a free work place along its front; all work places hang together with the main way at x = X1. Random places, hugging walls and each other."""
    rng=np.random.default_rng(seed); z0=ZN-grow; nx,nz=int(round((X1-X0)/S)),int(round((Z1-z0)/S)); base=np.zeros((nx,nz),bool); i=lambda x:int(round((x-X0)/S)); j=lambda z:int(round((z-z0)/S)); base[i(BOX[0]):i(BOX[1]),j(BOX[2]):j(BOX[3])]=1; wp=int(np.ceil(WP/S-1e-9)); pa=int(np.ceil(PA/S-1e-9)); names=list(items); area=sum(a*b for a,b in items.values())
    for t in range(tries):
        g=base.copy(); pos={}; fronts=[]; ok=True
        for n in rng.permutation(names):
            w,d=items[n]; w,d=(w,d) if rng.random()<.5 else (d,w); a,b=int(np.ceil(w/S-1e-9)),int(np.ceil(d/S-1e-9)); ok=False
            for _ in range(40):
                p,q=rng.integers(0,nx-a+1),rng.integers(0,nz-b+1)
                if g[p:p+a,q:q+b].any(): continue
                while p>0 and not g[p-1:p-1+a,q:q+b].any() and rng.random()<.97: p-=1
                while True:
                    k=1 if rng.random()<.5 else -1; c=0
                    while 0<=q+k and q+k+b<=nz and not g[p:p+a,q+k:q+k+b].any(): q+=k; c+=1
                    break
                g[p:p+a,q:q+b]=1; pos[n]=(p,q,a,b,w>d or (w==d)); ok=True; break
            if not ok: break
        if not ok: continue
        # cells where a path-wide square fits, joined to the main way
        F=~g; c=np.zeros((nx+1,nz+1),int); c[1:,1:]=(~F).cumsum(0).cumsum(1); free=lambda s:(c[s:,s:]-c[:-s,s:]-c[s:,:-s]+c[:-s,:-s])==0; P=free(pa); reach=np.zeros_like(P); st=[(P.shape[0]-1,q) for q in range(P.shape[1]) if P[-1,q]]
        for s in st: reach[s]=1
        while st:
            p,q=st.pop()
            for u,v in((p+1,q),(p-1,q),(p,q+1),(p,q-1)):
                if 0<=u<P.shape[0] and 0<=v<P.shape[1] and P[u,v] and not reach[u,v]: reach[u,v]=1; st.append((u,v))
        W=free(wp); r2=np.zeros((nx,nz),bool)
        for p,q in zip(*np.where(reach)): r2[p:p+pa,q:q+pa]=1
        good=True; fr={}
        for n,(p,q,a,b,alongx) in list(pos.items())+[("EN-C1-03",(i(BOX[0]),j(BOX[2]),i(BOX[1])-i(BOX[0]),j(BOX[3])-j(BOX[2]),True))]:
            long_=(a>=b); cand=[]
            if n in("TOX-C1","PR-C1"):   # front on a long side
                sides=[("z-",[(p+u,q-wp) for u in range(0,max(1,a-wp+1))]),("z+",[(p+u,q+b) for u in range(0,max(1,a-wp+1))])] if long_ else [("x-",[(p-wp,q+u) for u in range(0,max(1,b-wp+1))]),("x+",[(p+a,q+u) for u in range(0,max(1,b-wp+1))])]
            else: sides=[("z-",[(p+u,q-wp) for u in range(-wp//2,a-wp//2+1)]),("z+",[(p+u,q+b) for u in range(-wp//2,a-wp//2+1)]),("x-",[(p-wp,q+u) for u in range(-wp//2,b-wp//2+1)]),("x+",[(p+a,q+u) for u in range(-wp//2,b-wp//2+1)])]
            for sd,L in sides:
                for u,v in L:
                    if 0<=u<W.shape[0] and 0<=v<W.shape[1] and W[u,v] and r2[u:u+wp,v:v+wp].any(): cand.append((sd,u,v))
            if not cand: good=False; break
            fr[n]=cand[len(cand)//2]
        if good: return {n:dict(x=round(X0+p*S,2),z=round(z0+q*S,2),w=round(a*S,2),d=round(b*S,2),front=fr[n][0],place=[round(X0+fr[n][1]*S,2),round(z0+fr[n][2]*S,2)]) for n,(p,q,a,b,_) in pos.items()}|{"_box_front":fr["EN-C1-03"]},t
    return None,tries
if __name__=="__main__":
    sz=lambda k:(I[k]["w"],I[k]["d"]); ALL={k:sz(k) for k in("TOX-C1","NIT-C1","PR-C1","TK-RN-C1","hopper of BR-C1")}; UP={k:v for k,v in ALL.items() if k not in("NIT-C1","TK-RN-C1")}; R={}; N=30000
    fl=(X1-X0)*(Z1-ZN)-(BOX[1]-BOX[0])*(BOX[3]-BOX[2]); R["L1 floor beside the box, m2"]=round(fl,2); R["machines need, m2"]=round(sum(a*b for a,b in ALL.values()),2)
    for name,it in(("L1",ALL),("L2",ALL),("L3",UP)):
        for grow in([0] if name=="L1" else np.arange(0,1.61,I["step_m"])):
            r,t=lay(it,float(grow),N,int(grow*100)+(7 if name=="L3" else 0))
            if r: R[name]=dict(grow_m=round(float(grow),2),places=r,after_tries=t); break
        else: R[name]=dict(grow_m=None,tries=N)
        print(name,R[name],flush=True)
    # planted: the nitrifier where it stands today, in front of the burner's door
    print({k:v for k,v in R.items() if not k.startswith("L1") or k=="L1 floor beside the box, m2"} if 0 else "floor",R["L1 floor beside the box, m2"],R["machines need, m2"]); json.dump(R,open(sys.argv[1],"w"),indent=1)
