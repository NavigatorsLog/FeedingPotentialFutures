"""E-569: one class for each tag, from the sheets alone, written before the comparison with the model. python3 classes569.py   AI safety gate not yet passed; human review required (DR-25).
machine, line, valve, sensor, handle: things that must be in the model. outside: outside the shell. inside: in another case (breaker, contactor, circuit board, part of a machine). name: a place, a circuit, a kind of cover for several tags, or a stream."""
import json,re,collections
T=json.load(open('tags_E569.json')); P=dict(
 machine='BIN BNC CUT CYL DFR F FN GHR HTR HTT HX KIT LED P PBA PCK PNL RK RKU RP RSD SBA TC TEL TK TRY TSD UV WM WSH DT SHL HT FER WDT CTL AHU'.split(),
 line='A CD CO2 CW HW NS W'.split(), valve='BDD BFP CV DMP FCV FPV LCV MPEV PCV PDCV PSV RO TCV V VB XV HV-PSV FL-WM SP-TM'.split(),
 sensor='AT FS FT LC LS LT MT PDT PT TE TS TSH TSL TT VT VC-HV WT-HV ZS-HV ZSE-HV ZSG-HV EOT'.split(), handle='ES-HV HS'.split(),
 outside='BNR CMB EFV EV FA FG FL IGN MVV O2 OG PI PLT RVT VO'.split(), inside='AFD CB-HV CB-PNL GFP ISO K-BM K-HTR K-LED K-LED2 K-SHD K-STO-HV K-STO2-HV SR-HV'.split(), name='E GR HP SOL TRAY'.split())
O={ # one by one, with the reason
 'HS-Gn':('machine','handoff shelf, D-410'),'CTL-HV-Gn':('inside','controller in PNL-HV-Gn, D-412'),'CTL-Gn':('inside','controller in PNL-Gn, D-210'),'DFR-Gn':('inside','relay in PNL-Gn, D-310'),'WDT-Gn':('inside','relay in PNL-Gn, D-310'),
 'AHU-Gn':('name','older name for HX-Gn with its fans'),'FER-Gn':('name','the dosing set: TK-STK-Gn and P-DOS-Gn, D-610'),'PNL-HV-Gn':('machine','panel, D-411'),
 'TK-ME-Gn':('outside','gas bank, D-340'),'TK-ME-Gn-A':('outside','gas bank'),'TK-ME-Gn-B':('outside','gas bank'),'TK-OX-Gn':('outside','gas bank'),'TK-OX-Gn-A':('outside','gas bank'),'TK-OX-Gn-B':('outside','gas bank'),'TK-PL-Gn':('outside','pilot charge, D-340'),
 'PCV-ME-Gn':('outside','gas bank regulator'),'PCV-OX-Gn':('outside','gas bank regulator'),'PSV-ME-Gn':('outside','gas bank relief'),'PSV-OX-Gn':('outside','gas bank relief'),'V-ME-Gn-1':('outside','gas bank valve'),'V-OX-Gn-1':('outside','gas bank valve'),
 'XV-OX-Gn-2':('outside','gas valve'),'XV-PL-Gn':('outside','pilot valve'),'XV-PL-OX-Gn':('outside','pilot valve'),'AT-Gn-361':('sensor','smoke'),'TE-Gn-351':('outside','thermopile in the pilot flame'),'TSH-Gn-146':('outside','on the wall of the burner box'),
 'FL-WM-Gn':('valve','flow limiter of the fire water, D-621'),'SP-TM-Gn':('valve','sample point, D-300'),'FL-Gn-354':('outside','fusible link'),'FL-Gn-355':('outside','fusible link'),'PI-ME-Gn':('sensor','gauge, read inside the room (D-340 note 9, DR-148)'),'PI-OX-Gn':('sensor','gauge, read inside the room (D-340 note 9, DR-148)'),
 'HX-Gn-L':('machine','cold bars behind the lamps, D-427'),'VO-DB-Gn-A':('valve','burst disc or vent of the drain tank, D-321'),'TRAY-Gn':('name','older name for TRY-Gn'),'TRY-Gn':('machine','trays'),'GR-Gn':('name','the room itself'),'HP-Gn-01':('name','place behind the access panels, D-620'),'SOL-Gn-01':('name','straw and roots, a stream'),
 'K-STO-HV-Gn':('inside','contactor, D-412'),'K-STO2-HV-Gn':('inside','contactor, D-412'),'E-Gn-01':('name','circuit'),'E-Gn-02':('name','circuit'),'E-Gn-03':('name','circuit'),'HT-Gn-01':('machine','hatch of the room'),'TSH-Gn-136':('sensor','on the heater element'),'FS-WM-Gn':('sensor','flow alarm, D-621'),'DT-HT-Gn':('sensor','on the hatch, D-400'),
 'CO2-Gn-01':('line','CO2 to the room'),'RO-CO2-Gn':('valve','orifice'),'RO-W-Gn':('valve','orifice'),'HV-PSV-Gn-02':('valve','shut-off at the relief valve'),'HV-PSV-Gn-03':('valve','shut-off at the relief valve'),'TC-Gn':('machine','tray cart, D-415')}
R={}
for t,v in T.items():
    if t in O: R[t]=dict(cls=O[t][0],why=O[t][1]); continue
    m=re.match(r'^((?:[A-Z][A-Z0-9]*)(?:-(?:HV|PSV|WM|TM|STO|STO2|PNL|NS|CW|CD|TC|DOS|A|W|RN|CO2|STK|DB|HL|CT|N2|R|BM|LED|LED2|HTR|SHD))?)-Gn',t); pre=m[1] if m else t.split('-')[0]; c=[k for k,l in P.items() if pre in l] or [k for k,l in P.items() if pre.split('-')[0] in l]
    R[t]=dict(cls=c[0] if c else '?')
for t in R: R[t]['sheets']=T[t]['sheets']
print(collections.Counter(v['cls'] for v in R.values())); print([t for t,v in R.items() if v['cls']=='?']); json.dump(R,open('classes_E569.json','w'),indent=1)
for c in('machine','line','valve','sensor','handle','outside','inside','name'): print(c,' '.join(t for t,v in R.items() if v['cls']==c))
