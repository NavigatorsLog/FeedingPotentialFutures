"""Real changes between two saved revisions, revision letters and dates aside. Usage: diffrev.py A B"""
import json,sys,glob,os,collections
D='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/'
A,B=[D+(x and 'superseded_Rev'+x) for x in sys.argv[1:3]]
k=lambda t:(t['text'],round(t['anchor'][0],3),round(t['anchor'][1],3),t['size_pt'],t['role'],tuple(t['src']),tuple(round(c,3) for c in t['cell']) if t.get('cell') else None,str(t.get('nudge')))
for p in sorted(glob.glob(A+'/D-*.json')):
    s=os.path.basename(p); x,y=json.load(open(p)),json.load(open(B+'/'+s))
    a,b=collections.Counter(map(k,x['texts'])),collections.Counter(map(k,y['texts'])); r,n=list((a-b).elements()),list((b-a).elements())
    f=lambda L:[t for t in L if not (t[0].startswith('REV F') or t[0].startswith('Date 2026') or t[0] in('FL','FM','FN','FO','FP','FQ','FR'))]
    r,n=f(r),f(n)
    if r or n or any(json.dumps(x[q])!=json.dumps(y[q]) for q in('symbols','lines','holds')):
        print('=====',s[:-5],{q:(len(x[q]),len(y[q])) for q in('symbols','lines','holds')}); [print(' -',t) for t in r[:60]]; [print(' +',t) for t in n[:60]]
        for q in('symbols','lines'):
            X=[json.dumps(z) for z in x[q]]; Y=[json.dumps(z) for z in y[q]]; [print('  -',q,z[:400]) for z in X if z not in Y]; [print('  +',q,z[:500]) for z in Y if z not in X]
