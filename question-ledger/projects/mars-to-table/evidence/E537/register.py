"""Mass register v1.15 (E-537: the cellar; E-536: walls of the repair room). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_14.csv',encoding='utf-8'))); A=json.load(open('/home/claude/e537w/results_E537_A1.json')); F=json.load(open('/home/claude/e537w/results_E537_A2.json'))
for r in R:
    if r[0]=='M-47': r[1]=r[1].replace('(no place yet)','(places on D-513)'); r[5]='E-523, OI-615, E-536'
w=A['kg']; mid=w['dry_total']-A['third_post_kg']+F['b one post, stronger beam']['kg']; lo,hi=mid*.75/1000,mid*1.5/1000
R.append(['M-48','Cellar under the commons: deck, racks beyond those moved, two stairs, covers, fan, detectors, mist pipe and bottle; post and stronger beams under the digester; walls of the repair room','yes']+[f'{lo:.2f} to {hi:.2f}']*2+['E-536, E-537, D-513','1',f'{mid:.0f} kg, 0.75 to 1.5 times [CL]','Claude','Costed as a range (E-537)','structure and volume'])
R.append(['M-49','Water in the cellar\'s mist bottle','yes']+['0.13 to 0.65']*2+['E-537, D-513','1','Two nozzles for 2 to 10 minutes; nobody has set the time (HOLD 197); can be made on site','Claude','Costed as a range (E-537)','water'])
csv.writer(open(M+'mass_register_v1_15.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/e537w/register_total.json','w')); print(T,mid,lo,hi)
