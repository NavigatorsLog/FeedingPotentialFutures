"""E-247: adds D10S, the source-tied number test (OI-271). Report-only until E-247's decision rule says otherwise; the old D1 to D20 results are unchanged.
E-058 automated drawing check (DS-001), with D14 and D15 (E-109), D16 and D17 (E-111), D18 and D19 (E-114). Usage: python3 check_e114d.py manifest_dir out.json CHECK_ID"""
import math, json, sys, re, glob, itertools, os
D=sys.argv[1]; MS={}
for p in sorted(glob.glob(os.path.join(D,'manifest_*.json'))):
    m=json.load(open(p))
    if not m.get('decoy'): MS[m['sheet']]=m
REG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'registry_e247.json')))['values']
UNITS=r'(kW|kg/m3|kg/d|kPa|%|m3|m2|m|mm|degC|ppm|mmHg|L|V|A|kg|h|d|min|umol/J|W|t|in)'
IDPAT=r'\b[A-Z][A-Z0-9]*(?:-[A-Z0-9n]+)+\b'          # tags, line ids, refs (C-245, OI-98, NS-G1-01, D-300, CO2-G1-01)
EXEMPT_ROLES={'titleblock','ref','tag','lineid','hold','sheetref','index'}
SERV=r'^(E|W|NS|CD|A|CO2|O2|CW|SOL|OG|FG|HW|HFE|WW)-[A-Z0-9n]+-\d{2}$'  # E-187 amendment: WW galley wastewater service  # E-171 amendment: HFE outside coolant service (DR-65)  # E-065 amendment A1: OG off-gas service
TB=['project','title','number','sheet','rev','date','originator','status','scale','units','size','generated_from']
fail={f'D{i}':[] for i in range(1,20)}
CHECK_ID=sys.argv[3] if len(sys.argv)>3 else None
EXEMPT_D14=set()  # named exemptions only (E-109 rule): entries 'sheet|text'
EXEMPT_D16=set()  # named exemptions only (E-111 rule): entries 'sheet|text'
EXEMPT_D18=set(); EXEMPT_D19=set()  # named exemptions only (E-114 rule)
N=len(MS); sheets=set(MS)
if N<22: print('D0 FAIL: only',N,'sheets found; expected 22 (E-103 amendment A1)'); json.dump({'counts':{'D0':1},'PASS':False},open(sys.argv[2],'w')); sys.exit(1)
d002=MS.get('D-002',{}); symlegend=set(d002.get('symbol_legend',[]))
abbr=set(MS.get('D-001',{}).get('abbreviations',{}).keys())
REVCODES={m['title_block'].get('rev') for m in MS.values()}|{x['text'].strip() for sh_ in ('D-001','D-004') for x in MS.get(sh_,{}).get('texts',[]) if re.fullmatch(r'[A-Z]{1,2}',x['text'].strip())}
tagtype={}
def nums(s):
    s=re.sub(IDPAT,' ',s); s=re.sub(r'HOLD \d+',' ',s); s=re.sub(r'\d{4}-\d{2}-\d{2}',' ',s)
    return re.findall(r'(?<![A-Za-z])(\d[\d,]*\.?\d*)',s)
def srcs_of(t):
    v=t.get('src') or []
    return [v] if isinstance(v,str) else list(v)
REG_BY_SRC={}
for r in REG: REG_BY_SRC.setdefault(r['src'],[]).append(r)
def matches_src(tok,srcs):   # E-247 D10S: the number must equal (at the shown precision) a value registered to one of the text's own cited sources
    x=float(tok.replace(',','')); dec=len(tok.split('.')[1]) if '.' in tok else 0
    pool=[r for s_ in srcs for r in REG_BY_SRC.get(s_,[])]
    if not pool: return 'gap'
    return 'ok' if any(abs(round(r['v'],dec)-x)<1e-9 or (dec==0 and abs(r['v']-x)<=0.5) for r in pool) else 'mismatch'
D10S=[]; CANDS=[]
def matches(tok):
    x=float(tok.replace(',','')); dec=len(tok.split('.')[1]) if '.' in tok else 0
    return any(abs(round(r['v'],dec)-x)<1e-9 or (dec==0 and abs(r['v']-x)<=0.5) for r in REG)
for s,m in MS.items():
    tb=m.get('title_block',{})
    miss=[k for k in TB if not str(tb.get(k,'')).strip()]
    if miss or tb.get('sheet')!=f"{m['index_no']} of {N}": fail['D1'].append((s,miss,tb.get('sheet')))
    keys={(k['kind'],k['style']) for k in m.get('key',[])}
    for ln in m.get('lines',[]):
        if (ln['kind'],ln['style']) not in keys: fail['D2'].append((s,'line',ln['kind'],ln['style']))
    for sy in m.get('symbols',[]):
        if s!='D-002' and sy['type'] not in symlegend: fail['D2'].append((s,'symbol',sy['type']))
    seen=set()
    for sy in m.get('symbols',[]):
        t=sy.get('tag')
        if not t or sy.get('ref'): continue
        if t in seen: fail['D3'].append((s,'dup',t))
        seen.add(t)
        if tagtype.setdefault(t,sy['type'])!=sy['type']: fail['D3'].append((s,'type-mismatch',t))
    texts=[t['text'] for t in m.get('texts',[])]
    for ln in m.get('lines',[]):
        if ln.get('unlabeled_ok'): continue
        if not re.match(SERV,ln.get('id','')) or not any(ln['id'] in t for t in texts): fail['D4'].append((s,ln.get('id')))
    for o in m.get('offsheet',[]):
        if o['to'] not in sheets: fail['D5'].append((s,o['to']))
    for ti_,t in enumerate(m.get('texts',[])):
        if t['role'] in EXEMPT_ROLES: continue
        ns=nums(t['text'])
        if not ns: continue
        if t['role']=='tablecell' and t.get('unit_in_header'): pass
        elif not re.search(r'\d[\d,]*\.?\d*\s*'+UNITS+r'\b',t['text']) and not re.search(r'\d\s*'+UNITS,t['text']):
            fail['D6'].append((s,t['text']))
        if not t.get('src'): fail['D10'].append((s,'nosrc',t['text']))
        for tok in ns:
            if not matches(tok): fail['D10'].append((s,'value',tok,t['text']))
            if t.get('src'):
                r_=matches_src(tok,srcs_of(t))
                if r_!='ok': D10S.append({'sheet':s,'kind':r_,'tok':tok,'src':srcs_of(t),'text':t['text']})
                elif matches(tok): CANDS.append({'sheet':s,'ti':ti_,'tok':tok,'src':srcs_of(t)})   # passes both tests: a fair place to plant
    refs=set(m.get('hold_refs',[])); hold=m.get('holds',{})
    for h in refs:
        if h not in hold or not re.match(r'^OI-\d+',hold[h]): fail['D7'].append((s,h))
    for t in m.get('texts',[]):
        if t['size_pt']<6: fail['D9'].append((s,'small',t['text'],t['size_pt']))
    bx=[(t['text'],t['bbox']) for t in m.get('texts',[]) if not t.get('in_symbol')]
    ov=lambda a,b: a[0]<b[2]-0.01 and b[0]<a[2]-0.01 and a[1]<b[3]-0.01 and b[1]<a[3]-0.01
    for (ta,a),(tb_,b) in itertools.combinations(bx,2):
        if ov(a,b): fail['D9'].append((s,'overlap',ta,tb_))
    for t in m.get('texts',[]):
        if t['role']=='titleblock': continue
        b=t['bbox']
        if b[0]<16.75 and b[2]>11.15 and b[1]<1.95 and b[3]>0.25: fail['D9'].append((s,'in-title-block',t['text']))
    for t in m.get('texts',[]):
        if t.get('in_symbol'): continue
        for sy in m.get('symbols',[]):
            if sy.get('allow_text_over'): continue
            if ov(t['bbox'],sy['bbox']): fail['D9'].append((s,'text-on-symbol',t['text'],sy.get('tag'),sy['type']))
    for t in texts:
        if '—' in t or '[CL' in t or 'Claude' in t: fail['D11'].append((s,t))
    for t in texts:
        for tok in re.findall(r'\b[A-Z][A-Z0-9]{1,5}\b',re.sub(IDPAT,' ',t)):
            if tok in REVCODES and (t.strip()==tok or t.strip()=='REV '+tok): continue  # E-178 amendment: revision codes where they are meant to appear
            if tok not in abbr and not re.match(r'^(D|G|C|SP)\d*$',tok) and tok not in {'A','B','N','OF','TO','FROM'}: fail['D12'].append((s,tok))
fail.setdefault('D13',[])
for s,m in MS.items():
    for t in m.get('texts',[]):
        cb=t.get('cell')
        if cb and t.get('bbox') and (t['bbox'][2] > cb[2] + 0.005 or t['bbox'][0] < cb[0] - 0.005): fail['D13'].append((s,t['text'][:60],round(t['bbox'][2]-cb[2],3)))

# ---- E-109 D14: shape outline passes through a text box ----
def seg_hits_box(p,q,b):
    x0,y0,x1,y1=b
    # Liang-Barsky clip
    dx=q[0]-p[0]; dy=q[1]-p[1]; t0,t1=0.0,1.0
    for pp,qq in ((-dx,p[0]-x0),(dx,x1-p[0]),(-dy,p[1]-y0),(dy,y1-p[1])):
        if pp==0:
            if qq<0: return False
        else:
            r=qq/pp
            if pp<0:
                if r>t1: return False
                if r>t0: t0=r
            else:
                if r<t0: return False
                if r<t1: t1=r
    return True
for s_,m in MS.items():
    shapes=[sh for sh in m.get('shapes',[]) if sh.get('lw',0)>=0.8 and 'polys' in sh]
    if 'shapes' not in m: fail['D14'].append((s_,'no shape record in manifest'))
    for t in m.get('texts',[]):
        if t.get('role')=='titleblock' or not t.get('bbox') or f"{s_}|{t['text']}" in EXEMPT_D14: continue
        b=t['bbox']; e=0.015; bb=(b[0]+e,b[1]+e,b[2]-e,b[3]-e)
        if bb[2]<=bb[0] or bb[3]<=bb[1]: continue
        hit=False
        for sh in shapes:
            for poly in sh['polys']:
                for p,q in zip(poly,poly[1:]):
                    if seg_hits_box(p,q,bb): hit=True; break
                if hit: break
            if hit: fail['D14'].append((s_,t['text'][:60],sh['kind'])); break
# ---- E-109 D15: title block currency ----
revs={(m['title_block'].get('rev'),m['title_block'].get('date')) for m in MS.values()}
if len(revs)!=1: fail['D15'].append(('rev/date differ across sheets',sorted(map(str,revs))))
d1=MS.get('D-001',{}); tx=d1.get('texts',[])
for s_,m in MS.items():
    tb=m['title_block']; rev=tb.get('rev'); date=tb.get('date')
    rows=[t for t in tx if t['text'].strip()==rev and t.get('bbox')]
    rowdate=None
    for r in rows:
        yc=(r['bbox'][1]+r['bbox'][3])/2
        for t in tx:
            if t.get('bbox') and re.fullmatch(r'\d{4}-\d{2}-\d{2}',t['text'].strip()) and abs((t['bbox'][1]+t['bbox'][3])/2-yc)<0.03: rowdate=t['text'].strip()
    if rowdate!=date: fail['D15'].append((s_,'date vs revision history',date,rowdate))
    if CHECK_ID is None or CHECK_ID not in str(tb.get('checked','')): fail['D15'].append((s_,'checked line',tb.get('checked'),CHECK_ID))
# ---- E-111 D16: a drawn line (not table grid, not title block) passes through a text box ----
for s_,m in MS.items():
    if 'drawn_lines' not in m: fail['D16'].append((s_,'no line record in manifest')); continue
    lns=[l for l in m['drawn_lines'] if 'pts' in l and l.get('lw',0)>=0.3 and l['cls'] not in ('table','titleblock')]
    for t in m.get('texts',[]):
        if t.get('role')=='titleblock' or not t.get('bbox') or f"{s_}|{t['text']}" in EXEMPT_D16: continue
        b=t['bbox']; e=0.015; bb=(b[0]+e,b[1]+e,b[2]-e,b[3]-e)
        if bb[2]<=bb[0] or bb[3]<=bb[1]: continue
        hit=None
        for l in lns:
            for p,q in zip(l['pts'],l['pts'][1:]):
                if seg_hits_box(p,q,bb): hit=l['cls']; break
            if hit: break
        if hit: fail['D16'].append((s_,t['text'][:60],hit))
# ---- E-111 D17: table cell text taller than its row (text box shrunk 0.015 in must sit inside the cell) ----
for s_,m in MS.items():
    for t in m.get('texts',[]):
        cb=t.get('cell'); b=t.get('bbox')
        if not cb or not b: continue
        e=0.015
        if b[3]-e>cb[3] or b[1]+e<cb[1]: fail['D17'].append((s_,t['text'][:60],round(b[3]-e-cb[3],3),round(cb[1]-(b[1]+e),3)))
# ---- E-119 D20: text ink touches line ink (rendered at 300 dpi, M2T_INK layers) ----
EXEMPT_D20 = {}
try:
    from PIL import Image as _Im
    import numpy as _np, glob as _gl
    from scipy.ndimage import binary_dilation as _dil
    fail.setdefault('D20', [])
    for s_, m in MS.items():
        stem = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1] + '/x')), 'ink', os.path.splitext(m['file'])[0]) if m.get('file') else None
        if not stem or not os.path.exists(stem + '_ink_text.png'): fail['D20'].append((s_, 'no ink layers (build with M2T_INK=1)')); continue
        def _dark(f):
            a = _np.asarray(_Im.open(f).convert('RGBA')).astype(float) / 255.0
            rgb = a[..., :3] * a[..., 3:4] + (1 - a[..., 3:4]); return (1 - rgb.min(axis=2)) >= 0.35
        T = _dark(stem + '_ink_text.png'); L = _dark(stem + '_ink_line.png'); Hh, Ww = T.shape; dp = 300
        for t in m.get('texts', []):
            if t.get('role') == 'titleblock' or not t.get('bbox') or f"{s_}|{t['text']}" in EXEMPT_D20: continue
            x0, y0, x1, y1 = t['bbox']; c0 = max(int(x0 * dp) - 2, 0); c1 = min(int(x1 * dp) + 3, Ww); r0 = max(Hh - int(y1 * dp) - 3, 0); r1 = min(Hh - int(y0 * dp) + 2, Hh)
            if c1 <= c0 or r1 <= r0: continue
            tt = _dil(T[r0:r1, c0:c1], iterations=1); n = int((tt & L[r0:r1, c0:c1]).sum())
            if n >= 3: fail['D20'].append((s_, t['text'][:60], n, [round(v, 3) for v in t['bbox']]))
except ImportError as e:
    fail.setdefault('D20', []).append(('import', str(e)))

# ---- E-114 D18 (visible line band through text) and D19 (line hidden under fills) ----
def _pip(x,y,poly):
    c=False; n=len(poly)
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/((y2-y1) or 1e-12)+x1: c=not c
    return c
def _covered(x,y,z,fills):
    for f in fills:
        if f['zorder']>z:
            for poly in f['polys']:
                if len(poly)>2 and min(p[0] for p in poly)<=x<=max(p[0] for p in poly) and min(p[1] for p in poly)<=y<=max(p[1] for p in poly) and _pip(x,y,poly): return True
    return False
def _samples(p,q,step):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,int(L/step))
    return [(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n) for i in range(n+1)],L
for s_,m in MS.items():
    if 'fills' not in m: fail['D18'].append((s_,'no fill record in manifest')); continue
    fills=[f for f in m['fills'] if 'polys' in f]
    lns=[l for l in m.get('drawn_lines',[]) if 'pts' in l and l.get('lw',0)>=0.3 and l['cls'] not in ('table','titleblock') and str(l.get('color','')).lower()!='#ffffff']
    for t in m.get('texts',[]):
        if t.get('role')=='titleblock' or not t.get('bbox') or f"{s_}|{t['text']}" in EXEMPT_D18: continue
        b=t['bbox']; e=0.015
        hit=None
        for l in lns:
            hw=l['lw']/72/2; bb=(b[0]+e-hw,b[1]+e-hw,b[2]-e+hw,b[3]-e+hw)
            if bb[2]<=bb[0] or bb[3]<=bb[1]: continue
            for p,q in zip(l['pts'],l['pts'][1:]):
                if not seg_hits_box(p,q,bb): continue
                pts,_=_samples(p,q,0.005)
                if any(bb[0]<=x<=bb[2] and bb[1]<=y<=bb[3] and not _covered(x,y,l['zorder'],fills) for x,y in pts): hit=l['cls']; break
            if hit: break
        if hit: fail['D18'].append((s_,t['text'][:60],hit))
    for l in m.get('drawn_lines',[]):
        if 'pts' not in l or l['cls'] in ('table','titleblock','frame') or str(l.get('color','')).lower()=='#ffffff': continue
        tot=0; cov=0
        for p,q in zip(l['pts'],l['pts'][1:]):
            pts,_=_samples(p,q,0.01)
            for x,y in pts:
                tot+=1; cov+=_covered(x,y,l['zorder'],fills)
        Ltot=sum(math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(l['pts'],l['pts'][1:]))
        key=f"{s_}|{l['cls']}|{round(l['pts'][0][0],2)},{round(l['pts'][0][1],2)}"
        if Ltot>0.1 and tot and cov/tot>=0.95 and key not in EXEMPT_D19: fail['D19'].append((s_,l['cls'],[round(v,2) for v in l['pts'][0]],round(cov/tot,2)))
idx=MS.get('D-001',{}).get('index',[])
if {r['number'] for r in idx}!=sheets or any(MS[r['number']]['title_block']['rev']!=r['rev'] for r in idx if r['number'] in MS): fail['D8'].append(('index',sorted(r['number'] for r in idx),sorted(sheets)))
for k in fail: fail[k]=sorted(set(map(lambda x: json.dumps(x),fail[k])))
res=dict(counts={k:len(v) for k,v in fail.items()},PASS=all(not v for v in fail.values()),fail=fail)
if os.environ.get('E247_CANDS'): json.dump(CANDS,open(os.environ['E247_CANDS'],'w'))
res['D10S']={'n':len(D10S),'gap':sum(1 for x in D10S if x['kind']=='gap'),'mismatch':sum(1 for x in D10S if x['kind']=='mismatch'),'items':D10S}   # E-247 report-only
json.dump(res,open(sys.argv[2],'w'),indent=1); print(json.dumps(res['counts']),'PASS' if res['PASS'] else 'FAIL')
