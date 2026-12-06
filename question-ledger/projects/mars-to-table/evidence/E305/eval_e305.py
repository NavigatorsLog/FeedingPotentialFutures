"""E-305 evaluation (frozen before reading its output)."""
import subprocess,glob,json,re,os
EE='/home/claude/m2t_research/E071/revEE'; EF='/home/claude/m2t_research/E071/revEF'; PKG='/home/claude/m2t_research/E071/Mars_to_Table_Drawing_Package_Inc2_RevEF.pdf'
def txt(f): return ' '.join(subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split())
norm=lambda s: re.sub(r'\bE[EF]\b','REV',s)
ALLOWED={'D-001','D-006','D-612','D-700'}; bad=[]; same=0
for f in sorted(glob.glob(EF+'/D-*.pdf')):
    n=os.path.basename(f)[:5]
    if n=='D-450' or n in ALLOWED: continue
    if norm(txt(f))==norm(txt(glob.glob(f'{EE}/{n}_*.pdf')[0])): same+=1
    else: bad.append(n)
t612=txt(glob.glob(EF+'/D-612_*.pdf')[0]); t700=txt(glob.glob(EF+'/D-700_*.pdf')[0])
r1={"612_growth":"O2 low, growth room (AT-Gn-108 set; at alarm: EAN36 on, leave; DR-95)" in t612,
    "612_commons":"O2 low, commons (AT-C1-427; at alarm: EAN36 on, leave; DR-95)" in t612,
    "612_spine":"O2 low, spine (AT-SP-101; at alarm: EAN36 on, leave; DR-95)" in t612,
    "700_lowO2":"Low O2 (crew) AT-SP-101, AT-Gn-108, AT-C1-427 EAN36 on, go to habitat (DR-95)" in t700,
    "700_depress":"EAN36 on, leave; spine: leave segment now (DR-93)" in t700}
m=re.search(r'Low O2 \(crew\) ([^E]*)EAN36',t700); row=m.group(1) if m else ''
r2={a:(a in row) for a in ('AT-Gn-108','AT-C1-427','AT-SP-101')}
pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',PKG],capture_output=True,text=True).stdout).group(1))
out={"R1":all(r1.values()),"r1":r1,"R2":all(r2.values()),"r2":r2,"R3_same":same,"R3_unexpected":bad,"R3":not bad,"R5":pages==53}
json.dump(out,open('eval_e305.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if not isinstance(v,dict)}))
