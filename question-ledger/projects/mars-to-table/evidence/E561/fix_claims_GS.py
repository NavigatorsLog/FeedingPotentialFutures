"""E-561: headline claims PC-02 and PC-12 and the Earth page with the heat of the room cables. Run once after apply_GS.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, html, glob
SUP='<span class="sup"> (superseded)</span>'; t=open('site/claims.html',encoding='utf-8').read(); d=json.load(open('site/assets/data/claims_dashboard.json',encoding='utf-8')); B={b['id']:(a,b) for a,b,*_ in d['claims']}
def art(k,f):
    global t; m=re.search(rf'id="{k}".*?(?=id="PC-\d\d"|$)',t,re.S); x=m[0]; y=f(x); assert y!=x; t=t[:m.start()]+y+t[m.end():]
def one(x,a,b): assert x.count(a)==1,(a[:70],x.count(a)); return x.replace(a,b)
# PC-02
a,b=B['PC-02']; old='one down dims the crop lights to about 83% (79 to 82% with the harvest robots kept on) and two down to about 48% (E-539, D-201)'; new='one down dims the crop lights to about 82% (77 to 82% with the harvest robots kept on) and two down to about 47% (E-561, D-201)'; a['now']=one(a['now'],old,new)
b['numbers']=['3.06 km','82%','47%','77 to 82%']; b['number_sources']=[{'num':'3.06 km','file':'E091/DR-31.md'}]+[{'num':n,'file':'evidence/E561/power_E561.json'} for n in ('82%','47%','77 to 82%')]; b['experiments'].append('E-561'); b['decisions'].append('DR-240')
of='Every load counted (E-539): one unit out, crop light 82.7 to 83.4% with robots stopped, 79.5 to 82.3% with robots on (reserve about 662 days); two out 47.4 to 48.1%; one left 12.2 to 12.9%, where the 2.0 t reserve lasts about 155 days'; nf='Every load and the heat in the room cables counted (E-561): one unit out, crop light 80.8 to 82.6% with robots stopped, 77.6 to 81.5% with robots on (reserve about 606 days); two out 45.6 to 47.4%; one left 10.3 to 12.1%, where the 2.0 t reserve lasts about 152 days'
b['failure_case']=one(b['failure_case'],of,nf); om='Maturity 1 since 2026-12-30: the light figures are now those of E-539, one desk look that counts every power load. Its sum is that of E-216 (maturity 3), which it reproduced first.'; nm='Maturity 1 since 2026-12-30: the light figures are now those of E-561, one desk look that adds the heat in the room cables to the loads of E-539. Its sum is that of E-216 (maturity 3), which E-539 reproduced first.'; b['maturity_basis']=one(b['maturity_basis'],om,nm)
op='Corrected three times. E-212 took old figures from a superseded table; E-216 fixed that for the bigger crop plan. E-539 then counted every power load, some of which had been in no total: about 83% with one reactor out and about 48% with two.'; np_='Corrected four times. E-212 took old figures from a superseded table; E-216 fixed that for the bigger crop plan. E-539 then counted every power load, and E-561 the heat in the cables of the growth rooms, which had been in no total: about 82% with one reactor out and about 47% with two.'; b['plain']=one(b['plain'],op,np_); b['correction']={'old':old,'new':new}
def f(x):
    x=one(x,of,nf); x=one(x,om,nm); x=one(x,op,np_); return one(x,'<a class="chip" href="library.html?q=E-539">E-539</a>','<a class="chip" href="library.html?q=E-539">E-539</a><a class="chip" href="library.html?q=E-561">E-561</a>').replace('<a class="chip" href="library.html?q=DR-227">DR-227</a>','<a class="chip" href="library.html?q=DR-227">DR-227</a><a class="chip" href="library.html?q=DR-240">DR-240</a>')
art('PC-02',f)
# PC-12
a,b=B['PC-12']; ow='saving about 10.7 tonnes of water a day (D-402; E-539)'; nw='saving about 10.9 tonnes of water a day (D-402; E-561)'; a['now']=one(a['now'],ow,nw); b['numbers']=['10.9']; b['number_sources']=[{'num':'10.9','file':'evidence/E561/power_E561.json'}]; b['experiments'].append('E-561')
art('PC-12',lambda x: one(one(x,ow,f'<s>{ow}</s>{SUP} {nw}'),'<a class="chip" href="library.html?q=E-539">E-539</a>','<a class="chip" href="library.html?q=E-539">E-539</a><a class="chip" href="library.html?q=E-561">E-561</a>'))
open('site/claims.html','w',encoding='utf-8').write(t); json.dump(d,open('site/assets/data/claims_dashboard.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
p='tools/claims_vs_drawings.json'; c=json.load(open(p,encoding='utf-8')); raw=open(p,encoding='utf-8').read(); q=[x for x in c['claims']['PC-02']]; c['claims']['PC-02']=[['D-201','Stand-off, base to each unit (km) 3.06'],['D-201','Crop light, one unit out (%) 77.6 to 81.5'],['D-201','Crop light, two units out (%) 45.6 to 47.4'],['D-201','crop lights dim to about 77 to 82%']]; c['claims']['PC-12'][1][1]='Water an evaporative cooler would use (t/d) 10.9'
n=c['number_notes']['PC-02']; n.pop('83%',None); n['82%']='robots stopped: 80.8 to 82.6% in load-shed plan v10 (E-561); D-201 prints the case with the robots on'; json.dump(c,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
ou='Utility service about 431 kW on a 40 C day, with every load of the food system, chillers and fans (E-539)'; nu=f'<s>{ou}</s>{SUP} Utility service about 437 kW on a 40 C day, with the heat in the room cables counted too (E-561)'
for g in ('site/earth.html','site/drawings.html'):
    s=open(g,encoding='utf-8').read(); assert s.count(ou)==1,g; s=s.replace(ou,nu)
    if g.endswith('earth.html'): s=one(s,ow,f'<s>{ow}</s>{SUP} {nw}')
    open(g,'w',encoding='utf-8').write(s)
for g in glob.glob('site/*.html'):   # the date in the footers
    s=open(g,encoding='utf-8').read(); u=s.replace('Drawings Rev GS (77 sheets), 2026-12-31.','Drawings Rev GS (77 sheets), 2027-01-01.')
    if u!=s: open(g,'w',encoding='utf-8').write(u)
c=json.load(open('site/assets/data/catalog.json',encoding='utf-8')); r=next(x for x in c['OpenItems']['rows'] if x[0]=='OI-643'); r[1]=one(r[1],', the same extra heat in the Earth twin\'s cooling (about 1%)',''); json.dump(c,open('site/assets/data/catalog.json','w',encoding='utf-8'),indent=1,ensure_ascii=False); print('ok')
