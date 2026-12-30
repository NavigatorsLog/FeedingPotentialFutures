"""E-520: lines on the redrawn sheets and on the site that still hold an old number. To be read by hand. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, glob, os, html
W="/home/claude/e520w/"; ch=json.load(open(W+"sheets_diff_E520.json"))["changed"]; num=lambda s: re.findall(r"\d[\d,]*\.?\d*",s); old={}
for s,L in ch.items():
    for a,b in L:
        A,B=num(a),num(b)
        for x in A:
            x=x.rstrip(",."); d=len(re.sub(r"\D","",x).lstrip("0"))
            if x not in [y.rstrip(",.") for y in B] and d>=3: old.setdefault(x,set()).add(s)
for x in ("2.512","2,510","17.8","25.2","71.2","14.4","0.70","0.7","644","616","595","2.3","2.5","870","888"): old.setdefault(x,set()).add("given")
print(len(old),sorted(old)); hits=[]
def look(where,t):
    for x in old:
        if re.search(rf"(?<![\d.,]){re.escape(x)}(?![\d]|[.,]\d)",t): hits.append((where,x,t))
for f in sorted(glob.glob(W+"sheets_110/manifest_D-*.json")):
    s=os.path.basename(f)[9:-5]
    for t in json.load(open(f))["texts"]:
        t=t["text"]
        if len(t)>12: look(s,t)
R="/home/claude/feedingpotentialfutures/site/"; P=[p for p in glob.glob(R+"*.html") if os.path.basename(p) not in("ledger.html","audit.html","answers.html","library.html","sitemap.html")]
for p in sorted(P):
    t=re.sub(r"<script.*?</script>|<style.*?</style>|<s>.*?</s>"," ",open(p,encoding="utf-8").read(),flags=re.S)
    for q in re.split(r"(?<=[.;!?])\s+|</(?:p|li|td|h\d|div|tr)>",t):
        q=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",q))).strip()
        if len(q)>12 and re.search(r"water|conden|transp|kg|kW|L\b|G3|litre|m3",q): look("page "+os.path.basename(p),q[:260])
for p in glob.glob(R+"assets/data/claims_dashboard.json")+[ "/home/claude/e502_walk/src/base.json"]+glob.glob(R+"walkthrough/data/module*.json"):
    def w(o):
        if isinstance(o,dict): [w(v) for v in o.values()]
        elif isinstance(o,list): [w(v) for v in o]
        elif isinstance(o,str) and len(o)>12: look("data "+os.path.basename(p),re.sub(r"~~.*?~~"," ",o)[:260])
    w(json.load(open(p)))
json.dump(hits,open(W+"stale_raw.json","w"),indent=1); print(len(hits)); seen=set()
for w_,x,t in hits:
    if (w_,t) in seen: continue
    seen.add((w_,t)); print(f"[{w_}] {x} | {t[:210]}")
