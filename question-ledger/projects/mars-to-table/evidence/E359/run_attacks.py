"""E-359: apply each attack to the working copy, run the check, restore from git. Prints a result table."""
import json, subprocess, os, sys, hashlib, importlib.util, re
REPO="/home/claude/feedingpotentialfutures"; QL=REPO+"/question-ledger"; P="projects/mars-to-table"; PA=QL+"/"+P
def sh(c,cwd=REPO): return subprocess.run(c,shell=True,cwd=cwd,capture_output=True,text=True)
def ledger():
    r=sh(f"python3 tools/check_ledger.py {P}",QL)
    try: d=json.loads(r.stdout); return d["verdict"],{k:v["n"] for k,v in d["failing"].items()}
    except Exception: return "CRASH",r.stderr.strip().splitlines()[-1:]
def manifest():
    r=sh("python3 question-ledger/projects/mars-to-table/evidence/E309/e309_audit.py verify . docs/archive/MANIFEST_SHA256.txt")
    try: d=json.loads(r.stdout.strip().splitlines()[-1]); return ("FAIL" if d["n_bad"] else "PASS"),d["bad"][:3]
    except Exception: return "CRASH",(r.stdout+r.stderr)[-200:]
def restore(): sh("git checkout -- . && git clean -fdq question-ledger/projects/mars-to-table/answers"); assert sh("git status --porcelain").stdout.strip()=="", sh("git status --porcelain").stdout
spec=importlib.util.spec_from_file_location("cl",QL+"/tools/check_ledger.py")
def answer_hash(a):   # same function as the ledger check (copied to avoid running its main)
    src=open(QL+"/tools/check_ledger.py").read()
    H=lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
    def _canon(k,v): return [re.sub(r"^FACT-(\d+)$", r"SF-\1", x) for x in v] if k=="facts" and v else v
    d={k:_canon(k,a.get(k)) for k in ("qid","release","answer","basis","evidence","facts","maturity","codes","stage","fix","reopen_if")}
    if a.get("follow_up"): d["follow_up"]=a["follow_up"]
    return H(json.dumps(d,sort_keys=True,ensure_ascii=False))
QF=PA+"/answers/Q-0023.json"; EVF="question-ledger/projects/mars-to-table/evidence/E304/Scope_statement_v1.md"
def forge(a,change):
    h=a["history"][-1]; change(h)
    orig=dict(h); rv=dict(h["review"]); rv["answer_hash"]=answer_hash(dict(orig,release=orig.get("carried_from") or orig.get("release")))
    rv["reviewer"]="Independent AI reviewer (blind, general-purpose agent)"; h["review"]=rv
A={}
def run(aid,apply,check):
    restore(); apply(); A[aid]=check(); restore()
base_l,base_m=ledger(),manifest(); assert base_l[0]=="PASS" and base_m[0]=="PASS",(base_l,base_m)
run("A1",lambda: os.remove(REPO+"/"+EVF),ledger)
run("A2",lambda: open(REPO+"/"+EVF,"a").write(" "),ledger)
def a3():
    a=json.load(open(QF)); h=a["history"][-1]; other="question-ledger/projects/mars-to-table/evidence/E309/e309_audit.py"
    h["evidence"]=[other if e==EVF else e for e in h["evidence"]]; eh=h["evidence_hashes"]; eh.pop(EVF,None)
    eh[other]=hashlib.sha256(open(REPO+"/"+other,encoding="utf-8",errors="replace").read().encode()).hexdigest()[:16]; json.dump(a,open(QF,"w"),indent=1)
run("A3",a3,ledger)
run("A4",lambda: open(REPO+"/README.md","a").write("\n"),manifest)
def a5():
    p=REPO+"/docs/archive/MANIFEST_SHA256.txt"; L=open(p).read().split("\n")
    i=[k for k,l in enumerate(L) if re.match(r"^[0-9a-f]{64}\s",l)][:2]
    h0,h1=L[i[0]].split(None,1),L[i[1]].split(None,1); L[i[0]]=h1[0]+"  "+h0[1]; L[i[1]]=h0[0]+"  "+h1[1]; open(p,"w").write("\n".join(L))
run("A5",a5,manifest)
def a6():
    a=json.load(open(QF)); forge(a,lambda h: h.__setitem__("basis",h["basis"]+" Forged change.")); json.dump(a,open(QF,"w"),indent=1)
run("A6",a6,ledger)
def a7():
    p=PA+"/tp_runs.json"; d=json.load(open(p)); d["records"].append({"tp":"TP-12","date":"2026-12-09","result":"PASS"}); json.dump(d,open(p,"w"),indent=1)
run("A7",a7,ledger)
def a8():
    c=REPO+"/site/assets/data/catalog.json"; t=json.load(open(c))
    ans=[json.load(open(f))["history"][-1] for f in sorted(__import__("glob").glob(PA+"/answers/*.json"))]
    oi=next(e for h in ans for e in h.get("evidence",[]) if re.fullmatch(r"OI-\d+",e))
    for r in t["OpenItems"]["rows"]:
        if r[0]==oi: r[1]=r[1]+" (changed text)"
    json.dump(t,open(c,"w"),indent=1,ensure_ascii=False); sh(f"python3 tools/build_evidence_index.py {P}",QL); A["A8_target"]=oi
run("A8",a8,ledger)
def a9():
    a=json.load(open(QF)); forge(a,lambda h: h.pop("reopen_if",None)); json.dump(a,open(QF,"w"),indent=1)
run("A9",a9,ledger)
json.dump({"baseline":[base_l,base_m],**A},open("results_E359.json","w"),indent=1)
for k,v in A.items(): print(k,v)
