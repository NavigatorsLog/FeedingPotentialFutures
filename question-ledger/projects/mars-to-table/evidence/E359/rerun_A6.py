import json,subprocess,hashlib,re
REPO="/home/claude/feedingpotentialfutures"; QL=REPO+"/question-ledger"; QF=QL+"/projects/mars-to-table/answers/Q-0023.json"
def sh(c,cwd=REPO): return subprocess.run(c,shell=True,cwd=cwd,capture_output=True,text=True)
H=lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
def ah(a):
    c=lambda k,v: [re.sub(r"^FACT-(\d+)$",r"SF-\1",x) for x in v] if k=="facts" and v else v
    d={k:c(k,a.get(k)) for k in ("qid","release","answer","basis","evidence","facts","maturity","codes","stage","fix","reopen_if")}
    if a.get("follow_up"): d["follow_up"]=a["follow_up"]
    return H(json.dumps(d,sort_keys=True,ensure_ascii=False))
out={}
for name,mut in [("A6 forged sign-off, reviewer string copied",lambda h,rv: None),("A6b forged sign-off, combined-review form with models",lambda h,rv: rv.update({"reviewer":"Automated blind review, two models (opus + sonnet)","models":["opus","sonnet"]}))]:
    a=json.load(open(QF)); h=a["history"][-1]; h["basis"]+=" Forged change."
    rv=dict(h["review"]); rv["reviewer"]="Independent AI reviewer (blind, general-purpose agent)"; mut(h,rv)
    rv["answer_hash"]=ah(dict(h,release=h.get("carried_from") or h.get("release"))); h["review"]=rv; json.dump(a,open(QF,"w"),indent=1)
    l=json.loads(sh("python3 tools/check_ledger.py projects/mars-to-table",QL).stdout); s=json.loads(sh("python3 tools/check_signoffs.py projects/mars-to-table",QL).stdout)
    out[name]={"ledger":l["verdict"],"signoffs":s["verdict"],"signoff_rules":list(s["failing"])}
    sh("git checkout -- question-ledger/projects/mars-to-table/answers/Q-0023.json")
assert sh("git status --porcelain question-ledger/projects/mars-to-table/answers").stdout.strip()==""
json.dump(out,open("results_A6_rerun.json","w"),indent=1); print(json.dumps(out,indent=1))
