"""E-539: claim cards PC-02 and PC-12, the sentence checks and Earth's water figure. Run once from the repository root, after apply_records.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, html
SUP='<span class="sup"> (superseded)</span>'; S=lambda o,n: f'<s>{o}</s>{SUP} {n}'
def one(s,a,b): assert s.count(a)==1,(a[:90],s.count(a)); return s.replace(a,b)
p='site/assets/data/claims_dashboard.json'; d=json.load(open(p,encoding='utf-8')); t=open('site/claims.html',encoding='utf-8').read()
C={b['id']:(a,b) for a,b,*_ in d['claims']}; card=lambda i: re.search(rf'<details class="facet" id="{i}".*?</details>',t,re.S).group(0)
# PC-02
a,b=C['PC-02']; old=card('PC-02'); x=old
b['numbers']=['3.06 km','83%','48%','79 to 82%']; b['number_sources']=[{'num':'3.06 km','file':'E091/DR-31.md'}]+[{'num':n,'file':'evidence/E539/results_E539_A1.json'} for n in ('83%','48%','79 to 82%')]
b['experiments'].append('E-539'); b['decisions'].append('DR-227')
b['maturity']=1; mb='Maturity 1 since 2026-12-30: the light figures are now those of E-539, one desk look that counts every power load. Its sum is that of E-216 (maturity 3), which it reproduced first.'; b['maturity_basis']='~~Maturity 3~~ '+mb
f0='P10 crops (DR-87, E-216): one unit out, crop light 84.0% with robots paused, 80.8 to 82.9% with robots on (reserve at least 702 days); two out 48.8%; one left 13.5%, where the 2.0 t reserve lasts about 157 days against the 171.2-day crew-flight gap, so the extra food flight is planned (DR-52; E-220'
f1='Every load counted (E-539): one unit out, crop light 82.7 to 83.4% with robots stopped, 79.5 to 82.3% with robots on (reserve about 662 days); two out 47.4 to 48.1%; one left 12.2 to 12.9%, where the 2.0 t reserve lasts about 155 days against the 171.2-day crew-flight gap, so the extra food flight is planned (DR-52; E-220'
assert f0 in b['failure_case']; b['failure_case']=b['failure_case'].replace(f0,f1)
b['plain']='Corrected three times. E-212 took old figures from a superseded table; E-216 fixed that for the bigger crop plan. E-539 then counted every power load, some of which had been in no total: about 83% with one reactor out and about 48% with two.'
b['correction']={'old':b['correction']['new'],'new':'With the bigger crop plan (DR-87), one down dims the crop lights to about 83% (79 to 82% with the harvest robots kept on) and two down to about 48% (E-539, D-201)'}
x=one(x,'· maturity 3</summary>','· maturity 1</summary>'); x=re.sub(r'(<b>In short:</b>).*?(</p>)',lambda m:m[1]+' '+html.escape(b['plain'],quote=False)+m[2],x,count=1,flags=re.S)
x=one(x,'E-216</a><a class="chip" href="library.html?q=DR-29">','E-216</a><a class="chip" href="library.html?q=E-539">E-539</a><a class="chip" href="library.html?q=DR-29">'); x=one(x,'DR-51</a></td></tr>','DR-51</a><a class="chip" href="library.html?q=DR-227">DR-227</a></td></tr>')
x=re.sub(r'(<tr><th>3 Maturity</th><td>).*?(</td></tr>)',lambda m:m[1]+f'1 Asserted. <s>Maturity 3</s>{SUP} '+mb+m[2],x,count=1,flags=re.S); x=one(x,f0,f1); t=t.replace(old,x)
t=one(t,'<a href="#PC-02">PC-02</a></td><td>Power</td><td>The Moon</td><td class="num">3</td>','<a href="#PC-02">PC-02</a></td><td>Power</td><td>The Moon</td><td class="num">1</td>')
# PC-12
w0='saving about 10.5 tonnes of water a day (D-402; E-516)'; w1='saving about 10.7 tonnes of water a day (D-402; E-539)'
a2,b2=C['PC-12']; b2['numbers']=['10.7']; b2['experiments'].append('E-539'); old=card('PC-12'); x=one(old,w0,S(w0,w1)); x=one(x,'E-138</a><a class="chip" href="library.html?q=DR-34">','E-138</a><a class="chip" href="library.html?q=E-539">E-539</a><a class="chip" href="library.html?q=DR-34">'); t=t.replace(old,x)
e=open('site/earth.html',encoding='utf-8').read(); open('site/earth.html','w',encoding='utf-8').write(one(e,w0,S(w0,w1)))
# counts
L0,L1='14 at level 1, 3 at level 2, 3 at level 3','15 at level 1, 3 at level 2, 2 at level 3'; d['summary']['levels']=one(d['summary']['levels'],L0+' (',L1+' (2026-12-30: PC-02 lowered with E-539; '); t=one(t,L0+'.',S(L0,L1+'.'))
def now_text(z):
    y=re.sub(r'<s>.*?</s>|<span class="sup">.*?</span>|<span class="chip[^>]*>.*?</span>',' ',z,flags=re.S); y=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',y))); return re.sub(r'\s+([.,;)])',r'\1',re.search(r'maturity \d (.*?) In short:',y).group(1)).replace('( ','(').strip()
A={z[4:9]:z for z in re.split(r'(?=id="PC-\d\d")',t)[1:]}; a['now']=now_text(A['PC-02']); a2['now']=now_text(A['PC-12'])
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False); open('site/claims.html','w',encoding='utf-8').write(t)
p='tools/claims_vs_drawings.json'; j=json.load(open(p,encoding='utf-8')); c=j['claims']
c['PC-02']=[['D-201','Stand-off, base to each unit (km) 3.06'],['D-201','Crop light, one unit out (%) 79.5 to 82.3'],['D-201','Crop light, two units out (%) 47.4 to 48.1'],['D-201','crop lights dim to about 79 to 82%']]
j.setdefault('number_notes',{}).setdefault('PC-02',{})['83%']='robots stopped: 82.7 to 83.4% in load-shed plan v9 (E-539); D-201 prints the case with the robots on'
c['PC-12']=[q if 'evaporative' not in q[1] else ['D-402','Water an evaporative cooler would use (t/d) 10.7'] for q in c['PC-12']]; json.dump(j,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
p='tools/room_numbers.json'; j=json.load(open(p,encoding='utf-8')); q=[]
for z in j['sentences']:
    y=z['says']
    if y.startswith('Food system connected design load'): z['at']=['D-202']; q.append(z); q.append({'at':['D-201'],'says':y.replace('Food system connected design load (kW)','Rooms and galley panel, design (kW)')}); continue
    if y.startswith(('Design load with harvest','Peak with harvest','food system {E205')) or 'must accept' in y or 'for the food system alone' in y: continue   # E-539: these now print every load and come from evidence/E539, not from the room tables
    if y.startswith('MDP-01 main bus peak load'): q+=[{'at':z['at'],'says':'MDP-01 main bus peak load (kW) {E342.kW|.1f}'},{'at':z['at'],'says':'MDP-01 peak current (A) {E342.A|.0f}'}]; continue
    q.append(z)
print(len(j['sentences']),'->',len(q)); j['sentences']=q; json.dump(j,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
