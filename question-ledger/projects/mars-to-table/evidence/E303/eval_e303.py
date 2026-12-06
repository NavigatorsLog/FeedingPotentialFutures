"""E-303 evaluation (frozen before reading its output)."""
import subprocess,glob,json,re,os
ED='/home/claude/m2t_research/E071/revED'; EE='/home/claude/m2t_research/E071/revEE'; PKG='/home/claude/m2t_research/E071/Mars_to_Table_Drawing_Package_Inc2_RevEE.pdf'
def txt(f): return ' '.join(subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split())
norm=lambda s: re.sub(r'Sheet \d+ of \d+','Sheet n of N',re.sub(r'\bE[DE]\b','REV',s))
ALLOWED={'D-001','D-004','D-006','D-612'}; bad=[]; same=0
for f in sorted(glob.glob(EE+'/D-*.pdf')):
    n=os.path.basename(f)[:5]
    if n=='D-450' or n in ALLOWED: continue
    if norm(txt(f))==norm(txt(glob.glob(f'{ED}/{n}_*.pdf')[0])): same+=1
    else: bad.append(n)
gen=open('/home/claude/m2t_research/E071/draw_ee.py').read(); i=gen.index('REVS = ['); j=gen.index(']\n',i); REVS=eval(gen[i+7:j+1])
t4=txt(glob.glob(EE+'/D-004_*.pdf')[0]); t6=txt(glob.glob(EE+'/D-006_*.pdf')[0]); t1=txt(glob.glob(EE+'/D-001_*.pdf')[0])
def count(rev,date,desc,t): return t.count(f"{rev} {date} {desc[:40]}")
once=[r for r in REVS if count(*r,t4)+count(*r,t6)==1]
missing=[r[0] for r in REVS if count(*r,t4)+count(*r,t6)!=1]
t612=txt(glob.glob(EE+'/D-612_*.pdf')[0])
sp=json.load(open('e303_setpoints.json'))
out={"A1_every_revision_once":not missing,"A1_missing_or_dup":missing[:20],"A1_n":len(REVS),
     "A2_index_lists_D006":"D-006 Revision history (continued)" in t1,
     "B1_commons":("O2 low, commons (AT-C1-427) paramagnetic, 0.1 point down to 33.7% (meals, 670 m3/h) 33.6% 33.1%: SF-46" in t612),
     "B2":all(v["trip_minus_err_above_floor"] for v in [sp["commons"],sp["control"]["growth"],sp["control"]["spine"]]),
     "B3":t612.count("escape floor 100 mmHg (26.5%, DR-93)")==3 and "the limit is the DR-93 escape floor" in t612 and "PIO2 127 mmHg (33.7%)" not in t612,
     "control_pass":sp["control_pass"],"R3_same":same,"R3_unexpected":bad,"R3":not bad}
pages=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',PKG],capture_output=True,text=True).stdout).group(1)); out["R5"]=pages==53; out["pages"]=pages
json.dump(out,open('eval_e303.json','w'),indent=1); print(json.dumps(out))
