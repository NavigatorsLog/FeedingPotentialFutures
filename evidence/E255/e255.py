"""E-255: hand placement of the unplaced questions, with a re-placement consistency control. Stages: build, check."""
import json, random, sys, collections
L = json.load(open('audit_layers_v3.json'))
Q = {json.loads(l)['id']: json.loads(l) for l in open('/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl')}
K = json.load(open('/home/claude/feedingpotentialfutures/question-ledger/ledger/audit_links.json'))['links']
L2 = [a['id']+str(i+1) for a in L['areas'] for i in range(len(a['q']))]
def stage_build():
    rng = random.Random(255)
    todo = sorted(k for k, v in K.items() if v['how'] == 'unassigned')
    ctrl = rng.sample(sorted(k for k, v in K.items() if v['how'] == 'hand' and v.get('parent')), 30)
    items = todo + ctrl; rng.shuffle(items)
    open('to_place_E255.txt', 'w').write('\n'.join(f"{i+1}\t{Q[q]['q'][:300]}" for i, q in enumerate(items)))
    json.dump({'order': items, 'control': ctrl}, open('/home/claude/E255_key_hidden.json', 'w'))
    print(len(todo), 'to place +', len(ctrl), 'controls =', len(items))
def stage_check():
    key = json.load(open('/home/claude/E255_key_hidden.json')); P = {}
    for l in open('placed_E255.txt'):
        n, p, *w = l.rstrip('\n').split('|'); P[key['order'][int(n)-1]] = (p, w[0] if w else '')
    bad = [k for k, (p, w) in P.items() if p not in set(L2) | {'NOFIT'}]
    missing = [k for k in key['order'] if k not in P]
    ctrl = key['control']
    same_parent = sum(1 for k in ctrl if P[k][0] == K[k]['parent']); same_area = sum(1 for k in ctrl if P[k][0][0] == K[k]['parent'][0])
    todo = [k for k in key['order'] if k not in ctrl]
    r = {'placed': len(todo) - len([k for k in todo if k in missing]), 'missing': missing, 'bad': bad,
         'nofit': [k for k in todo if P.get(k, ('',))[0] == 'NOFIT'],
         'control_same_parent': [same_parent, 30], 'control_same_area': [same_area, 30],
         'control_diffs': {k: [K[k]['parent'], P[k][0]] for k in ctrl if P[k][0] != K[k]['parent']},
         'by_area': collections.Counter(P[k][0][0] for k in todo if k in P and P[k][0] != 'NOFIT').most_common()}
    json.dump(r, open('check_E255.json', 'w'), indent=1); json.dump({k: P[k] for k in todo if k in P}, open('placed_E255.json', 'w'), indent=0)
    print({k: v for k, v in r.items() if k != 'control_diffs'}); print(r['control_diffs'])
globals()['stage_' + sys.argv[1]]()
