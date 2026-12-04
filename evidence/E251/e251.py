"""E-251: general audit layer. Stages: screen, map, blind, score. Frozen before results (see prereg)."""
import json, re, random, sys, collections
L = json.load(open('audit_layers_v1.json'))
Q = [json.loads(l) for l in open('/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl')]
NOUNS = ["mars","martian","moon","lunar","crew","habitat","sol","sols","biosim","regolith","greenhouse","astronaut",
 "nasa","earth twin","spacecraft","launch","crop","crops","hydroponic","food system","fpf","mars to table","dsfc",
 "eclss","airlock","rover","payload","gravity","radiation","perchlorate","isru","demonstrator","feeding potential futures"]
ID = re.compile(r'\b(OI|E|D|Q|CQ|DR|FACT|P|R|G|WP|TP|AR)-?\d', re.I)
def specific(t):
    tl = t.lower()
    hits = []
    if re.search(r'\d', t): hits.append('number')
    if ID.search(t): hits.append('id')
    hits += [n for n in NOUNS if re.search(r'\b'+re.escape(n)+r'\b', tl)]
    return hits
DECOYS = ["Q-0003"] + [q['id'] for q in Q if q['id']!="Q-0003" and re.search(r'\b(Mars|crew|kW|BioSim)\b', q['q'])][:5]
L2 = [(a['id']+str(i+1), a, t) for a in L['areas'] for i, t in enumerate(a['q'])]
def stage_screen():
    out = {'L2_flagged': {k: specific(t) for k, a, t in L2 if specific(t)},
           'decoys': {d: specific(next(q['q'] for q in Q if q['id']==d)) for d in DECOYS}}
    spec = {q['id']: specific(q['q']) for q in Q}
    out['L3_specific'] = sum(1 for v in spec.values() if v); out['L3_general_as_written'] = sum(1 for v in spec.values() if not v)
    json.dump(out, open('screen_E251.json','w'), indent=1); json.dump(spec, open('L3_specific_flags.json','w'))
    print(json.dumps({k: (v if k!='decoys' else {d: bool(x) for d, x in v.items()}) for k, v in out.items()}, indent=1))
def stage_map():
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    par = [t + ' ' + a['name'] + ' ' + a['kw'] for k, a, t in L2]
    kid = [q['q'] + ' ' + ' '.join(q['headings'][-2:]) for q in Q]
    v = TfidfVectorizer(stop_words='english', sublinear_tf=True).fit(par + kid)
    S = cosine_similarity(v.transform(kid), v.transform(par))
    m = {q['id']: L2[int(S[i].argmax())][0] for i, q in enumerate(Q)}
    json.dump(m, open('parents_E251.json','w'), indent=0)
    c = collections.Counter(m.values())
    print('children per L2: min', min(c.get(k,0) for k,_,_ in L2), 'max', max(c.values()), 'empty', [k for k,_,_ in L2 if k not in c])
def stage_blind():
    m = json.load(open('parents_E251.json')); rng = random.Random(251)
    ids = rng.sample(sorted(m), 60); txt = {k: t for k, a, t in L2}; key = []; blind = []
    for i, qid in enumerate(ids):
        p = m[qid]; other = rng.choice([k for k, a, t in L2 if k[0] != p[0]])
        pair = [p, other]; rng.shuffle(pair)
        q = next(x for x in Q if x['id']==qid)
        blind.append(f"{i+1}. {q['q']}\n   [1] {txt[pair[0]]}\n   [2] {txt[pair[1]]}")
        key.append({'n': i+1, 'qid': qid, 'assigned_pos': pair.index(p)+1})
    open('blind_pairs_E251.txt','w').write('\n'.join(blind)); json.dump(key, open('/home/claude/E251_key_hidden.json','w'))
def stage_score():
    key = json.load(open('/home/claude/E251_key_hidden.json')); j = json.load(open('judgments_E251.json'))
    hit = sum(1 for k in key if j[str(k['n'])] == k['assigned_pos']); print('assigned parent chosen', hit, 'of', len(key))
    json.dump({'chosen': hit, 'n': len(key)}, open('blind_score_E251.json','w'))
globals()['stage_' + sys.argv[1]]()
