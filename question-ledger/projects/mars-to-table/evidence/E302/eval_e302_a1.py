"""E-302 evaluation (amendment A1: wording "not yet passed" normalized for the R3 comparison, at Christopher's request 2026-12-05)."""
import subprocess,glob,json,re,os
EC='/home/claude/m2t_research/E071/revEC'; ED='/home/claude/m2t_research/E071/revED'; PKG='/home/claude/m2t_research/E071/Mars_to_Table_Drawing_Package_Inc2_RevED.pdf'
def txt(f): return ' '.join(subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split())
norm=lambda s: re.sub(r"\bE[CD]\b","REV",s.replace("safety gate not yet passed","safety gate not passed").replace("has not yet been passed","was not passed"))
ALLOWED={'D-001','D-004','D-100','D-610','D-612'}; bad=[]; same=0
for f in sorted(glob.glob(ED+'/D-*.pdf')):
    n=os.path.basename(f)[:5]
    if n=='D-450' or n in ALLOWED: continue
    if norm(txt(f))==norm(txt(glob.glob(f'{EC}/{n}_*.pdf')[0])): same+=1
    else: bad.append(n)
T={n:txt(glob.glob(f'{ED}/{n}_*.pdf')[0]) for n in ('D-100','D-610','D-612')}
present={'D-612 O2':'down to 33.7% (meals, 670 m3/h)' in T['D-612'],'D-612 CO2':'up to 3,883 ppm (meals, 670 m3/h)' in T['D-612'],
 'D-612 note':'With 670 m3/h of habitat air during meals the commons stays at or above 127 mmHg' in T['D-612'],
 'D-610':'670 during meals (DR-94)' in T['D-610'],'D-100':'670 m3/h during meals (DR-94)' in T['D-100']}
gone={p:(p not in T['D-612']) for p in ['down to 33.6% (long meal)','5,241','Long meals take the commons to about 126 mmHg']}
pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',PKG],capture_output=True,text=True).stdout).group(1))
co2=json.load(open('e302_co2.json'))
out={"R1":all(present.values()) and all(gone.values()),"present":present,"gone":gone,"R2":co2["R2_pass"],"R3_same":same,"R3_unexpected":bad,"R3":not bad,"R5":pages==52,"pages":pages}
json.dump(out,open('eval_e302_a1.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if not isinstance(v,dict)}))
