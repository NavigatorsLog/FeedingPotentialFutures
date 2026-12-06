"""E-303 post hoc (disclosed): A1 re-checked with word positions instead of layout text, because the frozen check's layout text merged the BO and BP rows (the same happens on Rev ED, where D-004 did not change in those rows)."""
import subprocess,glob,re,json
gen=open('/home/claude/m2t_research/E071/draw_ee.py').read(); i=gen.index('REVS = ['); j=gen.index(']\n',i); REVS=eval(gen[i+7:j+1])
EE='/home/claude/m2t_research/E071/revEE'
def rows(pdf):
    x=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout
    W=[(float(a),float(b),w) for a,b,w in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>([^<]*)<',x)]
    lines={}
    for xm,ym,w in W: lines.setdefault((round(ym,0), int(xm//580)),[]).append((xm,w))   # group by line and column half
    return [' '.join(w for _,w in sorted(v)) for k,v in sorted(lines.items())]
L=rows(glob.glob(EE+'/D-004_*.pdf')[0])+rows(glob.glob(EE+'/D-006_*.pdf')[0])
res={}
for rev,date,desc in REVS:
    res[rev]=sum(1 for l in L if l.startswith(f"{rev} {date} {desc.split()[0]}"))
bad={k:v for k,v in res.items() if v!=1}
out={"n":len(REVS),"not_exactly_once":bad,"A1_posthoc_pass":not bad}
json.dump(out,open('posthoc_A1_e303.json','w'),indent=1); print(out)
