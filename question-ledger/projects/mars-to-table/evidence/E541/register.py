"""Mass register v1.18 (E-541: fire water worked out). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_17.csv',encoding='utf-8'))); O=json.load(open('/home/claude/e541w/results_E541_A4.json')); t=O['total_t']
x=[r for r in R if r[0]=='M-50'][0]; assert x[2]=='yes'; x[2]='no, superseded by M-55'; x[7]=x[7]+'; the drops of this low-pressure system would be too coarse (E-541)'
R.append(['M-55',f"Fire water for the whole base: two sets of nine water and six air bottles, 600 m of titanium pipe, {O['R2']['base']} nozzles, valves",'yes',f'{t[0]:.2f} to {t[1]:.2f}',f'{t[0]:.2f} to {t[1]:.2f}','E-541, D-621','1','Low: carbon-wrapped bottles; high: steel. Sizes from maker data for other uses; time and number of nozzles not settled (HOLD 198)','Claude','Costed as a range (E-541)','water'])
csv.writer(open(M+'mass_register_v1_18.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/e541w/register_total.json','w')); print(T)
