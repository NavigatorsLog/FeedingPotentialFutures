"""For text that needs a lost result file, find the printed text at the same place on the saved sheet and pin it.
Usage: make_pins.py BUILT_DIR RECORD_DIR OUT.json. A pin is only made when the fixed words around the gap match."""
import json,sys,glob,os,re
B,R,O=sys.argv[1:4]; pins={}; left=[]
for q in sorted(glob.glob(B+'/manifest_D-*.json')):
    b=json.load(open(q)); s=b['sheet']; p=f'{R}/{s}.json'
    if not os.path.exists(p): continue
    r=json.load(open(p)); used=set()
    for t in b['texts']:
        if '[?' not in t['text']: continue
        rx=re.compile('^'+re.sub(r'\\\[\\\?.*?\\\]','(.+?)',re.escape(t['text']))+'$')
        c=[(abs(u['anchor'][0]-t['anchor'][0])+abs(u['anchor'][1]-t['anchor'][1]),i) for i,u in enumerate(r['texts']) if i not in used and rx.match(u['text'])]
        c=[x for x in sorted(c) if x[0]<0.25]
        if c: used.add(c[0][1]); pins[f"{s}|{t['text']}|{t['anchor'][0]:.2f}|{t['anchor'][1]:.2f}"]=r['texts'][c[0][1]]['text']
        else: left.append((s,t['text'][:150],t['anchor']))
json.dump(pins,open(O,'w'),indent=0,ensure_ascii=False); print('pinned',len(pins),'left',len(left)); [print(*x) for x in left[:70]]
