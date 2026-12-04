"""E-256: outside blind check of the hand links. Stages: build, score."""
import json, random, sys, collections
L = json.load(open('audit_layers_v3.json'))
G = {a['id']+str(i+1): t for a in L['areas'] for i, t in enumerate(a['q'])}
Q = {json.loads(l)['id']: json.loads(l)['q'] for l in open('/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl')}
K = json.load(open('/home/claude/feedingpotentialfutures/question-ledger/ledger/audit_links.json'))['links']
def stage_build():
    rng = random.Random(256)
    h53 = sorted(k for k, v in K.items() if v['how'] == 'hand' and v.get('parent') and v.get('by') != 'E-255')
    h55 = sorted(k for k, v in K.items() if v['how'] == 'hand' and v.get('parent') and v.get('by') == 'E-255')
    real = rng.sample(h53, 30) + rng.sample(h55, 30)
    used = set(real); pool = sorted(set(h53 + h55) - used); dec = rng.sample(pool, 10)
    items = [(q, K[q]['parent'], 'real') for q in real]
    for q in dec:
        p = K[q]['parent']; wrong = rng.choice([g for g in G if g[0] != p[0]]); items.append((q, wrong, 'decoy'))
    rng.shuffle(items)
    lines = [f"{i+1}. QUESTION: {Q[q][:300]}\n   SHOWN LINK: {p} {G[p]}" for i, (q, p, k) in enumerate(items)]
    glist = '\n'.join(f"{k} {t}" for k, t in G.items())
    open('packet_E256.txt', 'w').write(f"GENERAL QUESTIONS (71):\n{glist}\n\nITEMS (70):\n" + '\n'.join(lines))
    json.dump([{'n': i+1, 'qid': q, 'shown': p, 'kind': k, 'mine': K[q]['parent'], 'set': K[q].get('by', 'E-253')} for i, (q, p, k) in enumerate(items)], open('/home/claude/E256_key_hidden.json', 'w'))
def stage_score():
    key = json.load(open('/home/claude/E256_key_hidden.json')); R = {str(r['n']): r for r in json.load(open('verdicts_E256.json'))}
    real = [k for k in key if k['kind'] == 'real']; dec = [k for k in key if k['kind'] == 'decoy']
    ok = lambda k: R[str(k['n'])]['rating'] in ('good', 'acceptable')
    out = {'real_good_or_acceptable': [sum(ok(k) for k in real), len(real)],
           'real_good': sum(R[str(k['n'])]['rating'] == 'good' for k in real),
           'decoys_rated_poor': [sum(R[str(k['n'])]['rating'] == 'poor' for k in dec), len(dec)],
           'own_pick_same_parent': [sum(R[str(k['n'])]['pick'] == k['mine'] for k in real), len(real)],
           'own_pick_same_area': [sum(R[str(k['n'])]['pick'][:1] == k['mine'][0] for k in real), len(real)],
           'by_set': {s: [sum(ok(k) for k in real if k['set'] == s), sum(1 for k in real if k['set'] == s)] for s in ('E-253', 'E-255')},
           'poor_real': [{'qid': k['qid'], 'mine': k['mine'], 'pick': R[str(k['n'])]['pick'], 'note': R[str(k['n'])].get('note', '')} for k in real if R[str(k['n'])]['rating'] == 'poor'],
           'decoys_missed': [k['n'] for k in dec if R[str(k['n'])]['rating'] != 'poor']}
    json.dump(out, open('results_E256.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'poor_real'}, indent=0)); print(out['poor_real'])
globals()['stage_' + sys.argv[1]]()
