"""E-483 (amendment A1): trip set points against the E-192 rule. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
# half-loop flow: capacity left when flow falls to f (water rise 6 K at full flow, supply 8 degC, room 23 degC, D-321; film exponent 0.3 [CL])
cap=lambda f:(15-3/f)/12*f**.3
f=1.0
while cap(f)>1/1.2: f-=.0005
FL=round(100*f,1)                                    # flow, % of set, where the coil no longer covers the duty the exchanger margin covers
# spine O2: rooms run at most 0.5 point above the spine (34.7 against 34.2: DR-75, E-192); room limit 36
SP_N=34.2; SP_L=36-(34.7-SP_N)
# coolant outlet: 8 degC in normal running; the room settles at Tc + 15/1.2; SF-03 trips the room at 26.5
TC_L=26.5-15/1.2
R=[ # id, signal, unit, sense(+high/-low), normal, error, alarm, trip, limit, basis, hold
("SF-05","half-loop flow, FS-Gn-307 and -317","% of set flow",-1,100,5,90,80,FL,"coil still covers its duty (D-321 figures) [CL]",""),
("SF-06","digester gas pressure, PT-C1-401","kPa gauge",1,.3,.2,1.5,3.0,5.0,"relief PSV-C1-01 opens at 5 (D-501)",""),
("SF-07 CO","thermal step enclosure and exhaust, AT-C1-403, -422","ppm CO",1,15,5,25,50,100,"24 h crew limit, NASA SMAC (SRC-307)","normal level from the maker"),
("SF-07 SO2","thermal step exhaust, AT-C1-423","ppm SO2",1,.5,.2,1.0,1.5,2.0,"NIOSH REL (SRC-361); no SMAC exists","normal level from the maker"),
("SF-16","commons room CO, AT-C1-404","ppm CO",1,5,2,12,50,55,"alarm under the 15 ppm 180 d limit; leave C1 under the 55 ppm 7 d limit, SMAC (SRC-307)",""),
("SF-19","oxygen in digester gas, AT-C1-430, -431","% O2",1,.5,.5,2.0,5.0,11.1,"methane needs at least 11.1% O2 to burn, in nitrogen; more in CO2 (SRC-362)","methane and H2S trip"),
("SF-26","both coolant outlets hot, TS-Gn-308 and -318","degC",1,8,.5,10.5,13.0,TC_L,"above it the room heads for its 26.5 degC trip (D-321 figures) [CL]",""),
("SF-27 flow","emergency loop standby flow, FS-EM-501","% of standby flow",-1,100,5,75,None,None,"alarm only [CL]",""),
("SF-27 level","emergency loop tank, LS-EM-504","% of normal fill",-1,100,5,80,None,None,"alarm only [CL]",""),
("SF-28","enclosure below room, PDT-C1-408","Pa below room",-1,30,5,20,10,2.5,"air still flows inward [CL]",""),
("SF-34 CO","heater gas in the room, AT-Gn-352","ppm CO",1,5,2,12,None,15,"alarm only; 180 d limit, SMAC (SRC-307)",""),
("SF-34 CH4","heater gas in the room, AT-Gn-352","% of lower flammable limit",1,0,3,10,None,100,"alarm only; same level as SF-43 (D-611)",""),
("SF-37","heater airflow, FS-Gn-135","% of low-speed flow",-1,100,10,None,50,30,"heater never on in still air [CL]","element temperature, TSH-Gn-136"),
("SF-38","mill extraction, FS-C1-406","m3/h",-1,60,3,54,48,42,"80% of design; air speed must still lift flour [CL]","bearing temperature, TSH-C1-411"),
("SF-39","off-gas line, AT-C1-412","% O2",1,.5,.5,2.0,5.0,11.1,"as SF-19","what the analyzer reads"),
("SF-41","battery cell temperature","degC",1,45,1,50,55,60,"top working temperature of an LFP cell (SRC-363); cells held to 45 (E-348)",""),
("SF-44","spine O2, two of AT-SP-155 to -158","% O2",1,SP_N,.1,34.5,35.0,SP_L,"keeps every room under 36% (DR-26, DR-75)",""),
("SF-12","room temperature low, TT-Gn-104","degC",-1,19,.5,18.5,16.0,15.0,"warm crops 15 (D-340); crew 18 is held by the alarm","")]
def ok(s,n,e,a,t,l):
    r=[]; m=lambda x:round(s*x,6)
    if a is not None: r.append(m(a)>=m(n)+e-1e-9)
    if a is not None and t is not None: r.append(m(t)>=m(a)+e-1e-9)
    if t is not None: r.append(m(t)>=m(n)+e-1e-9)
    if l is not None: r.append(m(t if t is not None else a)+e<=m(l)+1e-9)
    return all(r)
out={"derived":{"half_loop_flow_limit_pct":FL,"coolant_outlet_limit_C":TC_L,"spine_O2_limit_pct":SP_L}}
out["rows"]=[dict(zip("id signal unit sense normal error alarm trip limit basis hold".split(),r),T1=ok(*r[3:9])) for r in R]
ctl={"O2 high":ok(1,34.7,.1,34.8,35.0,36),"CO2 room, mmHg":ok(1,.64,.05,2.0,2.5,3),"room hot":ok(1,24,.5,24.5,26.5,27),"heater as printed must fail":not ok(-1,19,.5,18.5,15.0,18)}
dec={"battery 60 fails":not ok(1,45,1,50,60,60),"digester 11 fails":not ok(1,.5,.5,2,11,11.1),"spine 35.9 fails":not ok(1,SP_N,.1,34.5,35.9,SP_L)}
want=set("SF-05 SF-06 SF-07 SF-16 SF-19 SF-26 SF-27 SF-28 SF-34 SF-37 SF-38 SF-39 SF-41 SF-44".split())
out.update(control=ctl,decoys=dec,T1=all(r["T1"] for r in out["rows"]),T1_fails=[r["id"] for r in out["rows"] if not r["T1"]],T4=want<={r["id"].split()[0] for r in out["rows"]},held=[(r["id"],r["hold"]) for r in out["rows"] if r["hold"]],full=len({r["id"].split()[0] for r in out["rows"]}&want)-len({r["id"].split()[0] for r in out["rows"] if r["hold"]}&want))
json.dump(out,open("results_E483.json","w"),indent=1); print(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=1))
