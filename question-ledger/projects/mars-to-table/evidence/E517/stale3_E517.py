import re,glob,os,html,json,csv
from stale2_E517 import find,ROOT
o={}
def T(p):
    t=open(p,encoding="utf-8",errors="ignore").read()
    if p.endswith(".html"):
        t=re.sub(r"<(script|style).*?</\1>"," ",t,flags=re.S); t=re.sub(r"<s>.*?</s>"," ",t,flags=re.S); t=html.unescape(re.sub(r"</(p|li|td|tr|h\d|div)>","\n",t)); t=re.sub(r"<[^>]+>"," ",t)
    return [re.sub(r"\s+"," ",x) for x in re.split(r"\n",t)]
skip={"ledger.html","catalog.html","experiments.html","glossary.html","quality.html","audit.html"}
F=[p for p in glob.glob(ROOT+"site/*.html") if os.path.basename(p) not in skip]+glob.glob(ROOT+"site/walkthrough/data/*.json")+[ROOT+"site/assets/data/claims_dashboard.json"]+sorted(glob.glob(ROOT+"question-ledger/projects/mars-to-table/evidence/mass_register/mass_register_v1_11.csv"))+[ROOT+"tools/claims_vs_drawings.json"]
for p in F:
    for l in T(p):
        m=find(re.sub(r"\([^()]*\bE-\d+[^()]*\)"," ",l))
        if m: o.setdefault(os.path.basename(p),[]).append((sorted(m),l))
for s,h in sorted(o.items()):
    for m,l in h:
        for x in m: i=l.find(x); print(s,x,"|",l[max(0,i-70):i+60])
