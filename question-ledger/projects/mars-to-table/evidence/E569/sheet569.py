"""E-569: numbers and lines for sheet D-430, from the results. AI safety gate not yet passed; human review required (DR-25)."""
import json,collections
B=("short woman","tall man"); O=json.load(open("low_old.json")); L=json.load(open("list_after.json")); N={}; bad=[]
aft={}; bef={}
for g in("G1","G2","G3","G4"): aft.update(json.load(open(f"low_after_{g}.json"))); bef.update(json.load(open(f"low_before_{g}.json")))
old={g:[t[0] for t in O[g] if not t[0].startswith("PLANTED")] for g in O}; ok=lambda r:all(r[b] for b in B)
cnt=lambda R:[sum(ok(R[g][k]) for k in old[g]) for g in old]; tot=[len(old[g]) for g in old]; nb,na=cnt(bef),cnt(aft)
up=json.load(open("up.json")); new={g:{k:v for k,v in {**{k:v for k,v in aft[g].items() if k not in old[g]},**up[g]}.items() if not k.startswith("PLANTED")} for g in old}; fails=[(g,k) for g in new for k,v in new[g].items() if not ok(v)]
pl=[(g,k) for R in(aft,up) for g in R for k,v in R[g].items() if k.startswith("PLANTED") and any(v[b] for b in B)]
by=collections.OrderedDict()
for g in old:
    for k in old[g]:
        c=k.split(" #")[0]; a=by.setdefault(c,[0,0,0]); a[0]+=1; a[1]+=ok(bef[g][k]); a[2]+=ok(aft[g][k])
way=lambda k:"/".join(dict.fromkeys({"sitting on the drip pan":"sitting on the pan","kneeling on the drip pan":"kneeling on the pan","two treads":"step, 0.6","four treads":"step, 1.2","lying at a lifted lane plate":"lying, lane plate lifted","lying at a lifted lane plate, shoulder through":"lying, lane plate lifted","on a 0.3 m tread":"standing on a tread"}.get(v["way"],v["way"]) for v in(new["G1"][k][b] for b in B) if v))
R=[[1,"UF-Gn","Way under the floor: cover, stair, lane","0.66 x 0.94; 1.92 high","by hand, both sides"],
[2,"RP-Gn, HW-Gn-01 to -03, TK-HL-Gn","Two warm panels, their pipes and tank","11.0 x 0.72; 42.2 mm; 13 L","nothing in daily use"],
[3,"TK-DB-Gn-A, -B","Take the water of a cooling loop before it freezes","159 or 246 L each",way("TK-DB-Gn-A")],
[4,"TK-CW-Gn-A, -B; PSV-Gn-306, -316; TK-CT-Gn","Room for water to swell; relief; catch tank","12 L each; 19 L",way("TK-CW-Gn-A")],
[5,"V-CO2, XV-CO2, FCV-Gn-106, RO-CO2, CV-CO2","Carbon dioxide: shut, dose, cap the flow","a row 0.6 long",way("XV-CO2-Gn")],
[6,"TCV-Gn-321","Emergency cooling, opens without current","on CW-Gn-14",way("TCV-Gn-321")],
[7,"FPV-CW-Gn-A1, -B1","Empty the loops at 2 degC","25 mm",way("FPV-CW-Gn-A1")],
[8,"VO-DB-Gn-A, -B","Nitrogen of the emptying leaves here","2 m from the lane","none needed"],
[9,"TS-, FS-Gn-308, -318, -307, -317","Loop too hot, loop stands still","on the pipes",way("TS-Gn-308")],
[10,"FPV-NS-Gn","Plant food pipe runs empty in a freeze","to TK-NS-Gn",way("FPV-NS-Gn")],
[11,"FPV-CD-Gn, VB-CD-Gn","The same for condensate; lets air in","to TK-CD-Gn",way("FPV-CD-Gn")],
[12,"CMB-Gn","Burner box, outside, against the shell","0.9 x 1.0 x 0.9","from outside"],
["","CYL-N2, PCV-CW, FPV-CW-2","Nitrogen that pushes, both sides of the cooler","2.6 L, 10 MPa",way("CYL-N2-Gn-A")],
["","HS-Gn-353; HS-Gn-361","Pull: heater gas off. Push: air stops","1.08 and 1.10 up, at the hatch",way("HS-Gn-353")],
["","KIT-CO2-Gn","Takes CO2 out of the air of a shut room","7.7 kg, beside the breathing sets",way("KIT-CO2-Gn")],
["","AT-Gn-109, TSH-Gn-134","Smoke in the air back; room too hot","at the cooler, 2.28 up",way("AT-Gn-109")],
["","AT-Gn-144, -154; AT-Gn-362","Third O2 and CO2 head; smoke under the racks","1.5 up; under a lane",way("AT-Gn-144")+"; "+way("AT-Gn-362")],
["","FS-WM-Gn, FL-WM-Gn","Mist: flow alarm and limiter","2.83 up, over the way in",way("FS-WM-Gn")],
["","HV-PSV-Gn-02, -03","Shut a relief valve for repair; sealed open","4.8 up",way("HV-PSV-Gn-02")],
["","HX-Gn-E, BDD-Gn-A/B; HTT-Gn, TSL-Gn-340","Inside the cooler's case; on the pipes under their foam","0.43 of 0.50 deep","not worked out"]]
res=[["Machines, pipes, valves, sensors of the sheets not in the 3D model","124 of 238",f"{len(L['missing'])}"],["Of these, for safety and for a room without power","55",f"{len(L['group1_left'])}"],["Old things under the floor that a short woman and a tall man reach",f"{min(nb)} of {max(tot)}",f"{min(na)} of {max(tot)}"],["New things reached by both, four rooms","",f"{sum(len(v) for v in new.values())-len(fails)} of {sum(len(v) for v in new.values())}"],["New things nearer than 10 mm to something","","none"],["Water left in the panels, 3,877 L needed","4,047 L","3,958 L"],["Escape light in the lanes, least, 1.1 lux needed","none",f"{min(json.load(open('light_mars.json'))['B'+k]['least'] for k in '1234'):.0f} lux"],["New weight, four rooms, Moon; Mars (t)","","{} to {}; {} to {}".format(*json.load(open("mass_HA.json"))["add_t"]["moon"],*json.load(open("mass_HA.json"))["add_t"]["mars"])]]
json.dump(dict(list=R,result=res,old_before=nb,old_after=na,old_total=tot,old_by_kind=by,new_fails=fails,planted_reached=pl,new_total=sum(len(v) for v in new.values())),open("sheet_E569.json","w"),indent=1); print("before",nb,"after",na,"of",tot,"new fails",fails,"planted reached",pl); [print(r) for r in res]; print(json.dumps(by))
