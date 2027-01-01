"""E-563 A3: has the step something to hold on to? Two jaws on arms of up to 0.45 m grip a rack (or one of the new rails on the cabinets) near the floor and at breast height. Usage: python3 hold563.py results.json out.json"""
import sys,json; rf,out=sys.argv[1:3]; sys.argv=["x",__import__("os").environ.get("INPUTS","inputs_E563.json"),"o"]; exec(open("reach563_A8.py").read().split("def main")[0]); R=json.load(open(rf))
ARMX=.45; LOW=(.06,.30); UP=(.95,1.45); RAILS=[(99.,99.)]; res={}
def rect(x):
    st=V("high_step") if x["way"]=="high step" else V("steps")[x["way"]]; n=len(st["h"]); i=x["tread"]-1; c=[st["run"]*(k+.5) for k in range(n-1)]+[st["run"]*(n-1)+st["top"]/2]; L=st["run"]*(n-1)+st["top"]; dx,dz=x["climb"]; X=np.array(x["at"]); o=X-np.array([dx,dz])*c[i]; return o,np.array([dx,dz],float),L,st["width"]
def gap(P,x):
    o,u,L,w=rect(x); v=np.array([u[1],-u[0]]); d=P-o; a=d@u; b=np.abs(d@v); return np.hypot(np.maximum(0,np.maximum(-a,a-L)),np.maximum(0,b-w/2))
for g,r in R["rooms"].items():
    P,N=cloud(g); H=P[(N=="RK-Gn")|(N=="RAIL-Gn")]; lo=H[(H[:,1]>LOW[0])&(H[:,1]<LOW[1])][:,[0,2]]; up=H[(H[:,1]>UP[0])&(H[:,1]<UP[1])][:,[0,2]]; top=H[(H[:,1]>2.15)&(H[:,1]<2.30)][:,[0,2]]; ra=np.array(RAILS); n=0; bad=[]; far=[0,0]
    for k in ("things","top_lamps"):
        for x in r[k]:
            for b in B:
                if not x[b] or x[b]["way"]=="floor": continue
                n+=1; a=min(gap(lo,x[b]).min(),gap(ra,x[b]).min()); c=min(gap(top if k=="top_lamps" else up,x[b]).min(),gap(ra,x[b]).min()); far=[max(far[0],a if a<ARMX else 0),max(far[1],c if c<ARMX else 0)]
                if a>ARMX or c>ARMX: bad.append([x["id"],x["at_"],b,x[b]["at"],round(float(a),2),round(float(c),2)])
    res[g]=dict(steps=n,no_hold=bad,longest_arm_m=[round(float(f),2) for f in far]); print(g,n,"places with a step; nothing to hold:",len(bad),bad[:8],"longest arm",res[g]["longest_arm_m"])
json.dump(res,open(out,"w"),indent=1)
