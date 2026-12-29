import json,re,glob,os,html,csv
W="/home/claude/e517w/"; ROOT="/home/claude/feedingpotentialfutures/"; dist=set(json.load(open(W+"old_values.json")))
U=r"\s*(?:to [\d.,]+ )?(?:kW|A\b|kg/s|m3/s|m2|K\b|kWh|L/min|%|g/s|conductors|kilowatt)"
pat=re.compile(r"(?<![\d.,A-Za-z\-])(\d[\d,]*\.?\d*)(?="+U+")")
rng=re.compile(r"(?<![\d.,A-Za-z\-])(\d[\d,]*\.\d+) to (\d[\d,]*\.\d+)"+U); dec=re.compile(r"(?<![\d.,A-Za-z\-])(\d[\d,]*\.\d+)(?![\d%])")
def find(l):
    s={m for m in pat.findall(l) if m in dist}|{x for a in rng.findall(l) for x in a if x in dist}|({m for m in dec.findall(l) if m in dist and len(m.replace('.',''))>=4}); return s
if __name__=="__main__":
    out={}
    for f in sorted(glob.glob(W+"sheets_110/manifest_D-*.json")):
        s=os.path.basename(f)[9:-5]
        if s in("D-450","D-001","D-003","D-004","D-005","D-006"): continue
        for t in json.load(open(f))["texts"]:
            l=t["text"] if isinstance(t,dict) else str(t); m=find(l)
            if m: out.setdefault(s,[]).append((sorted(m),l))
    for s,h in out.items():
        for m,l in h:
            i=min(l.find(x) for x in m); print(s,",".join(m),"|",l[max(0,i-60):i+70])
