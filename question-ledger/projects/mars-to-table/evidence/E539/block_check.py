"""Does any note or table text run into the title block? python3 block_check.py DIR"""
import json,glob,sys
bad={}
for f in sorted(glob.glob(sys.argv[1]+'/*D-*.json')):
    d=json.load(open(f)); tb=[t['bbox'] for t in d['texts'] if t['role']=='titleblock' and t.get('bbox')]
    if not tb: continue
    x0=min(b[0] for b in tb)-.06; y1=max(b[3] for b in tb)+.14
    h=[t['text'][:70] for t in d['texts'] if t['role']!='titleblock' and t.get('bbox') and t['bbox'][2]>x0 and t['bbox'][1]<y1 and t['bbox'][0]>x0-3 and t['bbox'][0]<17]
    h=[x for x in h if x.strip()]
    if h: bad[f.split('D-')[-1][:3]]=(round(x0,2),round(y1,2),len(h),h[:3])
print(bad)
