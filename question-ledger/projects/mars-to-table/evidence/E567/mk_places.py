"""E-567: what stands where and where each cable ends [CL], in the room's frame (across, up, along; m). One row a cable. end: the plug; way: the side the cable comes from; body: centre and size of a sensor or a plug strip that the model does not show yet. AI safety gate not yet passed; human review required (DR-25)."""
import json
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); n=lambda v:tuple(-q for q in v); P={}
def put(id,kind,tray,end,way,body=None,size=None,kW=None,group=None,on=None,inside=None,touch=None): assert id not in P,id; P[id]=dict(kind=kind,tray=tray,end=list(end),way=list(way),body=body and list(body),size=size and list(size),kW=kW,group=group,on=on,inside=inside,touch=touch or [])
S=(.09,.09,.06)   # a detector case, deep towards the room last
# ---- power, 120 V dc. Tops of the machines along the right wall
put("INV-GAL-C1","dc","link",(3.03,1.76,-6.70),Y,kW=14.2,on="INV-GAL-C1"); put("E-GAL-C1","feed","R",(2.86,1.85,4.69),Y,kW=13.5,on="PNL-GAL-C1",group="3")
put("CS-C1","dc","R",(2.80,2.0,-.20),Y,kW=1.725,on="CS-C1"); put("ML-C1","dc","R",(2.12,1.79,-1.36),Y,kW=.46,on="ML-C1"); put("FN-C1-03","dc","R",(2.20,1.79,-1.36),Y,kW=.05,on="ML-C1",inside="ML-C1")
put("FCU-C1","dc","R",(1.77,3.60,-2.10),X,kW=1.0,on="FCU-C1"); P["FCU-C1"].update(start=[2.50,2.80,-2.02],plug=[2.47,2.72,-2.02]); put("DC-C1","dc","R",(2.58,2.5,-1.76),Y,kW=.80,on="DC-C1"); put("RS-C1","dc","R",(2.70,1.89,-2.95),Y,kW=.15,on="RS-C1"); put("TH-C1","dc","R",(2.84,2.3,-3.88),Y,kW=.90,on="TH-C1"); put("FN-C1-05","dc","R",(2.84,2.3,-3.96),Y,kW=.10,on="TH-C1",inside="TH-C1")   # too high for hands: its plug sits on the channel of the dryer, from there the cable stays
put("TOX-C1","dc","L",(-2.55,1.50,-.10),X,kW=2.1,on="TOX-C1"); put("BR-C1","dc","L",(-1.7675,2.60,1.36),X,body=(-1.785,2.60,1.36),size=(.03,.07,.06),kW=.10,on="EN-C1-03"); P["BR-C1"]["lead"]=[[-1.785,2.64,1.36],[-1.785,2.765,1.36],[-1.83,2.775,1.36],[-2.42,2.775,1.40],[-2.46,2.84,1.47],[-2.50,2.86,1.48]]; put("PR-C1","dc","L",(-.729,.80,.66),X,kW=1.5,on="PR-C1"); put("P-BR-C1","dc","L",(-.735,.20,.68),X,kW=.05,on="P-BR-C1"); put("P-PR-C1","dc","L",(-.76,.17,-.08),X,kW=.05,on="P-PR-C1"); put("P-RN-C1","dc","L",(-1.41,1.26,-.40),Y,kW=.05,on="P-RN-C1"); put("NIT-C1","dc","L",(-1.13,1.46,1.69),Y,kW=.03,on="NIT-C1"); put("TK-RN-C1","dc","L",(-2.26,1.02,-.195),Y,kW=.03,on="TK-RN-C1")
put("MUSH-C1","dc","L",(-1.20,2.5,3.20),Y,kW=.36,on="MUSH-C1"); put("RR-C1","dc","W",(-2.60,1.70,-4.80),Y,kW=.80,on="RR-C1"); put("FN-C1-02","both","L",(-2.68,1.795,.69),Y,kW=.92,on="FN-C1-02")
put("FN-C1-04","dc","U",(1.30,-.45,-6.00),Z,kW=.05,on="CEL-C1"); put("P-WW-C1","dc","U",(.40,-.172,.785),n(X),body=(.43,-.1225,.785),size=(.06,.123,.06),kW=.05,on="CEL-C1"); P["P-WW-C1"]["touch"]=["SHL-C1"]; P["P-WW-C1"]["lead"]=[[.475,-.091,.785],[1.42,-.091,.785],[1.42,-.49,.76]]
# ---- lights: mk_lamps.py; the plug sits on top of a bar's end
LM=json.load(open("lamps_E567.json")); AT={1:("R",1),2:("R",1),3:("R",1),4:("R",1),5:("R",1),6:("R",1),7:("W",0),8:("L",1),9:("R",0),10:("R",None),17:("R",0),18:("L",0),19:("R",0),20:("R",0),21:("L",1)}   # the six old bars hang on one small channel along their rods
for k,l in LM.items():
    m=int(k[-2:]); a,b=l["from"],l["to"]
    if 10<m<17: put(k,"light","U",(-.24,-.160,(a[2]+b[2])/2+.1),X,kW=l["W"]/1000,on="CEL-C1",group=l["circuit"]); continue
    t,e=AT[m]
    if e is None: put(k,"light",t,(2.58,2.10,2.60),n(X),kW=l["W"]/1000,on="HD-C1",group=l["circuit"]); continue
    q=list(b if e else a); ax=0 if abs(a[0]-b[0])>abs(a[2]-b[2]) else 2; q[ax]+=(-.05 if e else .05); q[1]+=.0375; q[1]=2.267 if m in(18,19) else q[1]; put(k,"light",t,q,Y,kW=l["W"]/1000,on="lamp",group=l["circuit"])
    if m==8: P[k]["end"]=[-2.2175,2.9175,.43]; P[k]["way"]=[1,0,0]
    if m==18: P[k]["end"]=[-1.65,2.267,5.48]; P[k]["lead"]=[[-1.65,2.260,5.495],[-1.65,2.260,5.76]]   # its plug on an arm of the lamp, where a hand gets to it
    if m==19: P[k]["end"]=[1.00,2.267,6.10]; P[k]["lead"]=[[1.015,2.260,6.10],[1.22,2.260,6.10]]
# ---- kitchen, 230/400 V ac: sockets in a closed channel in the cupboards under the cooking line, right behind the doors
for id,z,kw,ph in(("VP-C1",4.42,.55,1),("PC-C1-2",4.02,2.0,1),("PC-C1-1",3.62,2.0,1),("HOB-C1",3.14,7.0,3),("CO-C1",2.42,5.7,3),("HW-C1",2.02,2.8,1),("DH-C1",1.66,.6,1),("MX-C1",1.00,.96,1),("PL-C1",.46,.55,1)): put(id,"ac","K",(2.905,.79,z),n(X),body=(2.92,.79,z),size=(.03,.07,.09),kW=kw,group=str(ph),on="WT-C1")
put("DW-C1","ac","UK",(.90,.55,1.25),Z,kW=3.8,on="DW-C1",group="1"); put("BL-C1","ac","UK",(.42,.80,1.92),n(Y),body=(.42,.83,1.92),size=(.10,.06,.08),kW=.55,group="1",on="WT-C1"); put("WT-C1","ac","UK",(.42,.80,2.04),n(Y),body=(.42,.83,2.04),size=(.10,.06,.08),kW=.01,group="1",on="WT-C1")
# ---- sensors. The digester's box: cables go in by five glands at (-1.80, 2.35), the sensors sit on the gas lines
for k,(id,y,t) in enumerate((("AT-C1-402",2.30,"L"),("AT-C1-430",2.14,"L"),("AT-C1-431",1.98,"W"),("AT-C1-412",1.98,"L"),("PT-C1-401",1.82,"L"),("XV-OG-C1",1.64,"L"))):
    b={"AT-C1-412":(-2.085,1.955,.935)}.get(id,(-1.925,y,.905)); put(id,"drive" if id[0]=="X" else "signal",t,(-1.80,2.60-.07*k,1.10),X,body=None if id[0]=="X" else b,size=None if id[0]=="X" else S,inside="EN-C1-03",on="EN-C1-03")
# the burner's box: on its side towards the ash tank; in its exhaust, before the fan's outlet pipe
for k,(id,t) in enumerate((("AT-C1-432","L"),("AT-C1-403","L"),("PDT-C1-408","L"),("TT-C1-405","W"))): put(id,"signal",t,(-2.60-.06*k,1.50,-.13),n(Z),body=(-2.565,1.46,-.02+.11*k),size=(.06,.09,.09),on="TOX-C1"); P[id]["plug"]=[-2.515,1.46,-.02+.11*k]
for id,y,t in(("AT-C1-422",1.79,"L"),("AT-C1-423",1.69,"L")): put(id,"signal",t,(-2.572,y,.415),n(Z),body=(-2.585,y,.455),size=(.05,.09,.07),on="A-EN")
# the room round the digester
put("AT-C1-404","signal","L",(-.78,1.36,-.42),Z,body=(-.78,1.36,-.45),size=(.09,.09,.06),on="wall"); put("AT-C1-421","signal","L",(-.78,1.20,-.42),Z,body=(-.78,1.20,-.45),size=(.09,.09,.06),on="wall"); put("AT-C1-429","signal","W",(-.62,1.25,2.11),n(Z),body=(-.62,1.25,2.14),size=(.09,.09,.06),on="wall")
put("AT-C1-420","signal","L",(-.95,4.20,.45),n(Y),body=(-.95,4.23,.45),size=(.09,.06,.09)); put("AT-C1-428","signal","W",(-1.95,3.80,.45),n(Y),body=(-1.95,3.83,.45),size=(.09,.06,.09))
# the mill's box: plugs on its top
for k,id in enumerate(("AT-C1-418","AT-C1-426","FS-C1-406","TSH-C1-411","DL-C1-02","XV-C1-35")): put(id,"signal" if id[0] in"AFT" else "drive","R",(2.17,1.823,-.90+.065*k),X,on="ML-C1",inside="ML-C1",body=(2.15,1.814,-.90+.065*k),size=(.04,.048,.060))
put("EIV-C1-01","drive","R",(2.25,1.92,-1.018),Z,on="VLV-C1"); put("XV-IN-C1","drive","R",(2.4983,2.012,-1.36),Y,on="VLV-C1"); put("ESS-C1-01","drive","R",(2.60,2.15,-.66),Y,on="ESS-C1-01")
# thresher, dryer, root store: plugs on top, the sensors are the machines' own
for id,z in(("FS-C1-434",-3.62),("TSH-C1-435",-3.54),("ZS-C1-436",-3.46),("HS-C1-437",-3.38)): put(id,"signal","R",(2.84,2.3,z),Y,on="TH-C1",inside="TH-C1")
put("TSH-C1-438","signal","R",(2.70,2.5,-1.86),Y,on="DC-C1",inside="DC-C1")
for id,x,z in(("TSL-C1-439",2.76,-2.95),("TT-C1-440",2.64,-3.04),("TT-C1-441",2.70,-3.04),("TSH-C1-442",2.76,-3.04),("TT-C1-443",2.67,-3.12),("TT-C1-444",2.73,-3.12)): put(id,"signal","R",(x,1.89,z),Y,on="RS-C1",inside="RS-C1")
# kitchen hood, dampers and valves at the door, hand switch, pressure
put("TSH-C1-410","signal","R",(2.55,2.16,2.30),n(X),body=(2.565,2.16,2.30),size=(.03,.06,.06),on="HD-C1"); put("DMP-C1-02","drive","R",(2.825,2.32,3.215),n(X),on="DMP-C1-02")
put("XV-C1-31","drive","L",(-.683,1.88,-8.053),Y,on="XV"); put("DMP-C1-03","drive","L",(-.683,1.88,-7.908),Y,on="XV"); put("XV-C1-32","drive","R",(.887,2.03,-7.937),n(X),on="XV"); put("DMP-C1-05","drive","R",(.887,2.03,-7.792),n(X),on="XV"); put("XV-C1-33","drive","L",(-1.03,1.16,-8.05),n(Y),on="XV"); put("DMP-C1-01","drive","L",(-.948,1.355,-7.905),X,on="XV"); put("XV-W-C1","drive","L",(-1.76,1.60,-7.56),X,on="VLV-C1")
put("XV-BL-C1","drive","L",(-1.7033,1.813,.85),Y,on="VLV-C1"); put("XV-C1-424","drive","L",(-2.595,1.93,.45),Y,on="VLV-C1")
put("HS-C1-361","signal","L",(-.66,1.36,-7.08),Y,body=(-.67,1.30,-7.08),size=(.06,.12,.09),on="PNL-C1"); put("PT-C1-409","signal","R",(2.275,1.66,-7.18),Y,body=(2.265,1.60,-7.18),size=(.07,.12,.09),on="PNL-C1")
put("AT-C1-425","signal","L",(-1.05,1.68,4.35),Y,body=(-1.05,1.60,4.35),size=(.09,.12,.06),on="MUSH-C1"); put("AT-C1-427","signal","W",(-1.60,1.68,4.35),Y,body=(-1.60,1.60,4.35),size=(.09,.12,.06),on="MUSH-C1")
# smoke
put("AT-C1-407","signal","R",(1.10,3.30,-1.05),Y,body=(1.10,3.27,-1.05),size=(.10,.05,.10)); put("AT-C1-415","signal","R",(.75,3.80,-5.40),Y,body=(.75,3.77,-5.40),size=(.10,.05,.10)); put("AT-C1-416","signal","L",(.20,3.75,-.90),Y,body=(.20,3.72,-.90),size=(.10,.05,.10)); put("AT-C1-417","signal","W",(-1.20,3.75,4.60),Y,body=(-1.20,3.72,4.60),size=(.10,.05,.10))
put("AT-C1-433","signal","R",(.27,-.155,5.05),Z,on="CEL-C1"); put("AT-C1-434","signal","L",(.27,-.155,-.45),Z,on="CEL-C1"); put("AT-C1-435","signal","U",(.27,-.155,-5.45),Z,on="CEL-C1")   # the three that hang in the model already
put("DMP-C1-06","drive","U",(1.17,-.18,-6.10),n(X),on="CEL-C1"); put("DMP-C1-07","drive","U",(.40,-.172,6.10),n(X),body=(.43,-.1225,6.10),size=(.06,.123,.06),on="CEL-C1"); P["DMP-C1-07"]["touch"]=["SHL-C1"]; P["DMP-C1-07"]["lead"]=[[.475,-.091,6.10],[1.10,-.091,6.10],[1.10,-.18,6.10],[1.17,-.18,6.10]]; put("MAG-C1-01","drive","U",(.65,1.00,-5.545),n(Z),on="CEL-C1")
if __name__=="__main__": json.dump(P,open("places_E567.json","w"),indent=0); print(len(P),{k:sum(p["kind"]==k for p in P.values()) for k in("dc","both","ac","light","signal","drive")})
