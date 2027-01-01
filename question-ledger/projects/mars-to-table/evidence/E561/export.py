"""E-561: layout.json as a small list for the walkthrough (src/cables.json), millimetres. AI safety gate not yet passed; human review required (DR-25)."""
import json
L=json.load(open('/home/claude/e561w/layout.json')); R=["tray","power","signal","hold","panel"]; r=lambda v,k=1:[round(1000*x,k) for x in v]
i=lambda v:[int(x) if x==int(x) else x for x in v]
B=[[i(r(b['c'])),i(r(b['h'])),None if b['ax'] is None or all(abs(abs(x)-1)<1e-6 or abs(x)<1e-6 for a in b['ax'] for x in a) and False else ([round(x,4) for a in b['ax'][:2] for x in a] if b['ax'] else None),R.index(b['role'])] for b in L['boxes']]
T=[[t['id'],[i(r(p,0)) for p in t['P']],round(1000*t['r'],1),R.index(t['role'])] for t in L['tubes']]
json.dump({"_about":"E-561, sheet D-424: trays, cables and hangers of a growth room, in mm; judged by judge561.py. AI safety gate not yet passed; human review required (DR-25).","boxes":B,"tubes":T},open('/home/claude/e502_walk/src/cables.json','w'),separators=(',',':')); import os; print(os.path.getsize('/home/claude/e502_walk/src/cables.json'))
