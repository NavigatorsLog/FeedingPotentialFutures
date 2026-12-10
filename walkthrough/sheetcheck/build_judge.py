"""Mix both arms' needs per sheet, hide the arm, build a blind judge packet. Key kept outside the packet."""
import json,random,os,shutil,glob,sys
DR="/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings"; D="/home/claude/m2t_site2/site/assets/data"
key={}; items=[]
for s in ["D-204","D-302","D-612"]:
    for arm in ["dsc","plain"]:
        for i,x in enumerate(json.load(open(f"/tmp/dsc_{s}_{arm}/needs.json"))[:8]): items.append((s,arm,x["need"]))
random.seed(4131); random.shuffle(items)
p="/tmp/dsc_judge"; os.makedirs(p+"/record/drawings",exist_ok=True)
for f in glob.glob(DR+"/D-*.json"): shutil.copy(f,p+"/record/drawings/")
for f in ["catalog.json","decisions.json"]: shutil.copy(f"{D}/{f}",p+"/record/")
shutil.copy("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/Earth_twin_test_procedures_v7.md",p+"/record/")
out=[]
for i,(s,arm,n) in enumerate(items):
    jid=f"J-{i+1:03d}"; key[jid]={"sheet":s,"arm":arm,"need":n}; out.append({"id":jid,"sheet":s,"need":n})
json.dump(out,open(p+"/needs.json","w"),indent=1); json.dump(key,open("/home/claude/feedingpotentialfutures/walkthrough/sheetcheck/judge_key.json","w"),indent=1)
print(len(out))
