"""E-569 rule 1: which things that the sheets put into a growth room are in the 3D model of Rev GZ? The list of what is there (THERE) was written by reading the page's source and the dump of its shapes; each entry says what shape stands for the tag. python3 list569.py OUT.json [without TAG ...]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,collections
C=json.load(open('classes_E569.json')); WITHOUT=sys.argv[3:] if 'without' in sys.argv else []
# A1: two classes put right before the comparison: the exchanger HX-HL-Gn sits in the burner box outside (D-340: only the closed glycol loop enters the module)
C['HX-HL-Gn']['cls']='outside'
M=json.load(open('/tmp/dl_568/G1.json')); parts={m['part'] for g in('G1','G2','G3','G4') for m in json.load(open(f'/tmp/dl_568/{g}.json'))['meshes'] if m['part']}
T={}
def there(w,*t):
    for x in t: T[x]=w
there('shape of its own',*[t for t in C if t in parts])
there('two fans on the cooler','FN-Gn-A','FN-Gn-B'); there('hatch of the room (hatch.js)','HT-Gn-01','SBA-Gn-01','MPEV-Gn-01','PDT-Gn-138'); there('both plate exchangers','HX-CW-Gn-A','HX-CW-Gn-B'); there('cold bars behind the lamps (lampwater.json)','HX-Gn-L','CW-Gn-15','CW-Gn-16','CW-Gn-17','CW-Gn-18')
there('pump pair','P-CD-Gn','P-CW-Gn-A','P-CW-Gn-B','P-NS-Gn-A','P-NS-Gn-B'); there('stand with breathing sets','PBA-Gn'); there('three stock tanks','TK-STK-Gn-A','TK-STK-Gn-B','TK-STK-Gn-C'); there('tray cart on Mars, G2 to G4','TC-Gn')
there('main ducts','A-Gn-01','A-Gn-02','A-Gn-05'); there('air branch with its valves (services.json)','A-Gn-03','A-Gn-04','XV-Gn-31','XV-Gn-32','DMP-Gn-01','DMP-Gn-02'); there('pipe from the coil to the condensate tank and on to the plant food tank','CD-Gn-01','CD-Gn-02')
there('pipe of its half loop (room.js)','CW-Gn-01','CW-Gn-02','CW-Gn-05','CW-Gn-06','CW-Gn-07','CW-Gn-08','CW-Gn-11','CW-Gn-12'); there('pipe from the doorway (services.json)','CW-Gn-03','CW-Gn-04','CW-Gn-13','CW-Gn-14','CO2-Gn-01','W-Gn-01')
there('valve at a hand clamp (joints_service.json)','V-CW-Gn-A1','V-CW-Gn-A2','V-CW-Gn-A3','V-CW-Gn-A4','V-CW-Gn-A5','V-CW-Gn-B1','V-CW-Gn-B2','V-CW-Gn-B3','V-CW-Gn-B4','V-CW-Gn-B5'); there('relief line with its head above the soil','PSV-Gn-02','PSV-Gn-03')
there('one head with several cells, right','AT-Gn-101','AT-Gn-102','MT-Gn-103','TT-Gn-104','PT-Gn-105','AT-Gn-108','AT-Gn-111','TT-Gn-110'); there('one head with several cells, left','AT-Gn-112','AT-Gn-113','AT-Gn-143','AT-Gn-153','PT-Gn-114','AT-Gn-364'); there('head','AT-Gn-361','AT-Gn-363','AT-Gn-352','AT-Gn-148')
for t in WITHOUT: T.pop(t,None)
R={t:dict(cls=v['cls'],sheets=v['sheets'],there=T.get(t,'')) for t,v in C.items()}
k=('machine','line','valve','sensor','handle','outside'); n=collections.Counter((r['cls'],bool(r['there'])) for r in R.values()); print('| class | on the sheets | in the model | missing |'); tot=[0,0]
for c in k: a,b=n[(c,True)],n[(c,False)]; print(f'| {c} | {a+b} | {a} | {b} |'); tot=[tot[0]+a*(c!='outside'),tot[1]+b*(c!='outside')]
print('things in the room:',sum(tot),'there',tot[0],'missing',tot[1],f'{100*tot[1]/sum(tot):.0f}%')
for c in k: print(c,'missing:',' '.join(t for t,r in R.items() if r['cls']==c and not r['there']))
json.dump(R,open(sys.argv[1],'w'),indent=1)
