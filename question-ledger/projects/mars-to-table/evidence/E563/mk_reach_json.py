"""E-563: the list that the page draws: rails, sensor heads and, room by room, the jobs of the place "Reaching high things", with a camera that sees the person, the step and the thing. Usage: python3 mk_reach_json.py results.json OUT.json"""
import sys,json; rf,out=sys.argv[1:3]; sys.argv=["x","inputs_E563_A8.json","o"]; exec(open("reach563_A10.py").read().split("def main")[0]); R=json.load(open(rf)); y_=lambda x,z:1.275+(3.699**2-x*x)**.5
RA=[[.635,-7.395],[-.635,-7.395],[.635,-7.975],[-.635,-7.975],[2.19,-7.395]]; r3=lambda v:[round(float(a),3) for a in v]
HEADS=[[.96,3.95,-.340,round(y_(.96,0)-.004,3)],[-.96,3.95,-.340,round(y_(.96,0)-.004,3)],[.98,4.575,.30,round(y_(.98,0)-.004,3)],[1.75,2.075,-7.36,0],[1.5,2.75,7.795,4.03]]
S=[V("steps")["two treads"],V("steps")["four treads"],V("high_step")]; K={"two treads":0,"four treads":1,"high step":2}
WANT=[("things","lamp drivers, moved into the cabinet",2,0,"Lamp drivers: two thirds of all repairs. They were planned at the ceiling lamps; now they plug in at hand height"),
("things","smoke detector of the lamp drivers, moved over the cabinet",0,0,"The smoke detector that watches the drivers moved with them"),
("things","mist valve, its handle beside the way in",0,0,"Fire water of the room: the handle sits beside the way in, 1.7 m up"),
("things","air valves, plug, on the drives",1,1,"Air valve beside the hatch, from the second tread"),
("things","lamps of the second shelf, at their lane",2,0,"Lamps of the second shelf, from the lane"),
("things","escape lamps",5,0,"Escape lamp at 2.8 m, from the top tread, 1.2 m. Nobody stands higher, except for the top lamps"),
("pole","air sensors",0,0,"Air sensor at 3.9 m: the pole turns it out of its base. Feet stay on the floor"),
("pole","smoke detector at the ceiling, moved 0.64 m",0,1,"Smoke detector at 4.6 m, by pole"),
("things","robot plug, moved down",0,1,"Plug of the robot, brought down from 2.5 m"),
("things","lift motors, moved to the foot of the mast",3,1,"Lift motors stand at the foot of the mast now, not at 3.1 m"),
("top_lamps","row of top lamps",2,0,"Top lamps: rare work for two. Lifts down, robot away, the high step, and the lamps slide to the end of their row")]
HY={"lo":(.06,.30),"up":(.95,1.45),"top":(2.15,2.30)}
def jaw(H,ra,o,u,L,w,y):
    v=np.array([u[1],-u[0]]); base=o+u*(L-.03); P=H[(H[:,1]>y[0])&(H[:,1]<y[1])]; Q=np.concatenate([P,np.array([[a,(y[0]+y[1])/2,b] for a,b in ra])]); e=Q[:,[0,2]]-o; a=e@u; b=np.abs(e@v); gap=np.hypot(np.maximum(0,np.maximum(-a,a-L)),np.maximum(0,b-w/2)); ok=gap<.45; d=np.hypot(*(Q[:,[0,2]]-base).T)+1e-3*np.abs(Q[:,1]-sum(y)/2); d[~ok]=9; i=d.argmin(); return r3(Q[i])
rooms={}
for g in R["rooms"]:
    P,N=cloud(g); H=P[(N=="RK-Gn")]; T=cKDTree(P); E=[]
    for kind,idn,n,b,txt in WANT:
        L=[x for x in R["rooms"][g][kind] if x["id"]==idn]; x=L[min(n,len(L)-1)]; bb=list(B)[b]; q=x[bb]; at=list(map(float,x["at_"])); e=dict(t=txt,b=b,at=r3(at),x=q["at"],h=q.get("h") or 0,st=K.get(q["way"],-1))
        if kind=="pole": e["hand"]=r3(q["hand"])
        if e["st"]>=0:
            st=S[e["st"]]; i=q["tread"]-1; m=len(st["h"]); c=[st["run"]*(k+.5) for k in range(m-1)]+[st["run"]*(m-1)+st["top"]/2]; u=np.array(q["climb"],float); o=np.array(q["at"])-u*c[i]; Ln=st["run"]*(m-1)+st["top"]; e.update(o=r3(o),d=q["climb"],jaw=[jaw(H,RA,o,u,Ln,st["width"],HY["lo"]),jaw(H,RA,o,u,Ln,st["width"],HY["top"] if kind=="top_lamps" else HY["up"])])
        bs=B[bb]; X=np.array(q["at"]); pts=[np.array([X[0],e["h"]+bs["stat"]-.15,X[1]]),np.array([X[0],e["h"]+.9,X[1]]),np.array([X[0],e["h"]+.25,X[1]]),np.array(at)*[1,1,1]-[0,.12,0]]; 
        if kind=='pole': pts.append(np.array([at[0],at[1]-.6,at[2]])); pts.append(np.array([at[0],at[1]-1.2,at[2]]))
        
        mid=(np.array([X[0],e["h"]+1.1,X[1]])+np.array(at))/2; mid[1]=min(mid[1],3.3); best_=None
        for dist in (2.6,3.2,2.1,1.7,3.8):
            for az in np.arange(0,2*np.pi,np.pi/18):
                for cy in (1.5,2.0,2.5,1.0,3.0,.6,3.5):
                    c=np.array([mid[0]+dist*np.cos(az),cy,mid[2]+dist*np.sin(az)])
                    if np.hypot(c[0],c[1]-1.275)>3.45 or abs(c[2])>8 or T.query(c)[0]<.12: continue
                    s=0
                    for k,p in enumerate(pts):
                        v=p-c; l=np.linalg.norm(v); z=c+np.outer(np.arange(.1,l-.18,.05)/l,v); free=T.query(z)[0]>.045; s+=(1.5 if k in(0,3) else 1)*(.8*float(free.all())+.2*free.mean())
                    s-=abs(dist-2.6)*.12+abs(cy-1.8)*.08
                    if best_ is None or s>best_[0]: best_=(s,c)
        e["cam"]=r3(best_[1]); e["tgt"]=r3(mid); e["see"]=round(best_[0],2); E.append(e)
    rooms[g]=E; print(g,[(e["st"],e["see"]) for e in E])
json.dump(dict(rails=RA,heads=HEADS,rooms=rooms),open(out,"w"),separators=(",",":"),ensure_ascii=False)
