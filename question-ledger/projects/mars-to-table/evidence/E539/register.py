"""Mass register v1.17 (E-539, E-540: cooling for loads never counted, the Mars CO2 freezers, smoke switches). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_16.csv',encoding='utf-8'))); a=json.load(open('/home/claude/e539w/results_E539_A1.json'))['R6']
f=lambda b: f"{a[b]['added_t'][0]:.2f} to {a[b]['added_t'][1]:.2f}"
R.append(['M-52','Heat rejection for electrical loads that no total had counted: fan of FCU-C1, system boards, corridor and Lookout lights, dryer, root store, cellar, repair room','yes',f('moon'),f('mars'),'E-539, D-100, D-200','1','102 kg (Moon) and 146 kg (Mars) a kW of heat; the loads are partly guessed [CL]','Claude','Costed as a range (E-539)','thermal'])
R.append(['M-53','Six CO2 freezers and a spare on the Mars air','yes','0','0.11 to 0.35','E-535, D-403','1','Weight by guess (E-535); left out of v1.13 to v1.16 by mistake','Claude','Costed as a range (E-539)','air'])
R.append(['M-54','Smoke switches at the hatches and one more smoke damper','yes','0.01','0.01','E-540, D-501','1','By guess [CL]','Claude','Costed (E-540)','several'])
csv.writer(open(M+'mass_register_v1_17.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/e539w/register_total.json','w')); print(T)
