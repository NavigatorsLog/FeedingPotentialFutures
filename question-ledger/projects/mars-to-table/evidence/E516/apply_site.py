"""E-510 to E-516 site text. Run once from the repository root, after apply_records.py."""
import json, re
SUP='<span class="sup"> (superseded)</span>'; N=('mars','drawings','earth','claims','index'); F={f:open(f'site/{f}.html',encoding='utf-8').read() for f in N}
def sup(old,new,pages,n=1):
    for f in pages: assert F[f].count(old)==n,(f,old[:80],F[f].count(old)); F[f]=F[f].replace(old,f'<s>{old}</s>{SUP} '+new)
def rep(old,new,f): assert F[f].count(old)==1,(f,old[:80],F[f].count(old)); F[f]=F[f].replace(old,new)
dm=('drawings','mars'); d=('drawings',)
sup('about 239 to 308 t, and the Mars base about 251 to 328 t, with floors and frames sized and the last of the base&#x27;s own equipment weighed (E-503, E-505); 8 to 21 t of that is water and air that could be made on site (E-489, DR-201)','about 238 to 296 t, and the Mars base about 248 to 314 t, now that the liner, soil bags and ducts are chosen and Mars rooms have thicker insulation and less freeze water (E-510 to E-512); 8 to 21 t of that on the Moon, and about 0 to 14 t on Mars, is water and air that could be made on site',dm)
sup('about 239 to 308 t now that floors and frames are sized and the last equipment is weighed (E-503, E-505, DR-203; register v1.10); the largest unknowns are the inside liner and the cloth of the soil bags (OI-602)','about 238 to 296 t with the liner, soil bags and ducts chosen (E-512, DR-207; register v1.11)',d)
sup('about 251 to 328 t, against 239 to 308 t on the Moon (E-503, E-505); 11 to 20 t of that is the insulation around the rooms, which no total had counted (E-489, DR-201)','about 248 to 314 t, against 238 to 296 t on the Moon (E-510 to E-512); 17 to 26 t of that is the insulation around the rooms, 75 mm of aerogel on the growth rooms (DR-206)',d)
sup('and on Mars 13 to 15 h with its soil on and 6 to 8 h before it, with 50 mm aerogel and openings in the floor that let warm air rise by itself (E-507, D-803)','and on Mars 15 to 17 h with its soil on and 9 to 11 h before it, with 75 mm aerogel, half the freeze water, and openings in the floor that let warm air rise by itself (E-510, DR-206, D-803)',dm)
sup('On Mars the bags lie on the aerogel, and the soil helps: about 13 hours, not 6 (E-507)','On Mars the bags lie on the aerogel, 75 mm thick, and the soil helps: about 15 hours, not 9 (E-510)',d)
sup('Mars needs about 10.1 kW per room to do it under 50 mm aerogel, in the current room on the bigger plan (E-375)','Mars needs about 7.6 kW per room to do it under 75 mm aerogel, with an allowance for heat that leaks around it (E-511)',d)
sup('about 2.4 to 2.8 t in the current room, E-375','about 1.9 to 2.2 t with composite tanks, E-511',d)
a='<li>Soil goes on both sides together, so a room can&#x27;t roll</li>' if '<li>Soil goes on both sides together, so a room can&#x27;t roll</li>' in F['drawings'] else "<li>Soil goes on both sides together, so a room can't roll</li>"
rep(a,a+'<li>The bags are 1.0 x 0.5 x 0.5 m, 375 kg each, of woven aramid, laid one course deep like bricks (E-512)</li><li>A Mars room may lose only 8 W per degree around its insulation; the sheet gives the start-up test (E-511)</li>','drawings')
sup('187 holds are numbered across the set (HOLD 1 to 187), of which 86 are marked resolved and 101 are still open (Rev GA: HOLD 187, the floor openings and their finish, added by E-507)','188 holds are numbered across the set (HOLD 1 to 188), of which 86 are marked resolved and 102 are still open (Rev GB: HOLD 188, heat that leaks past the Mars insulation, added by E-511)',d)
rep('<p class="lede">53 engineering sheets','<p class="lede">57 engineering sheets','drawings'); rep('<div class="stat">53<small>engineering drawing sheets','<div class="stat">57<small>engineering drawing sheets','index')
# the six claims (E-516): same words on the claim's own page and on the claims page
def claim(old,new,pg): 
    for f in (pg,'claims'): assert F[f].count(old)==1,(f,old,F[f].count(old)); F[f]=F[f].replace(old,f'<s>{old}</s> {new}')
claim('about 2,340 kg of water a day','about 2,512 kg of water a day (bigger crop plan, D-300; E-516)','mars')
claim('saving about 9.5 tonnes of water a day','saving about 10.5 tonnes of water a day (D-402; E-516)','earth')
claim('is about 10 minutes, 20 conservative (D-700).','is about 10 minutes, 20 at a careful pace, with both ways open; with the first corridor segment on fire it is about 12 and 24 (D-700; E-516).','mars')
claim('a standby generator for survival loads (D-202)','a 100 kW standby generator for survival loads and one chiller (D-202, DR-128; E-516)','earth')
s=F['claims']
def c1(old,new):
    global s; assert s.count(old)==1,(old[:70],s.count(old)); s=s.replace(old,new)
c1('<b>In short:</b> Drawn; the generator is not yet sized.','<b>In short:</b> <s>Drawn; the generator is not yet sized.</s> Drawn; the generator is sized on paper at 100 kW (DR-128).')
c1('<b>In short:</b> Computed; equipment still to be chosen.','<b>In short:</b> Computed; equipment still to be chosen. The figure was from the earlier crop plan. Corrected.')
c1('Drawn on D-202; generator rating open (HOLD 84).','Drawn on D-202; <s>generator rating open (HOLD 84)</s> generator rated in DR-128 (HOLD 84 settled).')
D='<a class="chip" href="drawings.html#D-003">HOLD '
def chip(pid,h):
    global s; i=s.index(f'id="{pid}"'); j=s.index('</details>',i); b=s[i:j]; k=f'{D}{h}</a>'; assert b.count(k)==1 or f'HOLD {h}</a>' in b,(pid,h); b2=re.sub(r'<a class="chip" href="drawings.html#D-00\d">HOLD '+str(h)+'</a>',f'<span class="src">HOLD {h} settled</span>',b); assert b2!=b,(pid,h); s=s[:i]+b2+s[j:]
chip('PC-13',84); chip('PC-12',120)
i=s.index('id="PC-01"'); j=s.index('</details>',i); b=s[i:j]; k='Checked against Rev DZ; the current set is Rev GB, not yet compared for this claim.'; assert b.count(k)==1; s=s[:i]+b.replace(k,'Compared with Rev GB (E-516): agrees on the 89%. The 9 kg is on no sheet; it comes from E-088.')+s[j:]
i=s.index('id="PC-07"'); j=s.index('</details>',i); b=s[i:j]; assert b.count(k)==1; s=s[:i]+b.replace(k,'Compared with Rev GB (E-516): agrees. 7.7 m is the metal shell; a Mars growth room is 7.85 m across over its insulation (D-802).')+s[j:]
s=s.replace(k,'Compared with Rev GB (E-516): agrees.'); s=s.replace('<th>2 Drawing, Rev DZ</th>','<th>2 Drawing</th>'); assert 'Rev DZ' not in s, [s[m.start()-80:m.end()+80] for m in re.finditer('Rev DZ',s)][:3]
c1('CLAIMS AND EVIDENCE · E-212 · 2026-12-01','CLAIMS AND EVIDENCE · E-212, E-516 · 2026-12-29')
# the count 12 is right, but the table did not mark PC-06; its label was added the same day, and tools/check_claims.py now compares page, table and data file.
c1('<div class="stat">10<small>claims were wrong, overstated, or changed by a later decision','<div class="stat"><s>10</s> 12<small>claims were wrong, overstated, or changed by a later decision')
def row(pid,h):
    global s; m=re.search(r'<tr><td style="white-space:nowrap"><a href="#'+pid+r'">.*?</tr>',s); b=m.group(0); b2=re.sub(r'<td class="num">'+str(h)+r'</td><td></td></tr>$',f'<td class="num">{h-1}</td><td>corrected</td></tr>',b); assert b2!=b,b; s=s.replace(b,b2)
row('PC-12',2); row('PC-13',2)
a='every open hold was checked against D-003 and D-005.'; c1(a,a+' Since E-516 the claims are compared with the current drawings at every release, and the release stops if one no longer matches.')
P='''<section class="band" style="padding-top:0" id="power"><div class="wrap"><h2>Which power number is which</h2>
<p class="src">Several power totals appear on this site. They answer different questions, so they differ. All are on the current crop plan (E-340, E-343, E-488).</p>
<div class="tbl"><table><thead><tr><th>What is counted</th><th>kW</th><th>What it is for</th><th>Sheet</th></tr></thead><tbody>
<tr><td>Crop lights only, daily average</td><td class="num">127</td><td>Growing</td><td>D-100, D-200</td></tr>
<tr><td>Four growth rooms, daily average</td><td class="num">283</td><td>Energy a day; heat a day</td><td>D-100, D-200</td></tr>
<tr><td>Food system, daily average: rooms and commons</td><td class="num">288</td><td>Energy budget</td><td>D-100, D-200</td></tr>
<tr><td>Food system, highest, with the rooms\' days staggered as planned</td><td class="num">315</td><td>Heat the base must throw off</td><td>D-100</td></tr>
<tr><td>Food system with every light on at once</td><td class="num">334</td><td>Worst case for cables and panels</td><td>D-100, D-200</td></tr>
<tr><td>Main switchboard: all of that, plus harvest robots and the galley at full use</td><td class="num">357</td><td>Main breaker and feeder</td><td>D-205</td></tr>
<tr><td>One essential bus: what keeps rooms alive</td><td class="num">156</td><td>Transfer switches, backup feeders</td><td>D-205</td></tr>
<tr><td>Earth twin, whole site with its chillers</td><td class="num">422</td><td>Utility service</td><td>D-202</td></tr>
</tbody></table></div>
<p class="src">Older totals of 267.8, 316.7, 317 and 337 kW are the same things on the earlier, smaller crop plan. Still open: losses in converters and cables for each total, and a list of real machines (OI-263, OI-591).</p>
</div></section>
'''
a='<section class="band" style="padding-top:0"><div class="wrap"><h2>All 20 claims</h2>'; c1(a,P+a); F['claims']=s
for f in N: open(f'site/{f}.html','w',encoding='utf-8').write(F[f])
q='site/assets/data/claims_dashboard.json'; j=json.load(open(q)); j['summary'].update(date='2026-12-29',rev='GB',corrected=12,compared='E-516: compared with the current drawings at every release (tools/check_claims.py)')
for a_,b_,*_ in j['claims']:
    if b_['id']=='PC-13': b_['holds_open']=[83]; b_['maturity_basis']='Drawn on D-202; generator rated in DR-128 (HOLD 84 settled).'; b_['plain']='Drawn; the generator is sized on paper at 100 kW (DR-128).'
    if b_['id']=='PC-12': b_['holds_open']=[119]
    if b_['id']=='PC-08': b_['numbers']=['2,512','98%']; b_['number_sources'][0]={"num":"2,512","file":"E340/E049_results_P10.json","source_value":"2,512"}
json.dump(j,open(q,'w'),indent=1,ensure_ascii=False)
for m,sh in(('module1','sheet D-300'),('module2','sheets D-310 and D-320')):
    q=f'site/walkthrough/data/{m}.json'; t=open(q,encoding='utf-8').read(); j=json.loads(t); a=j['status']; b=a+f' The current set is Rev GB: every part here is still on {sh} (E-516), but sizes and flows may have changed since.'; ja=json.dumps(a,ensure_ascii=False); assert t.count(ja)==1,(m,t.count(ja)); open(q,'w',encoding='utf-8').write(t.replace(ja,json.dumps(b,ensure_ascii=False)))
g=open('site/glossary.html',encoding='utf-8').read(); m=re.search(r'<tr data-tok="GA" data-kind="prefix">.*?</tr>',g); a=m.group(0); assert 'current' in a
g=g.replace(a,a.replace('current','superseded')+a.replace('GA','GB').replace('E-508','E-512')); open('site/glossary.html','w',encoding='utf-8').write(g)
O='https://feeding-potential-futures.netlify.app'; W='https://navigatorslog.github.io/FeedingPotentialFutures'
for p in('CITATION.cff','.zenodo.json','site/robots.txt','site/sitemap.xml','tools/site_pages/build.py'):
    t=open(p,encoding='utf-8').read(); assert O in t,p; open(p,'w',encoding='utf-8').write(t.replace(O,W))
print('ok')
