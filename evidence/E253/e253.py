"""E-253: area links by heading (blind-checked) and hand parents for the specific questions. Stages: area, blind, score, specifics, check."""
import json, random, sys, collections
src = open('../E252/e252.py').read().split('def stage_screen')[0]
ns = {}; exec(src, ns)
Q, L2, AREA, area_of = ns['Q'], ns['L2'], ns['AREA'], ns['area_of']
SPEC = json.load(open('../E251/L3_specific_flags.json'))
def stage_area():
    out = {}
    for q in Q:
        a, h = area_of(q); out[q['id']] = {'area': a, 'heading': h, 'specific': bool(SPEC[q['id']])}
    json.dump(out, open('areas_E253.json', 'w'), indent=0)
    print(collections.Counter((v['specific'], v['area'] is not None) for v in out.values()))
def stage_blind():
    A = json.load(open('areas_E253.json')); rng = random.Random(253)
    ids = rng.sample(sorted(k for k, v in A.items() if v['area']), 40); key = []; blind = []
    for i, qid in enumerate(ids):
        a = A[qid]['area']; o = rng.choice([k for k in AREA if k != a]); pair = [a, o]; rng.shuffle(pair)
        q = next(x for x in Q if x['id'] == qid)
        blind.append(f"{i+1}. {q['q']}\n   [1] {AREA[pair[0]]['name']}\n   [2] {AREA[pair[1]]['name']}")
        key.append({'n': i+1, 'qid': qid, 'assigned_pos': pair.index(a)+1})
    open('blind_areas_E253.txt', 'w').write('\n'.join(blind)); json.dump(key, open('/home/claude/E253_key_hidden.json', 'w'))
def stage_score():
    key = json.load(open('/home/claude/E253_key_hidden.json')); j = json.load(open('judgments_area_E253.json'))
    hit = sum(1 for k in key if j[str(k['n'])] == k['assigned_pos'])
    r = {'chosen': hit, 'n': len(key), 'misses': [k['n'] for k in key if j[str(k['n'])] != k['assigned_pos']]}
    json.dump(r, open('blind_area_score_E253.json', 'w'), indent=1); print(r)
def stage_specifics():
    with open('specific_questions_E253.txt', 'w') as f:
        for q in Q:
            if SPEC[q['id']]: f.write(f"{q['id']}\t{q['q']}\n")
def stage_check():
    H = json.load(open('hand_parents_E253.json')); A = json.load(open('areas_E253.json'))
    P2 = json.load(open('../E252/parents_E252.json')); ids = [q['id'] for q in Q if SPEC[q['id']]]
    ok = set(k for k, a, t in L2)
    missing = [i for i in ids if i not in H]; bad = [i for i in ids if i in H and H[i]['parent'] not in ok | {'NOFIT'}]
    noreason = [i for i in ids if i in H and not H[i].get('why')]
    wa = [i for i in ids if i in H and A[i]['area'] and H[i]['parent'] != 'NOFIT']
    r = {'specific': len(ids), 'missing': missing, 'bad_id': bad, 'no_reason': noreason,
         'nofit': [i for i in ids if H.get(i, {}).get('parent') == 'NOFIT'],
         'area_agrees_with_heading': [sum(1 for i in wa if H[i]['parent'][0] == A[i]['area']), len(wa)],
         'agrees_with_E252_script': [sum(1 for i in ids if i in H and H[i]['parent'] == P2[i]), len(ids)],
         'children': collections.Counter(v['parent'] for v in H.values()).most_common()}
    json.dump(r, open('hand_check_E253.json', 'w'), indent=1); print({k: (v if k != 'children' else len(v)) for k, v in r.items()})
globals()['stage_' + sys.argv[1]]()
