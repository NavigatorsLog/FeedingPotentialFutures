"""Mass register v1.20 (E-546 to E-548). Run once from the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import json, csv, re
M='question-ledger/projects/mars-to-table/evidence/mass_register/'; R=list(csv.reader(open(M+'mass_register_v1_19.csv',encoding='utf-8'))); W=json.load(open('question-ledger/projects/mars-to-table/evidence/E547/mass_E547.json')); f=lambda k: f'{W[k][0]} to {W[k][1]}'
for i,n,k,e,why,sys_ in (('M-58','Escape lights: lamps with their own batteries and lights in the floor','M-58 escape lights and their batteries, t','E-547, D-418','Battery at 60 Wh/kg and lamp weights by guess [CL]','safety'),
 ('M-59','Surface lock at the far hatch: shell, outer hatch, pump, dust filter, stands, platform and stair','M-59 surface lock, t','E-548, D-419','Bare skin worked out, the rest by guess [CL]; no insulation or soil on it yet (OI-638)','structure'),
 ('M-60','Two frames in the soil wall, at the far hatch and at the way to the habitat','M-60 frames that keep two openings in the soil free, t','E-546, D-802','Low end aluminium, high end steel, the same box 120 x 120 x 6 mm','structure'),
 ('M-61','Four more breathing sets, the hook, dampers and gate of the cellar opening, signs and floor marking','M-61 safety things, t','E-547, D-418','By guess [CL]','safety')):
    R.append([i,n,'yes',f(k),f(k),e,'1',why,'Claude',f'Costed as a range ({e.split(",")[0]})',sys_])
csv.writer(open(M+'mass_register_v1_20.csv','w',encoding='utf-8',newline=''),lineterminator='\n').writerows(R)
def rng(s): m=re.match(r'^(-?[\d.]+)(?: to (-?[\d.]+))?$',s.replace(',','')); return (float(m[1]),float(m[2] or m[1])) if m else None
T={}
for col in (3,4): v=[rng(x[col]) for x in R[1:] if x[2].startswith('yes') and '.' not in x[0] and rng(x[col])]; T[R[0][col]]=[round(sum(min(a) for a in v),1),round(sum(max(a) for a in v),1)]
print(T)
