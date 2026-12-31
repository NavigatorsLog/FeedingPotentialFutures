"""Does any note or table text run into the title block of a sheet? python3 tools/check_title_block.py [DIR]   (run from the repository root). Added after E-539, when four sheets did and the drawing build did not notice. AI safety gate not yet passed; human review required (DR-25)."""
import json,glob,sys
bad={}
for f in sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else 'question-ledger/projects/mars-to-table/evidence/drawings')+'/*D-*.json')):
    d=json.load(open(f)); tb=[t['bbox'] for t in d['texts'] if t['role']=='titleblock' and t.get('bbox')]
    if not tb: continue
    x0=min(b[0] for b in tb)-.06; y1=max(b[3] for b in tb)+.14
    h=[t['text'][:70] for t in d['texts'] if t['role']!='titleblock' and t.get('bbox') and t['bbox'][2]>x0 and t['bbox'][1]<y1 and t['bbox'][0]>x0-3 and t['bbox'][0]<17]
    h=[x for x in h if x.strip()]
    if h: bad[f.split('D-')[-1][:3]]=(round(x0,2),round(y1,2),len(h),h[:3])
print('title block check:',len(bad),'sheets with text in the block',bad); sys.exit(1 if bad else 0)
