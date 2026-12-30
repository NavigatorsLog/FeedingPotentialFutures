"""E-519 to E-522 site text. Run once from the repository root, after the drawings are installed. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, html
SUP='<span class="sup"> (superseded)</span>'; N=('drawings','claims','safety'); F={f:open(f'site/{f}.html',encoding='utf-8').read() for f in N}
def rep(old,new,f,n=1): assert F[f].count(old)==n,(f,old[:90],F[f].count(old)); F[f]=F[f].replace(old,new)
def sup(old,new,f): rep(old,f'<s>{old}</s>{SUP} '+new,f)
def bullet(sheet,*items):
    t=F['drawings']; m=re.search(rf'<article class="dx[^>]*id="{sheet}".*?</article>',t,re.S); a=m.group(0); i=a.rindex('</ul><p class="still">'); F['drawings']=t.replace(a,a[:i]+''.join(f'<li>{x}</li>' for x in items)+a[i:])
# water reserve: the pages still said 9.4 and 2.3 days (E-520)
sup('reserve 9.4 d if the habitat supply stops','reserve 11.1 d with harvest paused if the habitat supply stops','safety'); sup('reserve 9.4 d at plan, 2.3 d at the bound','reserve 11.1 d with harvest paused, 2.2 d at the bound (D-301, E-487)','safety')
sup('reserve 9.4 d at plan, 2.3 d at the bound','reserve 11.1 d with harvest paused, 2.2 d at the bound (D-301, E-487)','claims')
# oxygen claim (E-522)
A=' Wheat stands measured by NASA and Utah State would make 78 to 129 g of oxygen per m2 a day at our light where we plan 56, so the true figure may be higher (E-522).'
rep('not on by how much.</td></tr>','not on by how much.'+A+'</td></tr>','claims')
F['claims']=F['claims'].replace('Compared with Rev GC (E-516)','Compared with Rev GD (E-516)')
p='site/assets/data/claims_dashboard.json'; D=json.load(open(p,encoding='utf-8'))
for a,b in D['claims']:
    if b['id']=='PC-08': o='reserve 9.4 d at plan, 2.3 d at the bound'; assert b['failure_case'].count(o)==1; b['failure_case']=b['failure_case'].replace(o,f'~~{o}~~ reserve 11.1 d with harvest paused, 2.2 d at the bound (D-301, E-487)')
    if b['id']=='PC-19': assert b['maturity_basis'].endswith('not on by how much.'); b['maturity_basis']+=A; b['sources']=['SRC-38','SRC-399']
D['summary']['rev']='GD'; json.dump(D,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
# sheets
sup('Elevator moves trays 1.80 m between the tier shelf at 2.70 m and the 0.90 m work shelf','Lifts stand in pairs on one mast. A lift moves a tray 1.92 m, from where it waits at 2.82 m, above the robot, to the 0.90 m work height; only one is down at a time (E-519)','drawings')
sup('The gantry robot: 6.60 by 2.71 m of travel, 2.00 m vertical stroke, 25 kg payload, 1.5 kW peak','The gantry robot: 6.45 by 2.73 m of travel, 2.00 m vertical stroke, 25 kg payload, 1.5 kW peak; its wrist turns 180 degrees (E-519)','drawings')
rep('Set by E-166. <s>Room humidity','<s>Set by E-166.</s>'+SUP+' Dampers that follow the oxygen reading, 36 to 180 m3/h (E-522). <s>Room humidity','drawings')
bullet('D-410','Since Rev GD: every tray can leave its rack. The racks used to have posts at the front that no tray could pass; now they stand on posts at the back, like shop shelves, and the stations and lifts have moved to suit (E-519)')
bullet('D-414','Since Rev GD: a section through the racks shows the back posts and the arms the trays sit on (E-519)')
bullet('D-400','Since Rev GD: racks stand on posts at their backs, 1.105 and 3.30 m from the middle of the room (E-519)')
bullet('D-803','Since Rev GD: the racks touch the floor only under their back posts, and the four rooms of racks weigh 0.09 t less (E-519)')
bullet('D-413','Since Rev GD: only one lift comes down at a time, and the robot waits until its switch shows it is up again (E-519)')
bullet('D-310','Since Rev GD: the air a room swaps with the corridor follows its oxygen reading, 36 to 180 m3/h. The old fixed flow was sized on a whole day, but plants make their oxygen only while the lights are on (E-522)')
bullet('D-612','Since Rev GD: the reason rooms stay at 34.7% oxygen or less is corrected; the dampers now follow the reading (E-522)')
bullet('D-320','Since Rev GD: if one coolant loop is lost, the room heater keeps the air dry, and half the lights come back after 15 minutes, once humidity is under 80% (E-521)')
bullet('D-301','Since Rev GD: the days of water in reserve on this sheet are worked out from the room tables, not typed (E-520)')
rep('(Rev GC adds none; Rev GB: HOLD 188','(Rev GC and Rev GD add none; Rev GB: HOLD 188','drawings')
for f in N: open(f'site/{f}.html','w',encoding='utf-8').write(F[f])
