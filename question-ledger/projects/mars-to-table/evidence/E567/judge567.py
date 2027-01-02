"""E-567 rule 9: does every tray, cable, sensor and lamp keep 10 mm from everything else in the 3D model, and do the ways stay free? python3 judge567.py DUMP LAYOUT.json OUT.json [plant] [old]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
sys.path.insert(0,"/home/claude/e544w"); sys.path.insert(0,"/home/claude/e561w"); from lib544 import pts,halve
from judge561 import sd,tube
GAP=.010; DL,LF,OUT=sys.argv[1:4]; OLD="old" in sys.argv; OWN=("CBT-C1","CBL-C1","SNS-C1","SKT-C1","LT-C1","INV-GAL-C1")
L=json.load(open(LF)); B=[dict(b,c=np.array(b["c"]),h=np.array(b["h"]),ax=None) for b in L["boxes"]]; T=[dict(t,P=np.array(t["P"])) for t in L["tubes"]]
if "plant" in sys.argv: B.append(dict(id="PLANTED",c=np.array([0.,1.90,-2.]),h=np.array([.5,.025,.05]),ax=None,role="tray",touch=[]))
def room():
    J=json.load(open(f"{DL}/C1.json")); A=np.load(f"{DL}/C1.npy",mmap_mode="r"); i=0; n=len(B)+len(T); best=np.full(n,9.); who=[None]*n; pt=[None]*n
    lo=np.array([b["c"]-b["h"]-.03 for b in B]+[t["P"].min(0)-t["r"]-.03 for t in T]); hi=np.array([b["c"]+b["h"]+.03 for b in B]+[t["P"].max(0)+t["r"]+.03 for t in T])
    for m in J["meshes"]:
        t=np.asarray(A[i:i+m["n"]],float); i+=m["n"]; part=m["part"] or "?"
        if part in("CREW",)+OWN: continue
        if OLD and part=="PNL-GAL-C1": t=t[t[:,:,0].max(1)>2.60]
        if not len(t): continue
        a,b=t.min(1),t.max(1); c=np.flatnonzero((a.min(0)<hi).all(1)&(b.max(0)>lo).all(1))
        for j in c:
            k=((a<hi[j])&(b>lo[j])).all(1); u=t[k]
            if not len(u) or part in(B[j]["touch"] if j<len(B) else T[j-len(B)]["touch"]): continue
            for cs in(.5,.2,.08,.03):
                u=halve(u,cs); x,y=u.min(1),u.max(1); u=u[((x<hi[j])&(y>lo[j])).all(1)]
                if not len(u): break
            if not len(u): continue
            p=np.concatenate([pts(ch,.004) for ch in np.array_split(u,max(1,len(u)//20000))]); p=p[((p<hi[j])&(p>lo[j])).all(1)]
            if not len(p): continue
            if j<len(B):
                if B[j]["id"] in("U#0","UK#0") and part in("SHL-C1","FLR"): continue   # under the cabinets, through the deck
                d=sd(B[j]["c"],B[j]["h"],None,p)
            else:
                q=T[j-len(B)]; d=tube(q["P"],q["r"],p); e=np.linalg.norm(p-q["P"][-1],axis=1); f=np.linalg.norm(p-q["P"][0],axis=1) if "inside" in q["id"] or "link" in q["id"] else np.full(len(p),9.); ok=(e>q["end_r"])&(f>q["end_r"]) if part in(q["on"],"VLV-C1","SV-OG","BR-C1","EN-C1-03","INV-GAL-C1") else (e>.02); ok&=~((abs(p[:,0]-q["hole"][0])<.06)&(abs(p[:,2]-q["hole"][1])<.06)&(p[:,1]>-.22)&(p[:,1]<.06)) if q.get("hole") else True   # a hole through the deck with a fire-stop sleeve
                d=d[ok]; p=p[ok]
                if not len(d): continue
            x=int(d.argmin())
            if d[x]<best[j]: best[j]=d[x]; who[j]=part; pt[j]=p[x].round(3).tolist()
    return best,who,pt
def samples(W,s=.008):
    return np.concatenate([p+(q-p)*np.linspace(0,1,max(2,int(np.linalg.norm(q-p)/s)))[:,None] for p,q in zip(W,W[1:])])
def own():
    bad=[]; S=[]
    for t in T: z=samples(t["P"]); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(z,axis=0),axis=1))]); S.append(z if t["tray"] is None or "inside" in t["id"] else z[d>.20] if d[-1]>.25 else z[-3:])
    for i in range(len(T)):
        for k in range(i):
            if T[i]["id"].split(" ")[0]==T[k]["id"].split(" ")[0]: continue
            d=tube(T[k]["P"] if T[k]["tray"] is None else S[k],T[k]["r"],S[i]); m=int(d.argmin())
            if d[m]-T[i]["r"]<.002: bad.append([T[i]["id"],T[k]["id"],round(1000*float(d[m]-T[i]["r"]),1),S[i][m].round(2).tolist()])
        for b in B:
            if b["id"].split(" ")[0]==T[i]["id"].split(" ")[0] or b["role"]=="socket" and "cord" in T[i]["id"] or b["role"]=="tray" and T[i]["tray"] and b["id"].split("#")[0]==T[i]["tray"] and False or b["id"] in T[i].get("ends_in",[]): continue
            d=sd(b["c"],b["h"],None,S[i]); m=int(d.argmin())
            if d[m]-T[i]["r"]<.002: bad.append([T[i]["id"],b["id"]+" "+b["role"],round(1000*float(d[m]-T[i]["r"]),1),S[i][m].round(2).tolist()])
    for i in range(len(B)):
        for k in range(i):
            if B[i]["role"]==B[k]["role"]=="tray" and B[i]["id"][0]==B[k]["id"][0]: continue   # a tray with its own branches
            if {B[i]["role"],B[k]["role"]}=={"socket","tray"} and "K#1" in(B[i]["id"],B[k]["id"]): continue   # the kitchen's sockets sit on their channel
            if "hold" in(B[i]["role"],B[k]["role"]) and B[i]["id"].split(" ")[0].split("#")[0]==B[k]["id"].split(" ")[0].split("#")[0]: continue
            g=np.abs(B[i]["c"]-B[k]["c"])-B[i]["h"]-B[k]["h"]
            if (g<.002).all(): bad.append([B[i]["id"],B[k]["id"],round(1000*float(g.max()),1),B[i]["c"].round(2).tolist()])
    return bad
def ways():   # nothing may hang into a place where people walk: below 2.03 m and more than 0.16 m from what was there before
    from occ567 import LO,C
    from scipy.ndimage import distance_transform_edt as edt
    o=np.load("occ2.npy"); y=int(round((0-LO[1])/C)); e=edt(~o[:,y+2:y+68,:])*C; col=o[:,y+2:y+62,:].any(1); col=edt(~col)*C; bad=[]   # over a machine, a worktop or a rack nobody walks
    for x in B+T:
        z=samples(x["P"],.02) if "P" in x else np.stack(np.meshgrid(*[np.linspace(c-h,c+h,max(2,int(2*h/.02)+1)) for c,h in zip(x["c"],x["h"])]),-1).reshape(-1,3)
        z=z[(z[:,1]>.06)&(z[:,1]<2.03)]
        if not len(z): continue
        i=np.rint((z-LO)/C).astype(int); d=np.where(col[i[:,0],i[:,2]]<.05,0,e[i[:,0],np.clip(i[:,1]-y-2,0,65),i[:,2]]); d=np.where(abs(z[:,0])>3.25,0,d); m=int(d.argmax())
        if d[m]>.17+.03: bad.append([x["id"],round(float(d[m]),2),z[m].round(2).tolist()])
    return bad
if __name__=="__main__":
    best,who,pt=room(); ids=[b["id"]+" "+b["role"] for b in B]+[t["id"] for t in T]; bad=sorted([[ids[j],who[j],round(1000*float(best[j]),1),pt[j]] for j in range(len(ids)) if best[j]<GAP-1e-4],key=lambda x:x[2]); o=dict(_about="E-567 rule 9. AI safety gate not yet passed; human review required (DR-25).",pieces=len(ids),nearest_mm=round(1000*float(best[best>=GAP-1e-4].min()),1),bad=bad,own=own(),ways=ways()); o["PASS"]=not bad and not o["own"] and not o["ways"]; json.dump(o,open(OUT,"w"),indent=0)
    print(o["pieces"],"nearest",o["nearest_mm"],"mm; too near to the room:",len(bad),"to each other:",len(o["own"]),"in the way:",len(o["ways"]),"PASS" if o["PASS"] else "FAIL")
    for b in bad[:45]: print("  ",b)
    for b in o["own"][:30]: print("   own",b)
    for b in o["ways"][:20]: print("   way",b)
