"""E-300: restated D-611 cells on the 100 mmHg escape floor (34% O2), using the frozen E-299 instrument."""
import json,math,importlib.util
s=importlib.util.spec_from_file_location("b","e299_blowdown.py")
import sys,io; _o=sys.stdout; sys.stdout=io.StringIO(); b=importlib.util.module_from_spec(s); s.loader.exec_module(b); sys.stdout=_o
Pf=b.floor_P(100.0,0.34); Pal=b.P0-0.5e3
def rnd(x):
    if x<1: return round(x,1)
    if x<10: return round(x,1)
    if x<100: return int(round(x))
    if x<1000: return int(round(x,-1))
    return int(round(x,-1))
out={"floor_inspired_mmHg":100.0,"o2":0.34,"floor_kPa":round(Pf/1e3,2),"alarm_kPa":round(Pal/1e3,2),"alarm_inspired_mmHg":round((Pal/b.mmHg-47)*0.34,1),"cells":{}}
for d in (10,25,100):
    for vn,V in b.VOL.items():
        t=[b.t_iso(Pf,Cd,d,V) for Cd in (0.6,1.0)]+[b.t_adi(Pf,Cd,d,V) for Cd in (0.6,1.0)]
        ta=[b.t_iso(Pal,Cd,d,V) for Cd in (0.6,1.0)]+[b.t_adi(Pal,Cd,d,V) for Cd in (0.6,1.0)]
        out["cells"][f"{d}mm_{vn}"]={"shortest":min(t),"longest":max(t),"text":f"{rnd(min(t)):,} to {rnd(max(t)):,}","alarm_shortest_min":min(ta)}
out["R2"]={vn:out["cells"][f"10mm_{vn}"]["shortest"]>=24.0 for vn in b.VOL}
json.dump(out,open("e300_values.json","w"),indent=1)
for k,v in out["cells"].items(): print(k,v["text"],"alarm",round(v["alarm_shortest_min"],2))
print({k:v for k,v in out.items() if k!="cells"})
