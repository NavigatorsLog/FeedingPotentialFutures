import json, re, shutil, subprocess, sys
S="/tmp/c2/m2t"; REAL="/home/claude/m2t_site2"
sys.path.insert(0, S+"/tools")
def gate():
    r=subprocess.run(f"python3 -c \"import sys;sys.path.insert(0,'tools');import release_gate,json;print(json.dumps(release_gate.build_and_check('site')))\"",shell=True,cwd=S,capture_output=True,text=True)
    try: f=json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return "CRASH",(r.stderr or r.stdout)[-300:]
    return ("FAIL" if f else "PASS"), [x[:140] for x in f[:3]]
def gloss():
    r=subprocess.run("python3 tools/check_gloss.py site",shell=True,cwd=S,capture_output=True,text=True)
    return "PASS" if '"verdict": "PASS"' in r.stdout else "FAIL"
def edit(page, old, new, count=1):
    p=f"{S}/site/{page}"; t=open(p).read(); assert old in t,(page,old); open(p,"w").write(t.replace(old,new,count))
def restore(page): shutil.copy(f"{REAL}/site/{page}", f"{S}/site/{page}")
assert gate()[0]=="PASS" and gloss()=="PASS"
R={}
for cid,page,old,new in [
 ("C1","adopt.html","53 sheets","52 sheets"),
 ("C2","drawings.html","Rev EQ","Rev EP"),
 ("C3","drawings.html",None,None),
 ("C4","why.html","</main>","<p>The ZQXR loop is sized later.</p></main>"),
 ("C5","why.html","</main>","<p>The design peak load is 297.5 kW.</p></main>")]:
    if cid=="C3":
        t=open(f"{S}/site/{page}").read(); m=re.search(r"(\d+) are still open",t); old=m.group(0); new=f"{int(m.group(1))+1} are still open"
    edit(page,old,new); R[cid]={"edit":[old,new],"gate":gate(),"gloss":gloss()}; restore(page)
assert gate()[0]=="PASS" and gloss()=="PASS"
json.dump(R,open("results_C.json","w"),indent=1)
for k,v in R.items(): print(k,v)
