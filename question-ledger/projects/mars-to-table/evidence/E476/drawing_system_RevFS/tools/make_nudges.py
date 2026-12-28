"""Rebuild the label-shift table from saved sheet records. Usage: make_nudges.py RECORD_DIR OUT.json"""
import json,glob,sys
o={}
for p in glob.glob(sys.argv[1]+'/D-*.json'):
    d=json.load(open(p))
    for t in d['texts']:
        if t.get('nudge'): o[f"{d['sheet']}|{t['text']}|{t['anchor'][0]:.3f}|{t['anchor'][1]:.3f}"]=t['nudge']
json.dump(o,open(sys.argv[2],'w'),indent=0,ensure_ascii=False); print(len(o))
