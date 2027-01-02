"""E-568 (A2): a clip with a short bar for every cable of a growth room that goes too far without one. Walks along each cable, asks held568's question (anything solid within 12 mm?), and sets a clip at most SET m after the last hold, as far on as something can carry it. python3 holds568.py DUMP layout568.json OUT.json [G1 ...]   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,numpy as np
sys.path.insert(0,"/home/claude/e544w"); sys.path.insert(0,"/home/claude/e561w"); from lib544 import pts,halve
import judge561 as J61
def walk(P,st=.02):
    o=[]
    for a,b in zip(P,P[1:]): a,b=np.array(a,float),np.array(b,float); n=max(1,int(np.ceil(np.linalg.norm(b-a)/st))); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o+[np.array(P[-1],float)])
DL,LF,OUT=sys.argv[1:4]; ROOMS=sys.argv[4:] or ["G1","G2","G3","G4"]; L=json.load(open(LF)); I=json.load(open("inputs_E568_A2.json")); SET=I["clip_spacing_set_m"]["v"]; MAX=I["clip_spacing_max_m"]["v"]; BAR=I["bar_max_m"]["v"]; WAY=[((2.72,.03,6.85),(3.20,2.03,7.50)),((-3.20,.03,6.85),(-2.72,2.03,7.50))]
CARRY=("CBT-Gn","RK-Gn","SHL-Gn","PNL-Gn","FLR","HX-Gn","LC-HV-Gn","BNC-Gn","PNL-HV-Gn"); D=[np.array(v,float) for v in((0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1))]
def room(g):
    M=json.load(open(f"{DL}/{g}.json")); A=np.load(f"{DL}/{g}.npy",mmap_mode="r"); i=0; TR=[];NM=[];MV=[]
    for m in M["meshes"]:
        t=np.nan_to_num(np.asarray(A[i:i+m["n"]],float)); i+=m["n"]; p=m["part"] or "?"
        if p in("CBL-Gn","CREW","suit","PNL-HV-Gn") or p=="AT-Gn" and len(t) and abs(t.reshape(-1,3).mean(0)-[1.5,3,7.8]).max()<1e-9: continue
        TR.append(t); NM+=[p]*len(t); MV+=[bool(m["move"])]*len(t)
    TR=np.concatenate(TR); NM=np.array(NM); MV=np.array(MV); BL,BH=TR.min(1),TR.max(1); E1,E2=TR[:,1]-TR[:,0],TR[:,2]-TR[:,0]; keep=[(np.array(a),np.array(b)) for n,a,b in J61.moving(g) if not(n=="way out right" and g=="G3" or n=="way out left" and g in("G1","G4"))]+[(np.array(a),np.array(b)) for a,b in WAY]; B=L["boxes"]; T=[t for t in L["tubes"] if "only" not in t or t["only"]&1<<(int(g[1])-1)]; H=[]
    BC=np.array([b["c"] for b in B]); BX=np.array([np.abs(np.array(b["ax"]).T if b["ax"] else np.eye(3))@np.array(b["h"]) for b in B])
    SUB={}
    def sub(W):
        lo,hi=W.min(0)-.85,W.max(0)+.85; q=np.flatnonzero((BL<hi).all(1)&(BH>lo).all(1)); SUB.update(BL=BL[q],BH=BH[q],TR=TR[q],E1=E1[q],E2=E2[q],NM=NM[q],MV=MV[q])
    def ray(o,d,far):
        BL,BH,TR,E1,E2,NM,MV=(SUB[k] for k in('BL','BH','TR','E1','E2','NM','MV'))
        a=int(np.argmax(abs(d))); u=[k for k in range(3) if k!=a]; k=(BL[:,u]<=o[u]+1e-6).all(1)&(BH[:,u]>=o[u]-1e-6).all(1)&(((BH[:,a]>=o[a])&(BL[:,a]<=o[a]+far)) if d[a]>0 else ((BL[:,a]<=o[a])&(BH[:,a]>=o[a]-far))); q=np.flatnonzero(k); best=(9e9,None)
        if len(q):
            h=np.cross(d,E2[q]); det=(E1[q]*h).sum(1); ok=abs(det)>1e-12; q,h,det=q[ok],h[ok],det[ok]; s=o-TR[q,0]; u_=(s*h).sum(1)/det; r=np.cross(s,E1[q]); v=(d*r).sum(1)/det; t=(E2[q]*r).sum(1)/det; k=(u_>=-1e-6)&(v>=-1e-6)&(u_+v<=1+1e-6)&(t>1e-4)&(t<=far)
            if k.any(): m=np.argmin(np.where(k,t,9e9)); best=(float(t[m]),str(NM[q[m]]) if not MV[q[m]] else "moves")
        for j,b in enumerate(B):   # our own trays carry too; cables in them do not
            if b["role"] in("power","signal"): continue
            lo,hi=BC[j]-BX[j],BC[j]+BX[j]
            if (o[u]>=lo[u]-1e-6).all() and (o[u]<=hi[u]+1e-6).all():
                x=(lo[a]-o[a]) if d[a]>0 else (o[a]-hi[a])
                if 1e-4<x<min(far,best[0]): best=(float(x),"CBT-Gn" if b["role"]=="tray" else "hold")
        return best
    def clear(c,h,hit,own,gap=.011):
        BL,BH,TR,NM=(SUB[k] for k in('BL','BH','TR','NM'))
        for a,b in keep:
            if (c-h<b).all() and (c+h>a).all(): return "way"
        for b in B:
            if b["role"]!="tray" or hit!="CBT-Gn":
                x=np.abs(np.array(b["ax"]).T if b["ax"] else np.eye(3))@np.array(b["h"]); 
                if b["id"]!=f"channel {own}" and (abs(np.array(b["c"])-c)<x+h+(.003 if b["role"]!="tray" else -.001)).all(): return "box"
        for t in T:
            if t["id"]==own: continue
            P=np.array(t["P"])
            for p,q in zip(P,P[1:]):
                z=p+(q-p)*np.linspace(0,1,max(2,int(np.linalg.norm(q-p)/.01)))[:,None]
                if (abs(z-c)<h+t["r"]+.003).all(1).any(): return "cable"
        lo,hi=c-h-gap,c+h+gap; q=np.flatnonzero((BL<hi).all(1)&(BH>lo).all(1)); q=q[NM[q]!=hit]
        for n in np.unique(NM[q]):
            u=TR[q[NM[q]==n]]
            for cs in(.5,.2,.08,.03):
                u=halve(u,cs); u=u[((u.min(1)<hi)&(u.max(1)>lo)).all(1)]
                if not len(u): break
            if len(u):
                p=np.concatenate([pts(ch,.005) for ch in np.array_split(u,max(1,len(u)//20000))])
                if (np.maximum(abs(p-c)-h,0)**2).sum(1).min()<(gap-.001)**2: return n
        return None
    why={}
    def carry(p,t,along):
        o=[]
        for d in D:
            if abs(d@along)>.7: continue
            r=ray(p,d,BAR)
            if r[1] and (r[1] in CARRY or r[1] in("CBT-Gn","hold")): o.append((r[0],d,r[1]))
        for l,d,hit in sorted(o,key=lambda x:x[0]):
            w=.006 if l<=.25 else .010; c=p+d*(l+.001)/2; h=np.where(abs(d)>.5,(l+.001)/2,w); x=clear(c,h,hit,t["id"])
            if x is None: H.append(dict(id=t["id"]+" clip",c=c.round(4).tolist(),h=h.round(4).tolist(),ax=None,role="hold",touch=[hit if hit!="hold" else "CBT-Gn"],l=round(l,3))); return True
            why.setdefault(t["id"],{}).setdefault(x,0); why[t["id"]][x]+=1
        o=[]   # an angled bar: first a short way to one side, then straight to what carries it
        for d1 in D:
            if abs(d1@along)>.7: continue
            for e in(.04,.07,.10,.14,.18,.22,.26,.30,.36,.42):
                q=p+d1*e
                for d in D:
                    if abs(d@d1)>.7: continue
                    r=ray(q,d,BAR)
                    if r[1] and (r[1] in CARRY or r[1] in("CBT-Gn","hold")): o.append((e+r[0],e,d1,r[0],d,r[1]))
        for _,e,d1,l,d,hit in sorted(o,key=lambda x:x[0])[:25]:
            if e+l>.62: break
            w=.006 if e+l<=.25 else .010; c1=p+d1*(e+w)/2; h1=np.where(abs(d1)>.5,(e+w)/2,w); q=p+d1*e; c2=q+d*(l+.001)/2; h2=np.where(abs(d)>.5,(l+.001)/2,w); x=clear(c1,h1,"-",t["id"]) or clear(c2,h2,hit,t["id"])
            if x is None:
                tc=[hit if hit!="hold" else "CBT-Gn"]
                for c,h,ll in((c1,h1,e+w),(c2,h2,l)): H.append(dict(id=t["id"]+" clip",c=c.round(4).tolist(),h=h.round(4).tolist(),ax=None,role="hold",touch=tc,l=round(float(ll),3)))
                return True
            why.setdefault(t["id"],{}).setdefault(x,0); why[t["id"]][x]+=1
        return False
    def channel(W,s,a,b,t):
        k=np.flatnonzero((s>=a-1e-9)&(s<=b+1e-9)); P=[W[k[0]]]; 
        for i,j in zip(k[1:-1],k[2:]):
            u=W[i]-W[i-1]; v=W[j]-W[i]
            if abs(u/np.linalg.norm(u)-v/np.linalg.norm(v)).max()>.01: P.append(W[i])
        P.append(W[k[-1]]); new=[]
        for p,q in zip(P,P[1:]):
            v=q-p; l=np.linalg.norm(v)
            if l<.05: continue
            ax=int(np.argmax(abs(v))); 
            if abs(v[ax])/l<.999: return False
            R_=t["r"]; good=None
            for side in ([(1,-1),(1,1)] if ax!=1 else [(0,1),(0,-1),(2,1),(2,-1)]):   # the web below the cable, or behind it where it goes up
                o=np.zeros(3); o[side[0]]=side[1]; f=3-ax-side[0]; c=(p+q)/2+o*(R_+.001); h=np.zeros(3); h[ax]=l/2; h[side[0]]=.001; h[f]=R_+.005; bx=[(c,h)]
                for e in(-1,1): c2=(p+q)/2+o*R_/2; c2[f]+=e*(R_+.005); h2=np.zeros(3); h2[ax]=l/2; h2[side[0]]=R_/2+.002; h2[f]=.001; bx.append((c2,h2))
                x=[clear(c_,h_,"-",t["id"]) for c_,h_ in bx]
                if not any(x): good=bx; break
                for y in x:
                    if y: why.setdefault(t["id"],{}).setdefault("channel: "+str(y),0); why[t["id"]]["channel: "+str(y)]+=1
            if good is None: return False
            new+=good
        for c,h in new: H.append(dict(id=f"channel {t['id']}",c=c.round(4).tolist(),h=h.round(4).tolist(),ax=None,role="hold",touch=["CBT-Gn"],l=round(float(2*max(h)),3) if h[np.argmin(h)]==.001 and len(new) else 0,ch=True))
        return True
    SPAN=2.4; CH=[]; PIPE=("section A to the left diode OR","section B to the right diode OR","smoke detector over the lamp drivers"); fails=[]
    for t in T:
        W=walk(np.array(t["P"])); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]; near=t["r"]+.012; sub(W)
        # held already: trays, channels and solid static things within 12 mm
        lo,hi=W.min(0)-.05,W.max(0)+.05; held=np.zeros(len(W),bool)
        for b in B:
            if b["role"] in("tray","hold"):
                x=np.array(b["ax"]) if b["ax"] else np.eye(3); q=np.abs((W-np.array(b["c"]))@x.T)-np.array(b["h"]); held|=np.linalg.norm(np.maximum(q,0),axis=1)<near
        q=np.flatnonzero((BL<hi).all(1)&(BH>lo).all(1)&~MV&np.isin(NM,CARRY))
        if len(q):
            from scipy.spatial import cKDTree
            p=np.concatenate([pts(c,.01) for c in np.array_split(TR[q],max(1,len(q)//3000))]); p=p[((p>lo)&(p<hi)).all(1)]
            if len(p): held|=np.isfinite(cKDTree(p).query(W,distance_upper_bound=near)[0])
        last=0.; k=0; n=len(W); pipe=t['id'] in PIPE; SET_,MAX_=(2.3,2.5) if pipe else (SET,MAX)
        while True:
            nxt=np.flatnonzero(held&(s>last+1e-9)); e=s[nxt[0]] if len(nxt) else s[-1]
            if e-last<=MAX_-.005: 
                if not len(nxt): break
                last=e; 
                if last>=s[-1]-1e-9: break
                continue
            span=min(SET_,e-last-.05); cand=np.flatnonzero((s>last+.15)&(s<=last+span))[::-1]; ok=False
            for i in cand:
                a=W[min(i+1,n-1)]-W[max(i-1,0)]; a/=np.linalg.norm(a)+1e-12
                if max(abs(a))<.9: continue
                if carry(W[i],t,a): last=s[i]; held[i]=True; ok=True; break
            if not ok and not pipe:   # nothing within reach: the cable lies in a channel from the last hold to the next, at most SPAN
                far=[i for i in np.flatnonzero((s>last+SET)&(s<=min(last+SPAN,e-.05))) ]; end=None
                for i in far[::3]:
                    a=W[min(i+1,n-1)]-W[max(i-1,0)]; a/=np.linalg.norm(a)+1e-12
                    if max(abs(a))>=.9 and carry(W[i],t,a): end=s[i]; held[i]=True; break
                if end is None and e-last<=SPAN+.1: end=e
                if end is not None and channel(W,s,last,end,t): CH.append([t["id"],round(float(end-last),2)]); last=end; ok=True
            if not ok: fails.append([t["id"],W[np.searchsorted(s,last)].round(2).tolist(),round(float(e-last),2),why.get(t["id"])]); last=e if len(nxt) else s[-1]
            if last>=s[-1]-1e-9: break
    return H,fails,CH
if __name__=="__main__":
    O={}
    for g in ROOMS:
        H,f,CH=room(g); O[g]=H; print(g,len(H),"bars,",round(sum(h["l"] for h in H),1),"m; not held:",len(f),flush=True); [print("   ",x) for x in f]; print("   in channels:",CH)
    json.dump(O,open(OUT,"w"))
