import json,sys,copy
A=json.load(open("e234_results_frozen.json")); B=json.load(open(sys.argv[1]))
M={"moon":201.1729,"mars":209.0729}
def cmp(a,b):
    out={}; ok=True
    for body in ("moon","mars"):
        sa=a[body]["subsystems_t"]; sb=b[body]; keys=sorted(set(sa)|set(sb))
        d={k:round(sb.get(k,0)-sa.get(k,0),3) for k in keys}
        big={k:v for k,v in d.items() if abs(v)>0.5}
        out[body]=dict(diff_t=d,over_0_5=big); ok=ok and not big
    return ok,out
res={}
res["R1"]={b:round(sum(B[b].values())-M[b],4) for b in ("moon","mars")}; res["R1_pass"]=all(abs(v)<=0.10 for v in res["R1"].values())
ok,res["R2"]=cmp(A,B); res["R2_agree"]=ok
res["C1"]={"moon":B.get("base_moon_t"),"mars":B.get("base_mars_t")}; res["C1_pass"]=abs(B["base_moon_t"]-117.1188)<=0.01 and abs(B["base_mars_t"]-126.4959)<=0.01
res["C2"]={"moon":B.get("after_DR61_moon_t"),"mars":B.get("after_DR61_mars_t")}; res["C2_pass"]=round(B["after_DR61_moon_t"],1)==201.0 and round(B["after_DR61_mars_t"],1)==208.6
D=copy.deepcopy(A)
for body,share in (("moon",20.73+2.667),("mars",23.73+3.053)):
    D[body]["subsystems_t"]["power generation"]+=share
dok,dout=cmp(D,B); res["C3_decoy_disagrees"]=(not dok) and all(abs(dout[b]["diff_t"].get("power generation",0))>10 for b in ("moon","mars"))
valid=res["C3_decoy_disagrees"]
res["verdict"]="VOID" if not valid else ("AGREE" if res["R1_pass"] and res["R2_agree"] else "DISAGREE")
res["maturity_raised"]=valid and res["R1_pass"] and res["R2_agree"] and res["C1_pass"] and (res["C2_pass"])
print(json.dumps(res,indent=1))
