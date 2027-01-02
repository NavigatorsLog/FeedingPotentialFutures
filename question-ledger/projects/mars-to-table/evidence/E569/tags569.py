"""E-569: every tag with -Gn on the sheets of Rev GZ, with its sheets and the texts next to it. python3 tags569.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,glob,re,collections,sys
E='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/'; PAT=re.compile(r'(?<![A-Za-z0-9-])[A-Z][A-Z0-9]{0,4}(?:-[A-Z0-9]{1,4})*-Gn(?:-[A-Z0-9]+)*'); T=collections.defaultdict(lambda:dict(sheets=set(),sym=set(),near=[]))
for s in sorted(glob.glob(E+'D-*.json')):
    m=json.load(open(s)); n=s[-10:-5]; tx=m['texts']
    for y in m['symbols']:
        for t in PAT.findall(y['tag'] or ''): T[t]['sheets'].add(n); T[t]['sym'].add(f"{n}:{y['type']}")
    for i,x in enumerate(tx):
        for t in PAT.findall(x['text']):
            T[t]['sheets'].add(n)
            if x.get('role')=='tablecell' and n not in('D-001','D-005','D-006'):   # the other cells of its row
                c=x.get('cell'); r=[q['text'] for q in tx if q.get('cell') and c and abs(q['cell'][1]-c[1])<.01 and q is not x]; T[t]['near'].append(n+': '+' | '.join(r)[:200])
            elif len(x['text'])<160 and len(x['text'])>len(t)+3: T[t]['near'].append(n+': '+x['text'][:160])
json.dump({t:dict(sheets=sorted(v['sheets']),sym=sorted(v['sym']),near=v['near'][:8]) for t,v in sorted(T.items())},open(sys.argv[1],'w'),indent=1); print(len(T))
