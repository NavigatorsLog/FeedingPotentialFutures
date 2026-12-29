"""E-485 records: catalog rows, decision, site text. Run once from the repository root."""
import json, re
P='site/assets/data/'; c=json.load(open(P+'catalog.json')); D=json.load(open(P+'decisions.json')); by={r[0]:r for t in c for r in c[t]['rows']}
assert 'E-485' not in by and D[-1]['id']=='DR-198'
c['Experiments']['rows'].append(['E-485','Do the room tables (light, heat, air, water, coolant, feeders, stock, harvest) still hold with the refitted crop plan of E-482, and can the lost scripts be rebuilt well enough to say so? (OI-583, HOLD 173)',
'prereg_E485.md; rebuilt.py (12 lost calculations, frozen before the held-out test); chain.py; run_E485.py; gate_a.py; amendments A1 to A4; FROZEN_E485.txt',
'Gate A: each rebuilt script matches the plan it was built from and, unseen, the other plan, at printed precision; one constant 5% wrong must fail. Gate B: totals unchanged; no rule that passed may fail; canopy air 0.20 to 0.70 m/s; exchangers at 1.2 times half-loop peak; within 3% of E-482\'s own estimate; decoy of 30% more wheat in G4 must fail',
'Rebuild: 1,574 of 1,574 values on the plan it was built from, 1,072 of 1,080 at first try on the held-out plan (8 in the last digit), 1,081 of 1,081 after one repair; whole chain 3,724 of 3,724. New plan: 266 rules judged, none worse. G4 exchanger 76.4 kW, air 11.6 m3/s; G1 fans 4.4 m3/s; G3 essential feeders 500 A, 2 x 500 kcmil; staggered peak 315.2 kW; no pipe, tank or main breaker changes',
'B1 to B4 and B6 pass; B5 FAILS as frozen: running load differs from E-482\'s estimate by 7.6% (G1) and 3.4% (G4), so that table stays held (HOLD 180). The rest adopted (DR-199); HOLD 173 resolved; Rev FV',
'Rebuild proves the arithmetic is unchanged, not that it is right; ethylene filter checked against printed values only; E-132 had counted trays and kilograms from floor area (corrected); chain needs private early inputs to rerun; E-401 water per room not redone (OI-592)','1','2026-12-28'])
c['Claims']['rows'].append(['C-448','With wheat moved to G4, the largest room load is G4 at 127.4 kW peak heat, 1,056 kg of water a day and 11.6 m3/s of air; every wire, breaker, pipe and duct rule that passed on the bigger plan still passes','DERIVED','E-485; E-482',1.0,'Desk values from planning inputs; running load per room held (HOLD 180)'])
r=by['C-444']; r[5]=r[5].replace('room load tables still to be rerun (HOLD 173)','~~room load tables still to be rerun (HOLD 173)~~ room load tables rerun in E-485; running load per room still held (HOLD 180)'); assert 'E-485' in r[5]
OI=c['OpenItems']['rows']
r=by['OI-583']; r[3]='~~Open (2026-12-28), from E-482~~ CLOSED 2026-12-28 (E-485, DR-199, Rev FV): all tables redone; exchanger 76.4 kW; G1 fans 4.4 m3/s. One table, the running load per room, moves to OI-591 (HOLD 180)'
OI+= [['OI-591','RUNNING LOAD OF EACH ROOM (HOLD 180, E-485): two estimates differ by 7.6% in G1 and 3.4% in G4, because one counted both fans and held heaters and pumps constant. Settle it with a list of real fans, pumps, heaters, lamps and controllers from data sheets. Both estimates sit at or under 80% of the allowance','Claude','Open (2026-12-28), from E-485'],
['OI-592','FREEZE-PROTECTION WATER ON THE REFITTED ROOMS (E-401): the water per room still uses the first plan\'s crop areas (G4 77.5 m2, now 89.5). The holds can only be longer, but G4 needs more water than E-401 says. Rerun E-401 for the TK-TM-Gn amounts by room','Claude','Open (2026-12-28), from E-485']]
D.append({"id":"DR-199","date":"2026-12-28","title":"Room tables on the refitted crop plan adopted, except the running load (decided 2026-12-28)","decided_by":"Claude, delegated by Christopher Blake Head","text":"AI safety gate not yet passed; human review required (DR-25). ## Basis for deciding \"Keep working the project. Solve every aspect of it that you can\" (DR-192). ## Decision [CL] 1. The room tables of E-485 replace the earlier ones on every sheet (Rev FV). HOLD 173 is resolved. 2. The essential feeders of G3, E-G3-02 and E-G3-03, are 500 A breakers on 2 x 500 kcmil aluminium. G4's coolant exchangers are 76.4 kW. G1's fans run at 4.4 m3/s, set by the air speed over the plants. 3. E-485 failed one of its own rules: the running load of G1 and G4 differs from E-482's estimate by more than 3%. The rule says a failing table is held, so that table gets HOLD 180 and OI-591. 4. D-410 counts trays and kilograms from the crop on the racks, not from floor area. Christopher can change any of it.","decider_evidence":["E-482","E-485","OI-583","OI-591","OI-592"]})
json.dump(c,open(P+'catalog.json','w'),indent=1,ensure_ascii=False); json.dump(D,open(P+'decisions.json','w'),indent=1,ensure_ascii=False)
SUP='<span class="sup"> (superseded)</span>'
def page(f,edits):
    s=open(f,encoding='utf-8').read()
    for a,b in edits: assert s.count(a)>=1,(f,a[:90]); assert s.count(a)==1,(f,a[:90],s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
s=open('site/drawings.html',encoding='utf-8').read(); cards={m.group(1):m.start() for m in re.finditer(r'<article class="dx" id="(D-\d+)"',s)}
def card(d,old,new,strike=True):
    """strike old text inside one card and add the new text after it."""
    global s
    i=s.index(f'id="{d}"'); j=s.index('</article>',i); t=s[i:j]; assert t.count(old)==1,(d,old[:70],t.count(old)); t=t.replace(old,(f'<s>{old}</s>{SUP} ' if strike else '')+new); s=s[:i]+t+s[j:]
def bullet(d,x):
    global s
    i=s.index(f'id="{d}"'); j=s.index('</article>',i); k=s.index('<p class="still">',i,j); k2=s.rindex('</ul>',i,k); s=s[:k2]+f'<li>{x}</li>'+s[k2:]
card('D-100','must accept 314.4 kW at the staggered light schedule (334.4 kW if every room were lit at once); the radiator area quoted is still the earlier estimate (E-340)','must accept 315.2 kW at the staggered light schedule (334.4 kW if every room were lit at once), which takes about 813 to 1,473 m2 of radiator (E-485)')
bullet('D-200','Since Rev FV: the rooms are shown with the crops where the racks really hold them. G4 is the heaviest at 127.4 kW peak, G2 the lightest at 43.6 kW (E-485)')
bullet('D-205','Since Rev FV: G3 needs only a 500 A breaker on each essential feeder (was 600 A), all the cable weighs 1,260 kg, and the worst path drops 1.83% (E-485)')
bullet('D-300','Since Rev FV: G4 turns over the most water, 1,056 kg a day, and G2 the least, 246 kg (E-485)')
bullet('D-301','Since Rev FV: make-up water for G4 is 21.4 kg a day and for G2 10.6 kg; no tube or tank changes size (E-485)')
bullet('D-302','Since Rev FV: with peanut in two of G3\'s upper blocks, the 7-bin carry is again the largest (it had been 10 bins on the last plan) (E-485)')
card('D-310','about 14 to 26 m3/h per room','about 14 to 28 m3/h per room')
bullet('D-310','Since Rev FV: the heat and gas table is on the refitted crop plan, and the coolant exchangers it feeds match it (E-485)')
card('D-311','would blow 0.77 m/s across the plants in the wheat rooms','would blow 0.74 m/s across the plants in G4'); card('D-311','cold plates on the lights bring it to 0.55 m/s','cold plates on the lights bring it to 0.52 m/s')
card('D-311','whether G1 and G2 need more air at the plants than their heat alone requires','the real running load of each room (HOLD 180). G1 does need more air than its heat asks for, so its fans run at 4.4 m3/s (E-482, E-485)')
bullet('D-320','Since Rev FV: each room is left with 5.5 to 16.7 kW once lights are shed, against the 21.8 to 63.7 kW one half loop can carry (E-485)')
bullet('D-321','Since Rev FV: G4\'s exchangers grow to 76.4 kW each; every pipe stays the same size (E-485)')
card('D-410','G3 plants wheat in 7 blocks (every 12.9 days) instead of 6, and the lean version L comes to 10.3 to 14.6 kg per m2 of crop','G3 plants 6 blocks of wheat (every 15 days) and 2 of peanut, and the lean version L comes to 9.7 to 13.8 kg per m2 of lit crop (E-485)')
bullet('D-410','Since Rev FV: trays and kilograms are counted from the crops on the racks. The old figures had used floor area with the aisles in it (E-485)')
a=' 179 holds are numbered across the set (HOLD 1 to 179), of which 81 are marked resolved and 98 are still open (Rev FU: HOLD 175 to 179, on lifting, leak limits, who builds the base, soil bags and ground support, added by E-484 on D-801)'; assert s.count(a)==1
s=s.replace(a,f' <s>{a.strip()}</s>{SUP} 180 holds are numbered across the set (HOLD 1 to 180), of which 82 are marked resolved and 98 are still open (Rev FV: HOLD 173 resolved and HOLD 180, the running load of each room, added by E-485)')
open('site/drawings.html','w',encoding='utf-8').write(s)
m=open('site/mars.html',encoding='utf-8').read(); a='must accept 314.4 kW at the staggered light schedule (334.4 kW if every room were lit at once); the radiator area quoted is still the earlier estimate (E-340)'
assert m.count(a)==1,m.count(a); m=m.replace(a,f'<s>{a}</s>{SUP} must accept 315.2 kW at the staggered light schedule (334.4 kW if every room were lit at once), which takes about 813 to 1,473 m2 of radiator (E-485)'); open('site/mars.html','w',encoding='utf-8').write(m)
g=open('site/glossary.html',encoding='utf-8').read(); a='<tr data-tok="FU" data-kind="prefix"><td><b>FU-</b></td><td>drawing revision FU (current, E-484) <span class="mute">(drawings.html)</span></td></tr>'; assert g.count(a)==1
g=g.replace(a,'<tr data-tok="FU" data-kind="prefix"><td><b>FU-</b></td><td>drawing revision FU (superseded, E-484) <span class="mute">(drawings.html)</span></td></tr><tr data-tok="FV" data-kind="prefix"><td><b>FV-</b></td><td>drawing revision FV (current, E-485) <span class="mute">(drawings.html)</span></td></tr>'); open('site/glossary.html','w',encoding='utf-8').write(g)
print('ok')
