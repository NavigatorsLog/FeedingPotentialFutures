import json
p='site/assets/data/catalog.json'; c=json.load(open(p,encoding='utf-8')); o=c['OpenItems']['rows']; assert o[-1][0]=='OI-610'
o.append(['OI-611','OUTSIDE MATERIALS AND THEIR EXPOSURE (question ledger, Q-0472): list every material left outside or in vacuum (soil-bag cloth, aerogel and its cover, foil blanket, deck posts, seals, cables, coatings) with what ultraviolet light, vacuum, radiation, atomic wear and dust do to it over the stay, from published test data. Done so far: tank plastics and radiation (E-423), the Moon blanket in vacuum (E-500, TP-33), dust in the lock (E-137, TP-22). Sunlight on the aramid bags is open (OI-589)','Claude','Open (2026-12-29), from blind review P401 to P406 of Q-0472'])
json.dump(c,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
