"""E-563, a second look with other means: exact distance from the axes of body, arm, pole and from the faces of the step to the triangles of the model (the first program used points 2 to 3 cm apart). Usage: python3 judge563.py DUMP_DIR results.json out.json
AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,os,numpy as np
dl,rf,out=sys.argv[1:4]; rf,out=os.path.abspath(rf),os.path.abspath(out); I=json.load(open("/home/claude/e563w/"+os.environ.get("INPUTS","inputs_E563.json"))); V=lambda k:I[k]["v"]; IN=.0254
B={k:dict(stat=b[0]*IN,sho=b[1]*IN,arm=(b[2]-b[1])*IN,r=r) for (k,b),r in zip(V("bodies_in").items(),V("body_radius_m"))}; R=json.load(open(rf))
def tris(g):
    J=json.load(open(f"{dl}/{g}.json")); A=np.load(f"{dl}/{g}.npy",mmap_mode="r"); i=0; T=[];N=[]
    for m in J["meshes"]:
        t=np.asarray(A[i:i+m["n"]],np.float32); i+=m["n"]; p=m["part"] or "?"
        if p in ("CREW","TSD-Gn","STEP-Gn"): continue
        k=t[:,:,1].max(1)>.012; T.append(t[k]); N+= [p]*int(k.sum())
    return np.concatenate(T),np.array(N)
def dist(P,t):
    """smallest distance from each point to any triangle"""
    a,b,c=t[:,0],t[:,1],t[:,2]; best=np.full(len(P),9.)
    if not len(t): return best
    for i,p in enumerate(P):
        ab,ac,ap=b-a,c-a,p-a; d1=(ab*ap).sum(1); d2=(ac*ap).sum(1); d00=(ab*ab).sum(1); d01=(ab*ac).sum(1); d11=(ac*ac).sum(1); D=d00*d11-d01*d01; D=np.where(D<1e-14,1e-14,D); v=(d11*d1-d01*d2)/D; w=(d00*d2-d01*d1)/D; ins=(v>=0)&(w>=0)&(v+w<=1); q=a+v[:,None]*ab+w[:,None]*ac; d=np.where(ins,np.linalg.norm(p-q,axis=1),9.)
        for s,e in ((a,b),(b,c),(c,a)):
            se=e-s; L=(se*se).sum(1); L=np.where(L<1e-14,1e-14,L); u=np.clip(((p-s)*se).sum(1)/L,0,1); d=np.minimum(d,np.linalg.norm(p-(s+u[:,None]*se),axis=1))
        best[i]=d.min()
    return best
def near(T,lo,hi,N,drop): a,b=T.min(1),T.max(1); k=((a<hi)&(b>lo)).all(1)&~drop; return T[k]
def check(T,N,t,x,b,lifts=False,away=False,low=False):
    c=T.mean(1); drop=np.zeros(len(T),bool)
    if lifts: drop|=(N=="TEL-Gn")&(c[:,1]>2.5)&(T[:,:,1].max(1)<2.995)
    if away: drop|=(N=="GHR-Gn")&(np.abs(c[:,2])<1.6)&(c[:,1]>1.)
    o={}; t=np.array([t[0],1.0 if low else t[1],t[2]]); drop=drop|((N=="AT-Gn")&(np.linalg.norm(c-np.array([t[0],t[1]+.02,t[2]]),axis=1)<.08)) if x["way"]=="pole" else drop; X=np.array(x["at"]); h=x.get("h") or 0.; bb=B[b]; Q=near(T,[X[0]-.6,h+.05,X[1]-.6],[X[0]+.6,h+2.,X[1]+.6],N,drop)
    ys=np.arange(h+.10+bb["r"]+.02,h+bb["stat"]-.30,.06); o["body_mm"]=int(1000*(dist(np.c_[np.full(len(ys),X[0]),ys,np.full(len(ys),X[1])],Q)-bb["r"]).min()); ys=np.r_[h+.15,np.arange(h+bb["stat"]-.28,h+bb["stat"]-.10,.05),h+bb["stat"]-.11]; o["head_feet_mm"]=int(1000*(dist(np.c_[np.full(len(ys),X[0]),ys,np.full(len(ys),X[1])],Q)-.11).min())
    if x["way"]=="pole":
        s=np.array(x["hand"]); e=t-[0,V("pole_under_m"),0]; L=np.linalg.norm(e-s); d=np.arange(0,L,.05); q=s+np.outer(d/L,e-s); Q=near(T,q.min(0)-.3,q.max(0)+.3,N,drop); dd=dist(q,Q)-np.where(d>L-V("pole_head_len_m"),V("pole_head_r_m"),V("pole_r_m")); o["pole_mm"]=int(1000*dd.min()); o["pole_m"]=round(float(L),2); o["ok"]=min(o["body_mm"],o["head_feet_mm"],o["pole_mm"])>=0 and L<V("pole_max_m"); return o
    s=np.array([X[0],h+bb["sho"],X[1]]); L=np.linalg.norm(t-s); o["reach_left_mm"]=int(1000*(bb["arm"]-L)); d=np.arange(.22,L-V("hand_space_m"),.05)
    if len(d): q=s+np.outer(d/L,t-s); o["arm_mm"]=int(1000*(dist(q,near(T,q.min(0)-.3,q.max(0)+.3,N,drop))-.03).min())
    if x["way"]!="floor":
        st=V("high_step") if x["way"]=="high step" else V("steps")[x["way"]]; H=st["h"]; n=len(H); i=x["tread"]-1; c=[st["run"]*(k+.5) for k in range(n-1)]+[st["run"]*(n-1)+st["top"]/2]; dx,dz=x["climb"]; q=[]
        for k,hh in enumerate(H):
            hw=(st["run"] if k<n-1 else st["top"])/2
            for y in np.r_[np.arange(.05,hh,.08),hh]:
                w=st.get("foot_width",st["width"]) if y<.10 else st["width"]
                for u in (c[k]-hw,c[k],c[k]+hw):
                    for xx in (-w/2,-w/4,0,w/4,w/2): uu=u-c[i]; q.append((X[0]+uu*dx+xx*dz,y,X[1]+uu*dz-xx*dx))
        q=np.array(q); o["step_mm"]=int(1000*dist(q,near(T,q.min(0)-.2,q.max(0)+.2,N,drop)).min()); a=-c[i]-.28; Y=X+np.array([dx,dz])*a; Q=near(T,[Y[0]-.6,.05,Y[1]-.6],[Y[0]+.6,2.,Y[1]+.6],N,drop); ys=np.arange(.12+bb["r"],bb["stat"]-.30,.08); o["way_on_mm"]=int(1000*(dist(np.c_[np.full(len(ys),Y[0]),ys,np.full(len(ys),Y[1])],Q)-bb["r"]).min())
    zz=min(.999,max(0,(abs(X[1])-6.8335)/1.825)); o["inside"]=bool(abs(X[1])<8.42 and max(np.hypot(X[0],y-1.275) for y in (h+.2,h+bb["stat"]-.05))+.10<3.699*(1-zz*zz)**.5); o["ok"]=o["reach_left_mm"]>=0 and o["inside"] and all(v>=0 for k,v in o.items() if k.endswith("_mm") and k!="reach_left_mm"); return o
res={"_about":"E-563, second judge. AI safety gate not yet passed; human review required (DR-25).","rooms":{},"planted":{}}
for g,r in R["rooms"].items():
    T,N=tris(g); n=bad=0; worst={}; L=[]
    for kind in ("things","pole","top_lamps"):
        for x in r[kind]:
            for b in B:
                if not x[b]: L.append([x["id"],x["at_"],b,"not reached"]); continue
                low=any(i["id"]==x["id"] and i.get("low") for i in V("things")[g]); t=x["at_"]; 
                if x[b].get("end")=="rim": t=[q[1] for q in V("top_lamps") if q[0]==t][0]
                o=check(T,N,t,x[b],b,kind!="things",kind=="top_lamps",low); n+=1
                for k,v in o.items():
                    if k.endswith("_mm"): worst[k]=min(worst.get(k,999),v)
                if not o["ok"]: bad+=1; L.append([x["id"],t,b,x[b]["way"],o])
    res["rooms"][g]=dict(looked_at=n,refused=bad,worst=worst,refused_list=L); print(g,n,"places and bodies, refused",bad,worst,L[:6],flush=True)
    if g=="G1":   # planted faults
        p={}; x=dict(way="two treads",h=.6,tread=2,at=[.80,-7.30],climb=[0,1]); p["a step pushed into the cabinet"]=check(T,N,[.8,2.05,-7.36],x,"short woman"); x=dict(way="floor",h=0.,at=[.45,2.0]); p["a person in the edge of a rack"]=check(T,N,[.62,1.9,2.0],x,"tall man"); x=dict(way="pole",hand=[.75,1.25,.90],at=[.37,.90]); p["a pole through the cable tray"]=check(T,N,[.75,4.58,.90],x,"tall man",True); x=dict(way="floor",h=0.,at=[1.9,-2.2]); p["a thing 40 cm too far"]=check(T,N,[2.16,2.78,-2.69],x,"short woman"); res["planted"]=p; print("planted",{k:v["ok"] for k,v in p.items()},flush=True)
json.dump(res,open(out,"w"),indent=1)
