"""Mass register v1.19 (E-544, E-545: corridor ducts, pipes, valves). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_18.csv',encoding='utf-8'))); W=json.load(open('question-ledger/projects/mars-to-table/evidence/E544/weights_E544.json')); a,b=W['M-56_t']; w=W['water_t']
R.append(['M-56','Corridor services beyond M-41 and M-42: second main duct and branches, 18 smoke valves and 18 dampers at their real weight, cooling and glycol branches to the rooms, foam, fan coil and waste tank of the commons','yes',f'{a} to {b}',f'{a} to {b}','E-544, E-545, D-417','1','Only what those two lines did not hold; fan coil 60 to 140 kg and tank 15 to 25 kg by guess [CL]; brackets not weighed (OI-636)','Claude','Costed as a range (E-544)','thermal'])
R.append(['M-57','Water and glycol standing in those pipes','yes',f'{w}',f'{w}','E-545, D-417','1','Can be filled from water made on site','Claude','Costed (E-545)','water'])
csv.writer(open(M+'mass_register_v1_19.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
print(T)
