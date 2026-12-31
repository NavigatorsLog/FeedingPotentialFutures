"""Mass register v1.21 (E-549, E-550). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_20.csv',encoding='utf-8'))); W=json.load(open('/home/claude/e550w/mass_E550.json')); k=f"{W['t'][0]} to {W['t'][1]}"
R.append(['M-62','Pipes, valves and drains of the corridor coolers and the galley, and fire water pipe beyond the 298 kg of E-541','yes',k,k,'E-549, E-550, D-420','1','Lengths from the 3D model; high end 1.6 times, for brackets and what is not drawn [CL]','Claude','Costed as a range (E-550)','services'])
csv.writer(open(M+'mass_register_v1_21.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/draw_build/E550/register_total.json','w')); print(T)
