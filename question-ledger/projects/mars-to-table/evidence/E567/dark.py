"""E-567 A6: which spots of the commons get too little escape light (page rays kept by light565b.py). AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
m=json.load(open(sys.argv[1])); V={k:v["v"] for k,v in json.load(open("/home/claude/e547w/inputs_E547.json"))["light"].items() if isinstance(v,dict) and "v" in v}; K=m["K"]; pi=[i for i,p in enumerate(m["P"]) if p[0]=="C1"]; ix={i:k for k,i in enumerate(pi)}; lj=[j for j,l in enumerate(K) if l[0]=="C1"]; A=np.zeros((len(lj),len(pi)))
for j,i,g in m["S"]:
    if i in ix and j in lj: A[lj.index(j),ix[i]]=g*V["lamp_lm"]/np.pi
E=A.sum(0); o=E-A.max(0); X=[(round(4.35-m["P"][i][1],2),round(-10.08-m["P"][i][2],2)) for i in pi]
b=sorted((X[k],round(float(E[k]),2),round(float(o[k]),2)) for k in range(len(pi)) if E[k]<1.1 or o[k]<.55); print(len(b)); [print(x) for x in b]
