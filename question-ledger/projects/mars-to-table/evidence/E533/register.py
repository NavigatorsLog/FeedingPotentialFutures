"""Mass register v1.14 (E-533, and the E-523 machines that had no line). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_13.csv',encoding='utf-8'))); K=sum(p['kg'] for p in json.load(open('/home/claude/e529m/results_E529.json'))['pipes'].values()); J=json.load(open('/home/claude/e533w/results_E533_A3.json')); j=J['plans']['R by the rules']['kg']
lo=max(0,j-.4*K)+J['converters']['extra_kg']+J['all_fly_kg']+90; hi=max(0,j-.15*K)+J['converters']['extra_kg']+J['all_fly_kg']+90+250
R.append(['M-46','Joints over the allowance in M-41, spare converter modules, small spares, closed mill, metal printer','yes']+[f'{lo/1000:.2f} to {hi/1000:.2f}']*2+['E-533, D-807, D-808','1','Joints 555 kg against 223 to 595 in M-41; 15 spare modules 162 kg; spares 23; mill 90; printer 0 to 250 [CL]','Claude','Costed as a range (E-533)','several'])
R.append(['M-47','Drying cabinet, thresher, root store, tray row drives and hooks (no place yet)','yes','0.35','0.35','E-523, OI-615','1','0.44 t less the 0.09 t already in E-519 [CL]','Claude','Costed (E-523)','crops'])
csv.writer(open(M+'mass_register_v1_14.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/e533w/register_total.json','w')); print(T,lo,hi)
