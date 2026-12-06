"""E-300 evaluation (frozen before reading its output). R1 phrases, R3 only intended sheets changed, R5 page count."""
import subprocess,glob,json,re,os
EB='/home/claude/m2t_research/E071/revEB'; EC='/home/claude/m2t_research/E071/revEC'
PKG='/home/claude/m2t_research/E071/Mars_to_Table_Drawing_Package_Inc2_RevEC.pdf'
V=json.load(open('e300_values.json'))['cells']
def txt(f): return ' '.join(subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split())
def norm(s): return re.sub(r'\bE[BC]\b','REV',s)
ALLOWED={'D-001','D-004','D-611','D-612','D-700'}
r3=[]; same=0
for f in sorted(glob.glob(EC+'/D-*.pdf')):
    n=os.path.basename(f)[:5]
    if n=='D-450' or n in ALLOWED: continue
    g=glob.glob(f'{EB}/{n}_*.pdf')[0]
    if norm(txt(f))==norm(txt(g)): same+=1
    else: r3.append(n)
t611=txt(glob.glob(EC+'/D-611_*.pdf')[0]); t700=txt(glob.glob(EC+'/D-700_*.pdf')[0]); t612=txt(glob.glob(EC+'/D-612_*.pdf')[0])
need=[V[k]['text'] for k in V]+['100 mmHg escape floor','Rule (DR-93)','unmasked crew out before 100 mmHg']
r1_present={p:(p in t611) for p in need}
r1_gone={p:(p not in t611 and p not in t700) for p in ['about 440','about 2,250','about 34']}
r2_rule={'D-612':'EAN36 on, leave; DR-93' in t612,'D-700':'EAN36 on, leave (DR-93)' in t700,'D-611':'masks at alarm' in t611}
pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',PKG],capture_output=True,text=True).stdout).group(1))
out={"R1_present":r1_present,"R1_old_gone":r1_gone,"R1":all(r1_present.values()) and all(r1_gone.values()),
     "R2_rule_drawn":r2_rule,"R2":all(r2_rule.values()),"R3_same":same,"R3_changed_unexpected":r3,"R3":not r3,"R5_pages":pages,"R5":pages==52}
json.dump(out,open('eval_e300.json','w'),indent=1); print(json.dumps({k:v for k,v in out.items() if not isinstance(v,dict)}))
