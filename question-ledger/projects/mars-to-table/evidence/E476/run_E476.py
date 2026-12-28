"""E-476 part B checks on Rev FS. Usage: run_E476.py BUILT_FS_DIR RECORD_FR_DIR BUILT_FR_DIR. AI safety gate not yet passed (DR-25)."""
import json,glob,os,re,sys,collections,copy
FS,FR,FRB=sys.argv[1:4]; I=json.load(open("inputs_E476.json")); E=json.load(open("../E475/results_E475.json")); T={k:v["text"] for k,v in E["times"].items()}; out={}
load=lambda p: json.load(open(p)); S=sorted(os.path.basename(p)[:-5] for p in glob.glob(FR+"/D-*.json"))
fs={s:load(f"{FS}/manifest_{s}.json") for s in S}; fr={s:load(f"{FR}/{s}.json") for s in S}
MEANT={"D-611","D-400","D-610","D-001","D-002","D-003","D-004","D-005","D-006"}
def key(t): return (re.sub(r"REV F[RS]\b","REV",re.sub(r"Date 2026-12-(18|28)","Date",re.sub(r"Checked: .*?\(DR-25\)","Checked",t["text"]))),t["role"],t["size_pt"],tuple(round(x,2) for x in t["anchor"]),tuple(t.get("src") or []))
ch={}
for s in S:
    a,b=collections.Counter(map(key,fr[s]["texts"])),collections.Counter(map(key,fs[s]["texts"]))
    o=[k for k in("symbols","lines","holds","hold_refs") if json.dumps(fr[s][k],sort_keys=True)!=json.dumps(fs[s][k],sort_keys=True)]
    tb={k for k in fs[s]["title_block"] if fs[s]["title_block"][k]!=fr[s]["title_block"].get(k)}-{"rev","date","checked"}
    if a!=b or o or tb: ch[s]=dict(removed=sum((a-b).values()),added=sum((b-a).values()),other=o,title=sorted(tb))
out["B1"]={"changed":ch,"unexpected":sorted(set(ch)-MEANT)}; out["B1"]["pass"]=not out["B1"]["unexpected"]
def times(m):   # read the escape table back by position, not by the program
    rows={}; bad=[]; col=("growth_room","commons","system","segment")
    lab=[t for t in m["texts"] if re.match(r"(10|25|100) mm hole",t["text"]) and t.get("cell")]
    for l in lab:
        d=l["text"].split()[0]; r=sorted((t for t in m["texts"] if t.get("cell") and abs(t["cell"][1]-l["cell"][1])<1e-6 and t["cell"][0]>l["cell"][0] and t["cell"][0]<10.9),key=lambda t:t["cell"][0])
        for c,t in zip(col,r):
            got=t["text"].split(":")[0]; rows[f"{d}mm_{c}"]=got
    for k,v in T.items():
        if rows.get(k)!=v: bad.append((k,rows.get(k),v))
    return bad,len(rows)
bad,n=times(fs["D-611"]); c=E["R4_corridor"]["text"]; j=" ".join(t["text"] for t in fs["D-400"]["texts"])
head=" | ".join(t["text"] for t in fs["D-611"]["texts"] if "m3" in t["text"]); V=("520 to 743","488 to 697","2,732 to 3,903","78 m3")
out["B2"]={"cells":n,"bad":bad,"note10":f"{c} min to the escape floor, E-475" in j,"volumes":all(v in head for v in V)}; out["B2"]["pass"]=not bad and n==12 and out["B2"]["note10"] and out["B2"]["volumes"]
OLD=[r"1,000 m3",r"5,000 m3",r"never later than 3",r"about 3\.8 min",r"170 to 390",r"840 to 1,930",r"27 to 62",r"130 to 310",r"1\.7 to 3\.9",r"8\.4 to 19"]
def old(ms): return [(s,p) for s,m in ms.items() for p in OLD if re.search(p," ".join(t["text"] for t in m["texts"]))]
out["B3"]={"found":old(fs),"control_on_FR":len(old(fr))}; out["B3"]["pass"]=not out["B3"]["found"] and out["B3"]["control_on_FR"]>=10
def expand(x):
    r=set()
    for a,b in re.findall(r"SF-(\d+)(?: to SF-(\d+))?",x): r|=set(range(int(a),int(b or a)+1))
    return r
def levels(ms):
    leg=set()
    cells=[t for t in ms["D-600"]["texts"] if t.get("cell") and t["cell"][0]>15.1 and t["role"]=="tablecell"]
    for t in cells:
        leg|=expand(t["text"])
        for k,f in I["device_to_function"].items():
            if k!="src" and re.search(r"\b"+re.escape(k)+r"\b",t["text"]): leg|=expand(f)
    two=set(); selfa=set()
    for t in ms["D-610"]["texts"]:
        if t["text"].startswith("Catastrophic"): two|=expand(t["text"])
        if t["text"].startswith("Self-acting functions"): selfa|=expand(t["text"])
    return sorted(leg),sorted(leg-two-selfa),len(cells)
L=levels(fs); L0=levels(fr); out["B4"]={"credited":L[0],"without_level_2_or_type_test":L[1],"cells_read":L[2],"control_FR_missing":L0[1]}; out["B4"]["pass"]=not L[1] and {46,19,42}<=set(L0[1]) and L[2]>=15
m=copy.deepcopy(fs["D-611"])
for t in m["texts"]:
    if t["text"]==T["100mm_growth_room"]: t["text"]="1.7 to 3.9"
out["B5"]={"B2_catches":[b[0] for b in times(m)[0]],"B3_catches":old({"D-611":m})}; out["B5"]["pass"]=out["B5"]["B2_catches"]==["100mm_growth_room"] and len(out["B5"]["B3_catches"])==1
# B6: frame and overlaps, compared with Rev FR
def ov(m):
    r=set(); X=[t for t in m["texts"] if t["text"].strip()]
    out_=[t["text"][:60] for t in X if t["bbox"][0]<0.05 or t["bbox"][2]>16.75 or t["bbox"][1]<0.25 or t["bbox"][3]>10.8]
    for i,a in enumerate(X):
        for b in X[i+1:]:
            A,B=a["bbox"],b["bbox"]; w=min(A[2],B[2])-max(A[0],B[0]); h=min(A[3],B[3])-max(A[1],B[1])
            if w>0.02 and h>0.02: r.add((a["text"][:50],b["text"][:50]))
    cell=[t["text"][:70] for t in X if t.get("cell") and t["bbox"][2]>t["cell"][2]+0.005]
    return out_,r,cell
b6={}
for s in S:
    a,b=ov(fr[s]),ov(fs[s]); d=dict(outside=[x for x in b[0] if x not in a[0]],overlap=[x for x in b[1]-a[1]],cell=[x for x in b[2] if x not in a[2]])
    if any(d.values()): b6[s]=d
out["B6"]={"new_problems":b6,"pass":not b6}
out["pass"]=all(out[k]["pass"] for k in("B1","B2","B3","B4","B5","B6")); json.dump(out,open("results_E476.json","w"),indent=1); print(json.dumps(out,indent=1)[:5200])
