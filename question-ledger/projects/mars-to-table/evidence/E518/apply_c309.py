import json
p='site/assets/data/catalog.json'; c=json.load(open(p,encoding='utf-8')); r=[x for x in c['Claims']['rows'] if x[0]=='C-309'][0]
for a,b in (('5.7 to 15.7 kW left against 21.8 to 56.1 kW capacity','~~5.7 to 15.7 kW left against 21.8 to 56.1 kW capacity~~ 5.5 to 16.7 kW left against 21.8 to 63.7 kW capacity (E-485)'),('leaves 20 to 55 kW with no heat path','leaves ~~20 to 55 kW~~ 20 to 61 kW (E-517) with no heat path')): assert r[1].count(a)==1; r[1]=r[1].replace(a,b)
r[2]+='; E-485; E-517'; json.dump(c,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
