"""Mass register v1.16 (E-538: shared fire water, thresher filter, lighter covers). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_15.csv',encoding='utf-8'))); r=json.load(open('/home/claude/e538w/results_E538_A1.json')); lo,hi=r['mist']['0.9']['B']['t'],r['mist']['5.0']['B']['t']
for x in R:
    if x[0]=='M-48': mid=607.4-161.3-2*(14-r['cover']['kg']); x[1]=x[1].replace('mist pipe and bottle','mist pipe'); x[3]=x[4]=f'{mid*.75/1000:.2f} to {mid*1.5/1000:.2f}'; x[5]='E-536, E-537, E-538, D-513'; x[7]=f'{mid:.0f} kg, 0.75 to 1.5 times [CL]; its mist bottle is in M-50 now, and both covers are lighter'
    if x[0]=='M-49': x[2]='no, superseded by M-50'; x[7]='Counted in M-50 since E-538'
R.append(['M-50','Fire water for the whole base: two shared sets of water and bottles, and two pipes with a branch to every space','yes']+[f'{lo:.2f} to {hi:.2f}']*2+['E-538, D-514','1','Two nozzles open for 10 minutes at 0.9 to 5 L a m2 a minute; rate not chosen (HOLD 198); as drawn before, a bottle in every space, it would be '+f"{r['mist']['0.9']['A']['t']:.1f} to {r['mist']['5.0']['A']['t']:.1f} t",'Claude','Costed as a range (E-538)','water'])
R.append(['M-51','Thresher dust filter and fan, cable to the Mars CO2 freezers, cover magnet','yes','0.02 to 0.04','0.02 to 0.04','E-538, D-514','1','About 30 kg by guess [CL]','Claude','Costed (E-538)','several'])
csv.writer(open(M+'mass_register_v1_16.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
json.dump(T,open('/home/claude/e538w/register_total.json','w')); print(T,mid)
