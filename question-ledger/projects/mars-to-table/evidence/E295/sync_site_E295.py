import os,shutil,filecmp
src='/home/claude/m2t_site2/site'; dst='/home/claude/feedingpotentialfutures/site'
skip={'assets/data/questions.json','files/question_ledger_questions_and_answers.csv','ledger.html'}; n=0
for root,_,fs in os.walk(src):
    for f in fs:
        rel=os.path.relpath(os.path.join(root,f),src)
        if rel in skip: continue
        d=os.path.join(dst,rel)
        if not os.path.exists(d) or not filecmp.cmp(os.path.join(root,f),d,shallow=False):
            os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy2(os.path.join(root,f),d); n+=1
print('copied',n)
# E-295 (after blind review P134): the repository site must match the build exactly, or the manifest is wrong there
extra=[]
for root,_,fs in os.walk(dst):
    for f in fs:
        rel=os.path.relpath(os.path.join(root,f),dst)
        if not os.path.exists(os.path.join(src,rel)): extra.append(rel)
if extra: print('EXTRA in repository site, not in build:',extra)
import sys; sys.path.insert(0,'/home/claude/m2t_site2/tools'); import release_docs as RD
vf=RD.verify_manifest(dst); print('repository manifest check:', 'PASS' if not vf else vf[:10])
