"""Compare built sheet manifests with saved sheet records. Usage: compare.py BUILT_DIR RECORD_DIR [-v]"""
import json,sys,os,glob,collections
B,R=sys.argv[1],sys.argv[2]; v='-v' in sys.argv; only=[a for a in sys.argv[3:] if a.startswith('D-')]
def key(t,geo=True): 
    b=[round(x,2) for x in t['bbox']] if geo else None
    return json.dumps([t['text'],t['role'],t['size_pt'],t.get('src'),b],ensure_ascii=False)
res={}
for p in sorted(glob.glob(R+'/D-*.json')):
    s=os.path.basename(p)[:-5]
    if s=='D-450' or (only and s not in only): continue
    q=f'{B}/manifest_{s}.json'; r=json.load(open(p))
    if not os.path.exists(q): res[s]='NOT BUILT'; continue
    b=json.load(open(q)); d={}
    for k in ('title_block','symbols','lines','holds','hold_refs'):
        if json.dumps(b.get(k),sort_keys=True)!=json.dumps(r.get(k),sort_keys=True): d[k]=1
    x,y=collections.Counter(key(t) for t in b['texts']),collections.Counter(key(t) for t in r['texts'])
    a,c=list((x-y).elements()),list((y-x).elements())
    if a or c: d['texts']=(len(a),len(c),sum('[?' in t for t in a))
    res[s]=d or 'same'
    if v and (a or c):
        A=[json.loads(t) for t in a]; C=[json.loads(t) for t in c]
        for t in A[:40]: print(s,'BUILT ',t[0][:200],t[4])
        for t in C[:40]: print(s,'RECORD',t[0][:200],t[4])
same=[s for s,d in res.items() if d=='same']; print('same',len(same),'of',len(res)); print(json.dumps({s:d for s,d in res.items() if d!='same'}))
