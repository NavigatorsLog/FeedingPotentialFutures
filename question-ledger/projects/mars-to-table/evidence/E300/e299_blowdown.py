"""E-299 blowdown instrument (frozen). Choked flow from a volume through a hole; isothermal and adiabatic closed forms plus numeric check."""
import math,json
g,R,T0=1.4,287.0,295.0
P0=56.5e3; PAMB=0.6e3
K=(2/(g+1))**((g+1)/(2*(g-1))); c0=math.sqrt(g*R*T0)
mmHg=133.322
def p_alt(h):  # US Standard Atmosphere troposphere, Pa
    return 101325*(1-2.25577e-5*h)**5.25588
def floor_P(pio2_mmHg,f): return (pio2_mmHg/f+47)*mmHg
AIR=0.2095
F={"F1_127mmHg":127.0,
   "F2_10000ft_post_hoc":(p_alt(3048)/mmHg-47)*AIR,
   "F3_14000ft":(p_alt(4267.2)/mmHg-47)*AIR}
def a_rate(Cd,d_mm,V): return Cd*math.pi*(d_mm/2000)**2*K*c0/V
def t_iso(Pf,Cd,d,V): return math.log(P0/Pf)/a_rate(Cd,d,V)/60
def t_adi(Pf,Cd,d,V):
    x=(Pf/P0)**(1/g)      # density ratio at the floor, isentropic
    return (x**(-(g-1)/2)-1)/((g-1)/2)/a_rate(Cd,d,V)/60
def t_num(Pf,Cd,d,V,adi,dt=None):
    a=a_rate(Cd,d,V); x=1.0; t=0.0; dt=dt or 1/(a*20000)
    while True:
        P=P0*(x**g if adi else x)
        if P<=Pf: return t/60
        x-= a*(x**((g+1)/2) if adi else x)*dt; t+=dt
VOL={"module_1000":1000,"system_5000":5000,"spine_78":78}
SHEET={10:{"module_1000":440,"system_5000":2250,"spine_78":34},25:{"module_1000":70,"system_5000":360,"spine_78":5.5},100:{"module_1000":4.5,"system_5000":22,"spine_78":0.35}}
out={"floors_pio2_mmHg":{k:round(v,1) for k,v in F.items()}}
# C1 known answer
mflux_model=K*math.sqrt(g/R); out["C1"]={"model_coeff":mflux_model,"textbook":0.0404,"rel_err":abs(mflux_model-0.0404)/0.0404,"pass":abs(mflux_model-0.0404)/0.0404<0.005}
# C2 numeric vs closed form (one representative cell per case)
Pf=floor_P(127,0.34); c2=[]
for adi in (False,True):
    a=t_adi(Pf,0.6,10,78) if adi else t_iso(Pf,0.6,10,78); n=t_num(Pf,0.6,10,78,adi)
    Pf2=floor_P(F["F3_14000ft"],0.34); a2=t_adi(Pf2,0.6,10,78) if adi else t_iso(Pf2,0.6,10,78); n2=t_num(Pf2,0.6,10,78,adi)
    c2+= [abs(a-n)/a, abs(a2-n2)/a2]
out["C2"]={"max_rel_err":max(c2),"pass":max(c2)<0.01}
# tables
res={}
for fn,pio2 in F.items():
    for f in (0.34,0.36):
        Pf=floor_P(pio2,f); key=f"{fn}@{int(f*100)}%"
        cell={}
        for d in (10,25,100):
            for vn,V in VOL.items():
                iso=[t_iso(Pf,Cd,d,V) for Cd in (0.6,1.0)]; adi=[t_adi(Pf,Cd,d,V) for Cd in (0.6,1.0)]
                cell[f"{d}mm_{vn}"]={"iso_Cd0.6":round(iso[0],2),"iso_Cd1.0":round(iso[1],2),"adi_Cd0.6":round(adi[0],2),"adi_Cd1.0":round(adi[1],2),"shortest":round(min(iso+adi),2),"sheet":SHEET[d][vn]}
        m=cell["10mm_module_1000"]; lo,hi=m["iso_Cd1.0"],m["iso_Cd0.6"]
        r1= hi>=440*0.75 and lo<=440*1.25
        r2={vn:{"shortest_min":cell[f"10mm_{vn}"]["shortest"],"below_24min_route":cell[f"10mm_{vn}"]["shortest"]<24.0,"below_10min_search":cell[f"10mm_{vn}"]["shortest"]<10.0} for vn in VOL}
        res[key]={"floor_kPa":round(Pf/1e3,2),"R1_reproduces_sheet":r1,"R2_design_hole":r2,"cells":cell}
out["results"]=res
# C3: range of floor pressures passing R1 (isothermal, Cd 0.6..1.0, 10 mm module)
a06=a_rate(0.6,10,1000); a10=a_rate(1.0,10,1000)
P_hi=P0*math.exp(-a06*440*0.75*60)  # least drop: Cd0.6, shortest acceptable time... range bounds
cands=[P0*math.exp(-a*t*60) for a in (a06,a10) for t in (440*0.75,440*1.25)]
lo_kPa,hi_kPa=min(cands)/1e3,max(cands)/1e3
out["C3_R1_pass_band"]={"floor_kPa_low":round(lo_kPa,1),"floor_kPa_high":round(hi_kPa,1),
  "pio2_at_34pct_mmHg":[round((lo_kPa*1e3/mmHg-47)*0.34,1),round((hi_kPa*1e3/mmHg-47)*0.34,1)]}
json.dump(out,open("e299_results.json","w"),indent=1)
print(json.dumps({k:v for k,v in out.items() if k!="results"},indent=1))
for k,v in res.items(): print(k,v["floor_kPa"],"R1",v["R1_reproduces_sheet"],{n:(x["shortest_min"],x["below_24min_route"]) for n,x in v["R2_design_hole"].items()})
