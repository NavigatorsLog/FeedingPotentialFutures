"""R-07 matcher. Frozen before matching. For each finding, report which quoted values appear in the pdftotext text of the named Rev EA sheet.
Normalization: case-insensitive; thin/no-break spaces to space; unicode subscripts to digits; 'kg/day' and 'kg/d' treated alike.
A plain number token matches only as a whole number (not inside a longer number): 1.5 does not match 11.5 or 1.55."""
import json,re,subprocess,sys,glob,os
REV=sys.argv[1]; Q=json.load(open(sys.argv[2])); out=sys.argv[3]
sub=str.maketrans('₀₁₂₃₄₅₆₇₈₉   ','0123456789   ')
txt={}
def sheet(s):
    if s not in txt:
        f=glob.glob(f'{REV}/{s}_*.pdf')
        t=subprocess.run(['pdftotext','-layout',f[0],'-'],capture_output=True,text=True).stdout if f else ''
        txt[s]=t.translate(sub).lower().replace('kg/day','kg/d')
    return txt[s]
def hit(t,v):
    v=v.translate(sub).lower().replace('kg/day','kg/d')
    if re.fullmatch(r'[\d.,]+%?',v):
        return re.search(r'(?<![\d.,])'+re.escape(v)+r'(?![\d]|[.,]\d)',t) is not None
    return v in t
res={}
for k,val in Q.items():
    if k.startswith('_'): continue
    if k in('pos_control','neg_control'):
        res[k]={s:{v:hit(sheet(s),v) for v in vs} for s,vs in val.items() if not s.startswith('_')}; continue
    s,vs=val; t=sheet(s)
    h={v:hit(t,v) for v in vs}
    res[k]={"sheet":s,"found":[v for v in vs if h[v]],"missing":[v for v in vs if not h[v]],"all_present":all(h.values()) if vs else None}
json.dump(res,open(out,'w'),indent=1)
for s in sorted(txt): open(f'text_{REV.rstrip("/").split("/")[-1]}_{s}.txt','w').write(txt[s])
