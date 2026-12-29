"""E-484 A3. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np
from scipy.ndimage import distance_transform_edt as edt
s=open("run_E484_A2.py").read(); exec(compile(s.split("json.dump(Z,open(")[0],"run_E484_A2.py","exec")); h=.1; A3={}
def cover(solids,xr,zr,yt):
    x=np.arange(xr[0],xr[1],h)+h/2; y=np.arange(0,yt,h)+h/2; z=np.arange(zr[0],zr[1],h)+h/2; X,Y,Z=np.meshgrid(x,y,z,indexing="ij",sparse=True); S=np.zeros((len(x),len(y),len(z)),bool)
    for f in solids: S|=f(X,Y,Z)
    U=np.flip(np.maximum.accumulate(np.flip(S,1),1),1)   # the solid and everything under it
    return ((edt(~U)*h<=.5+h/2)&~U).sum()*h**3
def ves(x0,sg,V): zc=sg*(2.035+V["overall_len"]/2); H2=V["cyl_len"]/2; return lambda X,Y,Z:((X-x0)/3.85)**2+((Y-3.85)/3.85)**2+(np.maximum(0,np.abs(Z-zc)-H2)/V["head_depth"])**2<=1
def spi(L): return lambda X,Y,Z:((Y-3.85)**2+Z**2<=SP["D"]**2/4)&(X>=0)&(X<=L)
c=cover([lambda X,Y,Z:((X)**2+(Y-3.85)**2<=3.85**2)&(np.abs(Z)<=10)],(-6,6),(-12,12),9)
hand=((math.pi*(4.35**2-3.85**2)/2+2*3.85*.5)*20)+2*.5*(math.pi*3.85**2/2+7.7*3.85)   # side and top, then both flat ends (edges rounded: small)
A3["control_grid_over_hand"]=round(c/hand,3)
old=dict(t3=t3)
for nm,ph,L in(("phase 1",PH1,17.4),("whole base",ALL,26.1)):
    v=cover([ves(x,sg,V) for x,sg,V in ROOM if (x,sg) in ph]+[spi(L)],(-2,28),(-21,21),9)*1.10
    A3[nm]={"bags_m3":round(v),"bags_t":round(v*rho),"days_4_diggers":round(v*rho/(4*dig_t)),"days_8_diggers":round(v*rho/(8*dig_t)),"was_m3":B[nm]["bags_m3"],"mound_m3":B[nm]["mound_m3"],"half_buried_m3":B[nm]["half_buried_m3"],"bags_of_1_ft3":round(v/.0283168)}
    A3[nm]["least"]=min(("bags","mound","half_buried"),key=lambda k:A3[nm][k+"_m3"])
t3=A3["phase 1"]["bags_t"]
A3["belly_of_corridor_above_ground_m"]=round(3.85-SP["D"]/2,2)
def fits(d): return {"days":d,"within_30pct":d<=353.5,"within_505":d<=505,"within_648":d<=648}
d=t3/(4*dig_t); T4=setn(T3,{"T3":{"low":.7*d,"mid":d,"high":2*d}})
A3["days"]={nm:fits(round(sched(T4,k,t,m)[0])) for nm,(k,t,m) in {"low":("low",2,1),"middle":("mid",2,1),"high":("high",2,1),"middle, all twice as long":("mid",2,2),"middle, one team lost":("mid",1,1),"high, one team lost":("high",1,1)}.items()}
A3["rows_middle"]=sched(T4,"mid")[1]
A3["levers"]={nm:{k:run(k,T=T3,**a) for k in("mid","high")} for nm,a in(("8 diggers",dict(diggers=8)),("12 diggers",dict(diggers=12)),("8 diggers and 2 cranes",dict(diggers=8,cranes=2)),("slower diggers",dict(rate=10/14)),("slower diggers, 8 of them",dict(rate=10/14,diggers=8)))}
json.dump(A3,open("results_E484_A3.json","w"),indent=1); print(json.dumps({k:v for k,v in A3.items() if k!="rows_middle"},indent=1)); print([r for r in A3["rows_middle"] if r[0][0] in "TU"])
