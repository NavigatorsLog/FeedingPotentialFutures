"""E-566: every tag of the commons in a class, by hand, before the model is asked [CL]. AI safety gate not yet passed; human review required (DR-25)."""
import json,re,glob
ev='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/D-*.json'; tags={}
for f in sorted(glob.glob(ev)):
    s=f.split('/')[-1][:-5]
    if s=='D-450': continue
    for t in json.load(open(f))['texts']:
        for m in re.findall(r'\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-C1(?:-[0-9A-Z]+)*\b',t['text']): tags.setdefault(m,set()).add(s)
C={}
def put(c,names,**k):
    for n in names.split(): assert n not in C,n; C[n]=dict(cls=c,**k)
put("body","BIN-R-C1 BL-C1 BR-C1 CAT-C1 CO-C1 CS-C1 CY-C1-02 CYL-N2-C1 DC-C1 DH-C1 DW-C1 EN-C1-01 EN-C1-02 EN-C1-03 ESS-C1-01 F-DX-C1 F-DX-C1-02 F-GR-C1 F-RN-C1 FA-C1-01 FA-C1-02 FCU-C1 FN-C1-02 FN-C1-03 FN-C1-04 FN-C1-05 HD-C1 HOB-C1 HW-C1 HWS-C1 INV-GAL-C1 KIT-CO2-C1 ML-C1 MUSH-C1 MX-C1 NIT-C1 P-WW-C1 PC-C1-1 PC-C1-2 PFE-C1-02 PL-C1 PNL-C1 PNL-GAL-C1 PR-C1 PS-C1 RR-C1 RS-C1 SAN-C1 SCR-C1 TH-C1 TK-RN-C1 TK-WW-C1 TOX-C1 VP-C1 WT-C1")
put("held","TK-CO2-C1",why="Moon only; where it stands is HOLD 82")
put("line","A-C1-01 A-C1-03 A-C1-04 A-C1-05 A-C1-06 A-C1-07 A-C1-08 A-C1-09 A-C1-10 CD-C1-01 CO2-C1-01 CO2-C1-02 CW-C1-03 CW-C1-04 NS-C1-01 OG-C1-02 OG-C1-05 OG-C1-09 W-C1-01 WW-C1-01 WM-C1 WM-C1-02 WM-C1-03 PG-C1-01")
put("valve","CV-C1-02 CV-C1-03 CV-C1-04 CV-OG-C1 DMP-C1-01 DMP-C1-02 DMP-C1-03 DMP-C1-05 DMP-C1-06 EIV-C1-01 EV-C1-01 HV-BL-C1 PSV-C1-01 PSV-C1-02 RO-C1-01 RO-C1-02 RO-C1-03 RO-C1-04 XV-BL-C1 XV-C1-31 XV-C1-32 XV-C1-33 XV-C1-35 XV-C1-424 XV-IN-C1 XV-OG-C1 XV-W-C1")
put("inside","DL-C1-02 MS-C1 RV-C1-01 RV-C1-02",why="part of the mill box ML-C1"); put("inside","MS-C1-02",why="part of the thresher TH-C1")
put("power","AFD-C1 CTL-C1 E-C1-01 E-C1-02 E-C1-03 K-DC-C1 K-GAL-C1 K-MC-C1 K-TH-C1-A K-TH-C1-B MAG-C1-01 PM-GAL-C1",why="with the cables, next experiment")
put("sensor"," ".join(k for k in tags if re.match(r'(AT|PT|TT|TSH|TSL|FS|ZS|HS|PDT)-',k)),why="with the cables, next experiment")
put("by hand"," ".join(k for k in tags if k.startswith('SOL-')),why="carried by hand in lidded bins (DR-72)")
put("zone","GAL-C1 LK-C1-01 WIN-C1-01 HT-C1-01 NS-C1 WW-C1",why="name of a room, a door, a window or a family of lines"); put("zone","A-C1-11",why="air that the fan coil moves through the open room, no duct")
miss=sorted(set(tags)-set(C)); extra=sorted(set(C)-set(tags)); print(len(tags),'no class:',miss,'not on a sheet:',extra)
# what the model calls it, where the name differs; written before the model was asked
A={"INV-GAL-C1":"PNL-GAL-C1","PC-C1-1":"PC-C1","PC-C1-2":"PC-C1","CY-C1-02":"TH-C1","F-DX-C1-02":"TH-C1","FN-C1-05":"TH-C1","FN-C1-04":"CEL-C1","DMP-C1-06":"CEL-C1","EN-C1-01":"TOX-C1","EN-C1-02":"ML-C1","W-C1-01":"id","WM-C1":"WM-C1","NS-C1-01":"id"}
json.dump(dict(_about="E-566. AI safety gate not yet passed; human review required (DR-25).",tags={k:dict(C[k],sheets=sorted(tags[k])) for k in sorted(C)},alias=A),open("classes_E566.json","w"),indent=1)
