import json,sys,copy
E='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485'; sys.path.insert(0,E)
import rebuilt as R
I=json.load(open(E+'/tables/E188_in.json')); I['capture_options']={**{k:v for k,v in zip('ABC',(0,.3,.4))},**{str(c/100):c/100 for c in range(5,30,3)}}
import inspect; o=R.e188(I,floor=.2)
for k,v in o['options'].items(): print(k,{g:(round(r['v_canopy'],2),round(r['duct_share'],3),round(r['fan_kW_each'],1),round(r['cold_plate_kW'],1),round(r['running_kW'],1)) for g,r in v['rooms'].items()},v['feasible'],v['K2_all'])
