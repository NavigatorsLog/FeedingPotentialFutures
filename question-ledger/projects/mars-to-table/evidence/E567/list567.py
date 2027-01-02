"""E-567 rule 1: every tag of the commons on every sheet, ranges opened, and what each needs: a power cable, a signal cable or nothing (by hand, with a reason). python3 list567.py PLACES.json OUT.json [drop TAG ...]   AI safety gate not yet passed; human review required (DR-25)."""
import json,re,glob,sys
EV='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/D-*.json'
def tags():
    T={}
    for f in sorted(glob.glob(EV)):
        s=f.split('/')[-1][:-5]
        if s in('D-450','D-429'): continue   # the planted decoy sheet; this experiment's own sheet
        for t in json.load(open(f))['texts']:
            x=t['text']
            for m in re.findall(r'\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-C1(?:-[0-9A-Z]+)*\b',x): T.setdefault(m,set()).add(s)
            for a,n,b,m in re.findall(r'\b([A-Z][A-Z0-9-]*-C1-)(\d+) to ([A-Z]+-C1-|-)?(\d+)\b',x):
                if b in('','-',a) and int(n)<int(m)<int(n)+12: [T.setdefault(f"{a}{k:0{len(n)}d}",set()).add(s+" range") for k in range(int(n),int(m)+1)]
            for a,n,r in re.findall(r'\b([A-Z][A-Z0-9-]*-C1-)([0-9A-Z]+)((?:(?:,| and|, and) -[0-9A-Z]+)+)',x): [T.setdefault(a+k,set()).add(s+" short form") for k in re.findall(r'-([0-9A-Z]+)',r)]
    return T
N={}   # what each needs
def put(k,names,why=""):
    for n in names.split(): assert n not in N,n; N[n]=[k,why]
put("in the panel","CTL-C1","stands in PNL-C1"); put("fed by its neighbour","PNL-GAL-C1","the inverter INV-GAL-C1 in the same cabinet"); put("dc","CS-C1 ML-C1 FN-C1-03 FCU-C1 TOX-C1 BR-C1 PR-C1 P-WW-C1 NIT-C1 MUSH-C1 DC-C1 RS-C1 TH-C1 FN-C1-05 RR-C1 FN-C1-04 INV-GAL-C1"); put("dc","P-BR-C1 P-PR-C1 P-RN-C1","on D-428 as P-BR, P-PR, P-RN"); put("dc","TK-RN-C1","its stirrer, drawn since E-566; no sheet gives it power"); put("both","FN-C1-02")
put("ac","CO-C1 HOB-C1 PC-C1-1 PC-C1-2 PL-C1 VP-C1 MX-C1 BL-C1 DH-C1 HW-C1 DW-C1 WT-C1")
put("signal"," ".join(f"AT-C1-{n}" for n in(402,403,404,407,412,415,416,417,418,420,421,422,423,425,426,427,428,429,430,431,432,433,434,435))+" FS-C1-406 FS-C1-434 HS-C1-361 HS-C1-437 PDT-C1-408 PT-C1-401 PT-C1-409 TSH-C1-410 TSH-C1-411 TSH-C1-435 TSH-C1-438 TSH-C1-442 TSL-C1-439 TT-C1-405 TT-C1-440 TT-C1-441 TT-C1-443 TT-C1-444 ZS-C1-436")
put("drive","DMP-C1-01 DMP-C1-02 DMP-C1-03 DMP-C1-05 DMP-C1-06 DMP-C1-07 XV-C1-31 XV-C1-32 XV-C1-33 XV-C1-35 XV-C1-424 XV-BL-C1 XV-IN-C1 XV-OG-C1 XV-W-C1 EIV-C1-01 ESS-C1-01 MAG-C1-01 DL-C1-02")
put("in the panel","K-DC-C1 K-GAL-C1 K-MC-C1 K-TH-C1-A K-TH-C1-B PNL-C1","contactors in PNL-C1"); put("in the panel","PM-GAL-C1","in PNL-GAL-C1"); put("in the corridor","AFD-C1","at the board's breaker, D-200"); put("drawn","E-C1-01 E-C1-02 E-C1-03","the feeders, E-C1-NA and E-C1-B in the model")
put("none","BIN-R-C1 CAT-C1 CY-C1-02 CYL-N2-C1 EN-C1-01 EN-C1-02 EN-C1-03 F-DX-C1 F-DX-C1-02 F-GR-C1 F-RN-C1 FA-C1-01 FA-C1-02 HD-C1 HWS-C1 KIT-CO2-C1 PFE-C1-02 PS-C1 SAN-C1 SB-C1 SCR-C1 TK-WW-C1 VP-C1-x","no power on any sheet"); N.pop("VP-C1-x"); N.pop("SB-C1")
put("none","CV-C1-02 CV-C1-03 CV-C1-04 CV-OG-C1 EV-C1-01 HV-BL-C1 PSV-C1-01 PSV-C1-02 RO-C1-01 RO-C1-02 RO-C1-03 RO-C1-04","works by itself or by hand")
put("none","SB-C1","no power on any sheet"); put("none","RV-C1-01 RV-C1-02","turned by the mill's own motor, inside ML-C1 [CL]"); put("none","MS-C1 MS-C1-02","permanent magnets [CL]"); put("none","TK-CO2-C1","Moon only; where it stands is HOLD 82")
if __name__=="__main__":
    drop=sys.argv[4:] if "drop" in sys.argv else []; T=tags(); O=json.load(open('/home/claude/e566w/classes_E566.json'))['tags']; P=json.load(open(sys.argv[1])); P={k for k in P if k not in drop}
    skip={k for k,v in O.items() if v['cls'] in('line','zone','by hand')}|{'A-C1-12'}; new=sorted(k for k in T if k not in N and k not in skip); ghost=sorted(k for k in N if k not in T and not k.startswith('P-'))
    need={k:v for k,v in N.items() if v[0] in('dc','both','ac','signal','drive')}; miss=sorted(k for k in need if k not in P)
    R={"_about":"E-567 rule 1. AI safety gate not yet passed; human review required (DR-25).","tags on the sheets":len(T),"only in a range or short form":sorted(k for k,v in T.items() if all(' ' in s for s in v)),"without a class":new,"classed but on no sheet":ghost,"need a cable":{c:sum(v[0]==c for v in need.values()) for c in('dc','both','ac','signal','drive')},"no place or cable":miss,"PASS":not new and not miss}
    json.dump(R,open(sys.argv[2],"w"),indent=1); print(json.dumps(R)[:1500])
