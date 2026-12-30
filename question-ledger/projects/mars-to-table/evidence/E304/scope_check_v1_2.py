"""E-304 scope statement checker, run on v1.2 (E-533): same checks; only the paths changed, and the answers are read from the ledger itself. Usage: python3 scope_check_e304.py STATEMENT.md out.json"""
import json, re, sys, glob, os, subprocess
ST, OUT = sys.argv[1], sys.argv[2]
L = '/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table'
EV = set(json.load(open(f'{L}/evidence_index.json'))['ids'])
qq = json.load(open('/home/claude/feedingpotentialfutures/site/assets/data/questions.json')); qq = qq['questions'] if isinstance(qq, dict) else qq
now = {}
for f in glob.glob(f'{L}/answers/*.json'):
    h = json.load(open(f))['history'][-1]; now[os.path.basename(f)[:-5]] = h
qq = [dict(x, a=now[x['id']]['answer'], b=re.sub(r'~~.*?~~', '', now[x['id']]['basis'], flags=re.S)) if x['id'] in now else x for x in qq]
QIDS = {x['id'] for x in qq}
SHEETS = {os.path.basename(f)[:5] for f in glob.glob('/home/claude/feedingpotentialfutures/site/drawings/D-*.pdf')} - {'D-450'}
IR = {f'IR-{i:02d}' for i in range(1, 15)} | {'IR-P1', 'IR-P2'}
IDRE = r'\b(?:E-\d{3}|DR-\d+|OI-\d+|D-\d{3}|IR-(?:\d{2}|P\d)|Q-\d{4}|C-\d+|TP-\d+|REQ-\d+|DV-\d+|G\d{3})\b'
def exists(i): return i in EV or i in QIDS or i in SHEETS or i in IR
text = open(ST).read()
sec = None; bullets = []
for line in text.split('\n'):
    m = re.match(r'##\s+(\d)\.', line)
    if m: sec = int(m.group(1)); continue
    if line.startswith('- ') and sec: bullets.append((sec, line))
s1 = []
for sec, b in bullets:
    ids = re.findall(IDRE, b)
    if not ids: s1.append(('no id', b[:80]))
    for i in ids:
        if not exists(i): s1.append(('unknown id', i, b[:60]))
KEY = re.compile(r'outside the food system|by others|does not rely|made locally|high-fidelity|spatial mesh', re.I)
na = [x for x in qq if x['a'] == 'N/A']
scope_na = [x['id'] for x in na if KEY.search(x.get('b') or '')]
cited = set(re.findall(r'\bQ-\d{4}\b', text))
missing = [q for q in scope_na if q not in cited]
s4 = [b for sec, b in bullets if sec == 4]
out = {"bullets": len(bullets), "check1_sourced": not s1, "check1_problems": s1[:10],
       "na_total": len(na), "na_scope": len(scope_na), "na_phase": len(na) - len(scope_na),
       "check2_coverage": not missing, "check2_missing": missing,
       "check3_dr25": any('DR-25' in b for b in s4)}
out["pass"] = out["check1_sourced"] and out["check2_coverage"] and out["check3_dr25"]
json.dump(out, open(OUT, 'w'), indent=1); print(json.dumps(out))
