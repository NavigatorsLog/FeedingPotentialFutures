import csv,sys,json,re
def load(p): return list(csv.DictReader(open(p)))
def check(rows):
    num=lambda x: float(x) if x not in ("",None) else None
    out={}
    s={b:sum(num(r[b+"_t"]) for r in rows if r["line"] in ("M-01","M-02","M-03","M-04","M-05","M-06")) for b in ("moon","mars")}
    out["R1"]=abs(s["moon"]-204.8)<=0.05 and abs(s["mars"]-213.4)<=0.05; out["sums"]={k:round(v,2) for k,v in s.items()}
    f=["in_ESM_boundary","source","maturity","uncertainty_basis","owner","status"]
    out["R2"]=all(all(r[k].strip() for k in f) for r in rows)
    bad=[]
    for r in rows:
        has=num(r["moon_t"]) is not None or num(r["mars_t"]) is not None
        if r["status"].startswith("Not costed") and has: bad.append(r["line"])
        if has and not re.search(r"(E-\d+|DR-\d+|OI-\d+)",r["source"]): bad.append(r["line"])
    out["R3"]=not bad; out["R3_bad"]=bad
    out["R4_uncosted_in_boundary"]=[r["line"] for r in rows if r["in_ESM_boundary"]=="yes" and num(r["moon_t"]) is None and num(r["mars_t"]) is None]
    return out
rows=load(sys.argv[1])
res={"C1":check(rows)}
dec=[dict(r) for r in rows]+[{"line":"D-99","item":"planted decoy","in_ESM_boundary":"yes","moon_t":"0.5","mars_t":"0.5","source":"","maturity":"1","uncertainty_basis":"x","owner":"x","status":"Costed"}]
res["C2"]=check(dec)
fl=[dict(r) for r in rows]
for r in fl:
    if r["line"]=="M-06": r["moon_t"]=str(-float(r["moon_t"])); r["mars_t"]=str(-float(r["mars_t"]))
res["C3"]=check(fl)
res["controls_ok"]= (not res["C2"]["R3"]) and ("D-99" in res["C2"]["R3_bad"]) and (not res["C3"]["R1"])
res["verdict"]="PASS" if res["controls_ok"] and res["C1"]["R1"] and res["C1"]["R2"] and res["C1"]["R3"] else ("VOID" if not res["controls_ok"] else "FAIL")
print(json.dumps(res,indent=1))
