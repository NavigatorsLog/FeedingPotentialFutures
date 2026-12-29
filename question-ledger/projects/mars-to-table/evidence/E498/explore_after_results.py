import run_E498 as r
for site in ('Moon','Mars'):
    for h,t in ((.1,.003),(.1,.0015)):
        S=r.corr(t,h); print(site,h,t,round(S['kg_m2'],1),{c:{k:v for k,v in r.arch_case(S,site,c,r.R+.2+h/2).items()} for c in 'SLCD'})
# shifts at the true load (factor 1) for the ring
r.FS=1.
for site in ('Moon','Mars'):
    for tn,S in (('4.5',r.tring(.0045)),('6.0',r.tring(.006))):
        for c in 'SLC': print(site,tn,c,[ (q['ok'],q.get('MPa'),q.get('shift_mm')) for q in (r.ring_case(S,site,c,0.),r.ring_case(S,site,c,r.PIN))])
