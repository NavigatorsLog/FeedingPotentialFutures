import json
R=8.314; T=295.0; P=56500.0; O2=0.34; MN2=0.028
n2_kg=0.32; halves=2; V_total=1280.5; drains=[159,159,159,159,246,246,246,246]
room_share=V_total*159/(2*159+2*246)
def atm(V):
    n=P*V/(R*T); add=halves*n2_kg/MN2
    return dict(volume_m3=round(V,1),o2_after_pct=round(100*O2*n/(n+add),3),pressure_rise_pct=round(100*add/n,3))
r=atm(room_share); d=atm(1.0)
R1=lambda x: x["o2_after_pct"]>=33.0 and x["pressure_rise_pct"]<1.0
def m13(drain_lo,drain_hi,bot=(0.5,0.7)):
    return [8*(2.6*bot[0]+0.32)+sum(drains)*drain_lo+8*2, 8*(2.6*bot[1]+0.32)+sum(drains)*drain_hi+8*5]
open_=m13(0.20,65/200); c2=m13(0.20,0.90)
E238={"moon":[1.9497,4.5214],"mars":[1.9508,4.5417]}; E238_m13=[353.0,1515.1]
E233x={"moon":[1.9995,4.0366],"mars":[2.0006,4.0569]}
out=dict(room=r,R1=R1(r),C1_decoy=d,C1_pass=not R1(d),M13_open_kg=[round(v,1) for v in open_],C2_m13_high=round(c2[1],1),C2_pass=abs(c2[1]-E238_m13[1])<=0.1)
for b in ("moon","mars"):
    lo=E238[b][0]+(open_[0]-E238_m13[0])/1000; hi=E238[b][1]+(open_[1]-E238_m13[1])/1000
    base={"moon":204.76,"mars":213.45}[b]
    out[b]=dict(added_t=[round(lo,4),round(hi,4)],shift_vs_E233=[round(lo-E233x[b][0],3),round(hi-E233x[b][1],3)],
      R3_update=abs(lo-E233x[b][0])>0.5 or abs(hi-E233x[b][1])>0.5,new_total_t=[round(base+0.0196+lo,2),round(base+0.0196+hi,2)])
ok=out["C1_pass"] and out["C2_pass"]
out["verdict"]="VOID" if not ok else ("PASS" if out["R1"] else "FAIL")
print(json.dumps(out,indent=1))
