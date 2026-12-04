"""E-252: area-first parent links. Stages: screen, map, blind, score. Frozen before results (see prereg)."""
import json, re, random, sys, collections
sys.path.insert(0, '../E251'); 
L = json.load(open('audit_layers_v2.json'))
Q = [json.loads(l) for l in open('/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl')]
L2 = [(a['id']+str(i+1), a, t) for a in L['areas'] for i, t in enumerate(a['q'])]
AREA = {a['id']: a for a in L['areas']}
STOP = set("and the of a an to in for on with or by as is are be how what".split())
def words(s): return set(w for w in re.findall(r'[a-z]+', s.lower()) if w not in STOP and len(w) > 2)
def stem(w): return w[:5]
AKW = {k: set(map(stem, words(a['name'] + ' ' + a['kw']))) for k, a in AREA.items()}
def area_of(q):
    """Area from the question's own section headings (most specific first); None if no heading names one."""
    for h in reversed(q['headings']):
        hw = set(map(stem, words(h)))
        sc = {k: len(hw & v) for k, v in AKW.items()}
        best = max(sc.values())
        if best >= 1:
            top = [k for k, v in sc.items() if v == best]
            if len(top) == 1: return top[0], h
    return None, None
def stage_screen():
    import importlib.util
    spec = importlib.util.spec_from_file_location('e251', '../E251/e251.py')
    src = open('../E251/e251.py').read().split('L2 = [')[0].replace("json.load(open('audit_layers_v1.json'))", "None")
    ns = {}; exec(src, ns)
    out = {'L2_flagged': {k: ns['specific'](t) for k, a, t in L2 if ns['specific'](t)},
           'decoys': {d: bool(ns['specific'](next(q['q'] for q in Q if q['id']==d))) for d in ns['DECOYS']}}
    json.dump(out, open('screen_E252.json','w'), indent=1); print(out)
def stage_map():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    par = [t + ' ' + a['name'] + ' ' + a['kw'] for k, a, t in L2]
    kid = [q['q'] + ' ' + ' '.join(q['headings'][-2:]) for q in Q]
    v = TfidfVectorizer(stop_words='english', sublinear_tf=True).fit(par + kid)
    Kq = v.transform([q['q'] for q in Q]); Kfull = v.transform(kid); P = v.transform(par)
    S_q = cosine_similarity(Kq, P); S_full = cosine_similarity(Kfull, P)
    m = {}; how = collections.Counter()
    for i, q in enumerate(Q):
        ar, h = area_of(q)
        if ar:
            idx = [j for j, (k, a, t) in enumerate(L2) if a['id'] == ar]
            j = max(idx, key=lambda j: S_q[i, j]) if S_q[i, idx].max() > 0 else max(idx, key=lambda j: S_full[i, j])
            how['area_from_heading'] += 1
        else:
            j = int(S_full[i].argmax()); how['global_fallback'] += 1
        m[q['id']] = L2[j][0]
    json.dump(m, open('parents_E252.json','w'), indent=0)
    c = collections.Counter(m.values())
    print(dict(how), 'children min', min(c.get(k,0) for k,_,_ in L2), 'max', max(c.values()), 'empty', [k for k,_,_ in L2 if k not in c])
def stage_blind():
    m = json.load(open('parents_E252.json')); rng = random.Random(252)
    used = {k['qid'] for k in json.load(open('../E251/E251_key_released_after_scoring.json'))}
    pool = sorted(set(m) - used); ids = rng.sample(pool, 90); txt = {k: t for k, a, t in L2}; key = []; blind = []
    for i, qid in enumerate(ids):
        p = m[qid]
        if i < 60: other = rng.choice([k for k, a, t in L2 if k[0] != p[0]]); kind = 'other_area'
        else: other = rng.choice([k for k, a, t in L2 if k[0] == p[0] and k != p]); kind = 'same_area'
        pair = [p, other]; rng.shuffle(pair)
        q = next(x for x in Q if x['id']==qid)
        blind.append(f"{i+1}. {q['q']}\n   [1] {txt[pair[0]]}\n   [2] {txt[pair[1]]}")
        key.append({'n': i+1, 'qid': qid, 'kind': kind, 'assigned_pos': pair.index(p)+1})
    open('blind_pairs_E252.txt','w').write('\n'.join(blind)); json.dump(key, open('/home/claude/E252_key_hidden.json','w'))
def stage_score():
    key = json.load(open('/home/claude/E252_key_hidden.json')); j = json.load(open('judgments_E252.json'))
    r = {}
    for kind in ('other_area', 'same_area'):
        ks = [k for k in key if k['kind'] == kind]
        r[kind] = {'chosen': sum(1 for k in ks if j[str(k['n'])] == k['assigned_pos']), 'n': len(ks),
                   'misses': [k['n'] for k in ks if j[str(k['n'])] != k['assigned_pos']]}
    json.dump(r, open('blind_score_E252.json','w'), indent=1); print(r)
globals()['stage_' + sys.argv[1]]()
