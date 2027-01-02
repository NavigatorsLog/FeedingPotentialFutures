"""E-567: what carries every tray, cable, sensor and lamp: a clip with a short bar to the nearest wall, machine or deck, or a rod up to the shell. No point of a cable is more than 1.0 m along it from a clip, a tray or its plug [CL]. python3 holds567.py DUMP LAYOUT.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
GAPM=1.0
import sys,json,numpy as np
sys.path.insert(0,"/home/claude/e544w"); sys.path.insert(0,"/home/claude/e561w"); from occ567 import LO,C
DL,LF,OUT=sys.argv[1:4]; L=json.load(open(LF)); J=json.load(open(f"{DL}/C1.json")); A=np.load(f"{DL}/C1.npy",mmap_mode="r"); i=0; TR=[];NM=[]; occ=np.load("occ2.npy")
OWN=("CREW","CBT-C1","CBL-C1","SNS-C1","SKT-C1","LT-C1")
NO=("DINING","STORES","SIGN","GATE-C1","ESCL","WM-C1-02","WM-C1-03","WM-C1","lamp","PBA","SV-W","SV-NS","SV-OG","SV-CW","SV-E","SV-SL","VENT-C1","VLV-C1","XV","WW-C1","A-BR","A-ML","A-EN","A-HD")   # what may not carry a cable: crates, signs, gates, pipes, ducts, valves
for m in J["meshes"]:
    t=np.asarray(A[i:i+m["n"]],float); i+=m["n"]; p=m["part"] or "?"
    if p in OWN or not len(t): continue
    if p=="PNL-GAL-C1": t=t[t[:,:,0].max(1)>2.60]
    TR.append(t); NM+=[p]*len(t)
TR=np.concatenate(TR); NM=np.array(NM); BL,BH=TR.min(1),TR.max(1); E1,E2=TR[:,1]-TR[:,0],TR[:,2]-TR[:,0]; B=L["boxes"]; T=L["tubes"]; H=[]; bad=[]
RH=dict(c=np.array([3.03,1.45,-6.60]),h=np.array([.11,.31,.25]))
def ray(o,d,far):
    o,d=np.array(o,float),np.array(d,float); a=int(np.argmax(abs(d))); u=[k for k in range(3) if k!=a]; k=(BL[:,u]<=o[u]+1e-6).all(1)&(BH[:,u]>=o[u]-1e-6).all(1)&(((BH[:,a]>=o[a])&(BL[:,a]<=o[a]+far)) if d[a]>0 else ((BL[:,a]<=o[a])&(BH[:,a]>=o[a]-far))); q=np.flatnonzero(k)
    if not len(q): return None
    h=np.cross(d,E2[q]); det=(E1[q]*h).sum(1); ok=abs(det)>1e-12; q,h,det=q[ok],h[ok],det[ok]; s=o-TR[q,0]; u_=(s*h).sum(1)/det; r=np.cross(s,E1[q]); v=(d*r).sum(1)/det; t=(E2[q]*r).sum(1)/det; g=(u_>=-1e-6)&(v>=-1e-6)&(u_+v<=1+1e-6)&(t>1e-4)&(t<=far)
    if not g.any(): return None
    m=np.argmin(np.where(g,t,9e9)); return float(t[m]),str(NM[q[m]])
from lib544 import pts,halve
def clear(c,h,hit,gap=.011):   # 10 mm from everything in the room but the thing it is fixed to
    lo,hi=c-h-gap,c+h+gap; q=np.flatnonzero((BL<hi).all(1)&(BH>lo).all(1)); q=q[NM[q]!=hit]
    if not len(q): return True
    for n in np.unique(NM[q]):
        u=TR[q[NM[q]==n]]
        for cs in(.5,.2,.08,.03):
            u=halve(u,cs); u=u[((u.min(1)<hi)&(u.max(1)>lo)).all(1)]
            if not len(u): break
        if len(u):
            p=np.concatenate([pts(ch,.005) for ch in np.array_split(u,max(1,len(u)//20000))])
            if (np.maximum(abs(p-c)-h,0)**2).sum(1).min()<(gap-.001)**2: return False
    return True
def free(c,h,own,hit):   # the bar itself must not run through a cable, a tray or a case that is not its own
    for b in B+H:
        if b["id"] in own: continue
        if (abs(np.array(b["c"])-c)<np.array(b["h"])+h+.003).all(): return False
    for t in T:
        if t["id"] in own: continue
        P=np.array(t["P"]); 
        for p,q in zip(P,P[1:]):
            m=max(2,int(np.linalg.norm(q-p)/.01)); z=p+(q-p)*np.linspace(0,1,m)[:,None]
            if (abs(z-c)<h+t["r"]+.003).all(1).any(): return False
    return True
def bar(p,d,t,w,own,hit,id):
    p,d=np.array(p,float),np.array(d,float); c=p+d*(t+.002)/2; h=np.where(abs(d)>.5,(t+.002)/2,w/2)
    if all(l<q+r and q-r<u for q,r,l,u in zip(c,h,(-2.535,1.0,0.),(-1.95,2.85,.72))): return False   # where somebody stands on the steps before the digester
    if not free(c,h,own,hit) or not clear(c,h,hit): return False
    H.append(dict(id=id,c=c.round(4).tolist(),h=h.round(4).tolist(),ax=None,role="hold",touch=[hit,"?"])); return True
D=[np.array(v,float) for v in((0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1))]
def carry(p,own,id,w=.012,near=.35,up=2.2,skip=None,off=0.):
    no=[n for n in NO if not(n=="XV" and id[:3] in("XV-","DMP")) and not(n=="DINING" and id[:3]=="LT-" and p[1]>2.2)]   # the cable of a valve may be tied to the valves beside it
    o=[]
    for d in D:
        if skip is not None and abs(d@skip)>.7: continue
        r=ray(np.array(p)+d*off,d,near)
        if r and r[1] not in no and not r[1].startswith("lamp"): o.append((r[0],0 if d[1]>=0 else .05,tuple(d),r[1]))
    for t,_,d,hit in sorted(o,key=lambda x:x[0]+x[1]):
        if bar(np.array(p)+np.array(d)*off,d,t,w,own,hit,id): return True
    r=ray(np.array(p)+[0,off,0],(0,1,0),up)
    if r and r[1] in("SHL-C1","GJ","FLR","CEL-C1") and bar(np.array(p)+[0,off,0],(0,1,0),r[0],.008,own,r[1],id): return True
    return False
# trays: both edges, every 1.4 m at most
for z in(-3.65,-1.90,-.15,1.60,3.35): H.append(dict(id="R-lamps hold",c=[.421,2.82,z],h=[.016,.008,.008],ax=None,role="hold",touch=["LT-C1","SHL-C1"]))   # the channel of the lamps is clamped to their rods
for k,t in L["trays"].items():
    if k=="R-lamps": t=dict(t,way=t["way"][:2])
    W=[np.array(p) for p in t["way"]]; own=[b["id"] for b in B if b["role"]=="tray" and b["id"].split("#")[0]==k]; n=0
    for a,b in zip(W,W[1:]):
        ln=np.linalg.norm(b-a); u=(b-a)/ln; m=max(1,int(np.ceil(ln/1.4))); ax=int(np.argmax(abs(u)))
        if ln<.5 or k=="R-inverter" and n>=0 and ax==0: continue
        if ax==1 and k!="K":   # the foot of a channel that goes down: a short bar to what stands under it
            r=ray(b-[0,t["h"],0],(0,-1,0),.25)
            if r and bar(b-[0,t["h"],0],(0,-1,0),r[0],.03,own,r[1],f"{k} hold"): n+=1; continue
            if k=="R-inverter" or n and ln<1.6: continue
        for q in np.linspace(0,1,m+1)[(1 if n else 0):]:
            q=np.clip(q*ln,.08,ln-.08)/ln; c=a+(b-a)*q; side=np.array([1.,0,0]) if ax!=0 else np.array([0,0,1.]); ok=0
            if ax==1:
                for dz in(0,.1,-.1,.2,-.2,.3,-.3): 
                    if carry(c+u*dz,own,f"{k} hold",w=.02,near=.6,skip=u,off=t["h"]): ok=1; break
            elif k=="K": 
                for dz in(0,.05,-.05,.1,-.1,.15): 
                    r=ray(c+u*dz,(0,1,0),.3)
                    if r and bar(c+u*dz+[0,.04,0],(0,1,0),r[0]-.04,.02,own,r[1],f"{k} hold"): ok=1; break
            else:
                for dz in(0,.06,-.06,.12,-.12,.2,-.2,.3,-.3):
                    e=[c+u*dz+side*s*(t["w"]/2-.006)+[0,t["h"],0] for s in(-1,1)]; rr=[ray(p,(0,1,0),2.2) for p in e]; h0=len(H)
                    if all(r and r[1] not in NO for r in rr) and all(bar(p,(0,1,0),r[0],.008,own,r[1],f"{k} hold") for p,r in zip(e,rr)): ok=1; break
                    del H[h0:]
                    if k=="W" and carry(c+u*dz,own,"W hold",w=.02,near=.9,skip=u,off=t["w"]/2): ok=1; break
            n+=1
            if not ok: bad.append(("tray",k,c.round(2).tolist()))
# cases and lamps
for b in list(B):
    if b["role"] not in("sensor","lamp","socket"): continue
    c,h=np.array(b["c"]),np.array(b["h"]); ok=False
    if b["role"]=="socket": continue   # sits on the channel, the table or the tray
    if b["id"]=="LT-C1-10":   # two short feet up to the roof of the hood
        for s in(-.6,.6):
            p=c+[0,h[1],s*h[2]]; r=ray(p,(0,1,0),.6); H.append(dict(id=b["id"]+" hold",c=[p[0],round(p[1]+r[0]/2,4),round(p[2],4)],h=[.01,round(r[0]/2+.001,4),.01],ax=None,role="hold",touch=[r[1]])) if r else bad.append((b["id"],s))
        continue
    if b["role"]=="lamp":
        x=0 if h[0]>h[2] else 2; n0=0
        for s in(-1,1):
            for f in(.75,.6,.45,.85,.3):
                p=c.copy(); p[x]+=s*h[x]*f; p[1]+=h[1]; r=ray(p,(0,1,0),2.8)
                if r and r[1] not in NO and bar(p,(0,1,0),r[0],.014,[b["id"]],r[1],b["id"]+" hold"): n0+=1; break
        ok=n0==2
    else:
        for d in sorted(D,key=lambda d:(ray(c+d*(h@abs(d)),d,.16) or (9,))[0]):
            r=ray(c+d*(h@abs(d)),d,.16)
            if r and bar(c+d*(h@abs(d)),d,r[0],.03,[b["id"],b["id"]+" inside"],r[1],b["id"]+" hold"): ok=True; H[-1]["touch"].append(r[1]); break
        if not ok:
            r=ray(c+[0,h[1],0],(0,1,0),2.6)
            for dx,dz in((-.035,-.035),(.035,-.035),(-.035,.035),(.035,.035)):
                p=c+[dx,h[1],dz]; r=ray(p,(0,1,0),2.6)
                if r and r[1] not in NO and bar(p,(0,1,0),r[0],.012,[b["id"]],r[1],b["id"]+" hold"): ok=True; break
    if not ok: bad.append((b["role"],b["id"],c.round(2).tolist()))
# cables
for t in T:
    if "inside" in t["id"]: continue
    P=np.array(t["P"]); seg=np.linalg.norm(np.diff(P,axis=0),axis=1); S=np.concatenate([[0],np.cumsum(seg)]); tot=S[-1]; at=lambda s:(lambda i:(P[i]+(P[i+1]-P[i])*(s-S[i])/max(seg[i],1e-9),(P[i+1]-P[i])/max(seg[i],1e-9)))(min(len(seg)-1,int(np.searchsorted(S,s,side="right"))-1)); last=.12 if t["tray"] else 0.; 
    while tot-last>GAPM:
        ok=False
        for s in np.arange(min(last+GAPM,tot-.1),last+.15,-.06):
            p,u=at(s)
            if t.get("hole") and abs(p[0]-t["hole"][0])<.06 and abs(p[2]-t["hole"][1])<.06 and -.2<p[1]<.05: ok=True; break   # the sleeve in the deck holds it
            if carry(p,[t["id"]],t["id"]+" clip",skip=u,off=t["r"]): ok=True; break
        if not ok: bad.append(("cable",t["id"],at(min(last+GAPM,tot))[0].round(2).tolist())); s=last+GAPM
        last=s
L["boxes"]=B+H; json.dump(L,open(OUT,"w"),indent=0); print(len(H),"holds; nothing to hold:",len(bad)); [print("  ",b) for b in bad[:40]]; g=[2*max(h["h"]) for h in H]; print("longest",np.round(sorted(g)[-5:],2),"rods over 0.4 m:",sum(x>.4 for x in g))
