"""E-254: general layer v3 and heading rule v2. Stages: screen, place, blind, score. Frozen before results (see prereg)."""
import json, re, random, sys, collections
L = json.load(open('audit_layers_v3.json'))
Q = [json.loads(l) for l in open('/home/claude/feedingpotentialfutures/question-ledger/ledger/questions.jsonl')]
AREA = {a['id']: a for a in L['areas']}
STOP = set("and the of a an to in for on with or by as is are be how what".split())
# Heading rule v2: words that describe the FORM of a checklist (not its subject) are ignored. Fixed here, before any run.
FORM = set("required require requires requirement_form questions question scenario scenarios principal challenge adversarial cases case investigation must answered unanswered clear yes no section part work package iteration review final checklist list category reproduction id".split())
def words(s): return set(w for w in re.findall(r'[a-z]+', s.lower()) if w not in STOP and len(w) > 2)
def stem(w): return w[:5]
FORM_ST = set(map(stem, FORM)) - {stem('requirement')}  # 'requi' would also hit 'requirement': keep it only where 'requirement' is spelled out
AKW = {k: set(map(stem, words(a['name'] + ' ' + a['kw']))) for k, a in AREA.items()}
def area_of(q, v2=True):
    for h in reversed(q['headings']):
        ws = words(h)
        if v2:
            ws = {w for w in ws if w not in FORM}
            hw = set(map(stem, ws))
            if 'requirement' not in h.lower() and 'requirements' not in h.lower(): hw.discard('requi')
        else: hw = set(map(stem, ws))
        sc = {k: len(hw & v) for k, v in AKW.items()}; best = max(sc.values())
        if best >= 1:
            top = [k for k, v in sc.items() if v == best]
            if len(top) == 1: return top[0], h
    return None, None
def stage_screen():
    src = open('../E251/e251.py').read().split('L2 = [')[0].replace("json.load(open('audit_layers_v1.json'))", "None"); ns = {}; exec(src, ns)
    new = [AREA['M']['q'][-1], AREA['N']['q'][-1]]
    out = {'new_flagged': [t for t in new if ns['specific'](t)], 'all_flagged': [t for a in L['areas'] for t in a['q'] if ns['specific'](t)],
           'decoys': {d: bool(ns['specific'](next(q['q'] for q in Q if q['id'] == d))) for d in ns['DECOYS']}}
    json.dump(out, open('screen_E254.json', 'w'), indent=1); print(out)
def stage_place():
    old = json.load(open('/home/claude/feedingpotentialfutures/question-ledger/ledger/audit_links.json'))['links']
    out, ch = {}, collections.Counter()
    for q in Q:
        if old[q['id']]['how'] == 'hand': continue
        a, h = area_of(q)
        o = old[q['id']]; oa = o['area'] if o['how'] == 'heading' else None
        kind = 'same' if a == oa else ('new' if oa is None and a else ('changed' if a and oa else 'dropped'))
        out[q['id']] = {'area': a, 'heading': h, 'old': oa, 'kind': kind}; ch[kind] += 1
    json.dump(out, open('place_E254.json', 'w'), indent=0); print(dict(ch))
def stage_blind():
    P = json.load(open('place_E254.json')); rng = random.Random(254)
    pool = sorted(k for k, v in P.items() if v['kind'] in ('new', 'changed')); ids = rng.sample(pool, min(40, len(pool)))
    key, blind = [], []
    for i, qid in enumerate(ids):
        a = P[qid]['area']; o = rng.choice([k for k in AREA if k != a]); pair = [a, o]; rng.shuffle(pair)
        q = next(x for x in Q if x['id'] == qid)
        blind.append(f"{i+1}. {q['q']}\n   [1] {AREA[pair[0]]['name']}\n   [2] {AREA[pair[1]]['name']}")
        key.append({'n': i+1, 'qid': qid, 'kind': P[qid]['kind'], 'assigned_pos': pair.index(a)+1})
    open('blind_E254.txt', 'w').write('\n'.join(blind)); json.dump(key, open('/home/claude/E254_key_hidden.json', 'w'))
def stage_score():
    key = json.load(open('/home/claude/E254_key_hidden.json')); j = json.load(open('judgments_E254.json'))
    r = {'chosen': sum(1 for k in key if j[str(k['n'])] == k['assigned_pos']), 'n': len(key),
         'misses': [k['n'] for k in key if j[str(k['n'])] != k['assigned_pos']]}
    json.dump(r, open('blind_score_E254.json', 'w'), indent=1); print(r)
globals()['stage_' + sys.argv[1]]()
