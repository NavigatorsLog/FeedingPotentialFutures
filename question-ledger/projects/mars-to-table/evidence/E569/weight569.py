"""E-569: weight of what was added, from the model's own list. AI safety gate not yet passed; human review required (DR-25)."""
import json,math,re
D=json.load(open('below.json')); C=json.load(open('results_calc_A2.json')); out={}; L=lambda P:sum(math.dist(a,b) for a,b in zip(P[:-1],P[1:])); G=('G1','G2','G3','G4'); P_='warm panels, two sheets of 1 mm aluminium, channels, headers, arms'
for g in G:
    R=D[g]; w={}
    hw=sum(L(t[3]) for t in R['tubes'] if re.match('HW-Gn-0[12]',t[0])); w['heater pipes, 42.2 x 1.65 mm titanium, foam']=hw*(math.pi*.0405*.00165*4510+.25); w[P_]=2*11*.72*2*.001*2700+2*2*11*.35+16*2*.07; w['glycol and water in it']=C['glycol']['litres']*1.04
    o={}
    for t,m,r,P,_ in R['tubes']:
        if re.match('HW-Gn-0[12]',t): continue
        o[t]=o.get(t,0)+L(P)*math.pi*2*r*.001*(4510 if r>.005 else 7900)+(.05*L(P) if t=='HS-Gn-353' else 0)
    w['small pipes and the rope']=sum(o.values()); w['holds']=sum(.05+math.dist(h[0],h[3])*math.pi*.005**2*2700 for h in R['holds'])
    w['small tanks, catch tank, stand, reliefs']=2*3.5+5+8+2*.5; w['legs and cocks of the drain tanks']=2*3+2*.8; w['valves: CO2 row, TCV, two big relief isolations, freeze valves']=5*.7+3.5+2*4.5+8*.5; w['handles, sensors, switches']=3+12*.2; w['way down: deck, two stairs, two covers and frames']=1.10*7.76*6+2*17+2*(.655*.935*7+1.5)+4; w['floor plates and two empty water panels taken out']=-(2*.66*.94*7+2*.56*.86*2*.0008*4510); w['lamps']=4*.8+6*.3
    out[g]={k:round(v,1) for k,v in w.items()}; out[g]['sum']=round(sum(w.values()),1); out[g]['heater pipe m']=round(hw,1)
S=lambda k:sum(out[g][k] for g in G)/1000; mars=S('sum'); gly=S('glycol and water in it'); short=.75*(S(P_)+4*2*11*.72*1.5*1.04/1000); moon=mars-short
r=dict(rooms=out,mars_t=[round(mars,2),round(gly+1.6*(mars-gly),2)],moon_t=[round(moon,2),round(gly+1.6*(moon-gly),2)]); json.dump(r,open('weight569.json','w'),indent=1); print({k:v for k,v in r.items() if k!='rooms'},out['G1'])
