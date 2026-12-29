"""E-517 and E-518 site text and standing checks. Run once from the repository root, after the drawings are installed."""
import json, re, html
SUP='<span class="sup"> (superseded)</span>'; N=('mars','drawings','earth','claims','index','moon'); F={f:open(f'site/{f}.html',encoding='utf-8').read() for f in N}
def rep(old,new,f,n=1): assert F[f].count(old)==n,(f,old[:90],F[f].count(old)); F[f]=F[f].replace(old,new)
def sup(old,new,f): rep(old,f'<s>{old}</s>{SUP} '+new,f)
# numbers that had fallen behind the tables
sup('Each room drops to 6 to 16 kW of heat once lights are shed','Each room drops to 5.5 to 16.7 kW of heat once lights are shed (E-485)','drawings')
sup('G1 and G2 sections 24.9 kW; diode ORs up to 398 A','G1 and G2 sections 24.5 to 24.7 kW; diode ORs up to 418 A','drawings')
# D-404 and D-600
a='<li>No motor. With the power out every hatch still opens, and a spring shuts it</li>'
rep(a,a+'<li>Since Rev GC: the air valve is a thin sleeve that slides over holes, behind wire guards. A plain round disc would be too hard to turn in a bad leak, because the rushing air twists it (E-518)</li><li>A yellow arm on each side shows the valve: flat is shut, pointing at you is open</li>','drawings')
a='<li>Smoke: dampers shut, fans, lights and heaters off (SF-04)</li>'
rep(a,a+'<li>Since Rev GC, corrected: with only the lights off a room still gives 20 to 61 kW of heat, not 20 to 55, so the other loads are shed too (E-517)</li>','drawings')
m=re.search(r'188 holds are numbered across the set \(HOLD 1 to 188\), of which 86 are marked resolved and 102 are still open \(Rev GB',F['drawings']); assert m
F['drawings']=F['drawings'].replace(m.group(0),m.group(0).replace('(Rev GB','(Rev GC adds none; Rev GB'))
# claims: PC-13, wording and numbers in the data file
rep('32 to 43 kW','<s>32 to 43 kW</s> 36 to 63 kW, D-202, E-389','claims')
t=F['claims'].replace('Compared with Rev GB (E-516)','Compared with Rev GC (E-516)'); F['claims']=t
arts={a[4:9]:a for a in re.split(r'(?=id="PC-\d\d")',t)[1:]}; p='site/assets/data/claims_dashboard.json'; D=json.load(open(p,encoding='utf-8'))
import sys; sys.path.insert(0,'tools'); import check_claims as C
for x in D['claims']:
    i=x[1]['id']; x[0]['now']=C.now_text(arts[i])
    if i=='PC-12': x[1]['numbers']=['10.5']
    if i=='PC-13': x[1]['numbers']=['100']
    if i=='PC-10': x[1]['numbers']=['10 minutes','20']+[n for n in ('11.7','23.7','12','24') if re.search(r'(?<![\d.])'+re.escape(n)+r'(?![\d.])',x[0]['now']) and n not in ('12','24')]
D['summary'].update(rev='GC',compared='E-516, E-518: at every release each claim\'s current wording ("now") is compared with the page, and its numbers with the sheet it names (tools/check_claims.py)'); json.dump(D,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
for f in N: open(f'site/{f}.html','w',encoding='utf-8').write(F[f])
# the "text" field is what E-212 first checked; "now" is what the page says today
c=json.load(open('tools/claims_vs_drawings.json',encoding='utf-8')); c['number_notes']={'PC-01':{'9 kg':'on no sheet; from E-088 (said on the page)'},'PC-02':{'84%':'with the harvest robots paused (E-216); D-201 prints only the case with them running'},'PC-17':{'14':'the menu\'s length, from the menu data (E-144); D-510 and D-511 are per sol'}}
json.dump(c,open('tools/claims_vs_drawings.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
