"""E-568 (A2): the new layout of the cables of a growth room: the old one (src_before/cables.json, as released with Rev GY) with two cables and the alarm's cable laid anew, a channel for each fan cable, and the kinds and allowed touches of E-561/E-563. python3 mk_layout568.py   AI safety gate not yet passed; human review required (DR-25)."""
import json
S=json.load(open("src_before/cables.json")); G=json.load(open("/home/claude/e563w/layout_GU.json")); R=["tray","power","signal","hold","panel"]
B=[dict(id=g["id"],c=[x/1000 for x in s[0]],h=[x/1000 for x in s[1]],ax=g["ax"],role=R[s[3]],touch=g.get("touch",[])) for s,g in zip(S["boxes"],G["boxes"])]; M={t["id"]:t for t in G["tubes"]}; Y=2.19
T=[]
for i,t in enumerate(S["tubes"]):
    m=M[t[0]]; d=dict(id=t[0],n=i,role=R[t[3]],r=t[2]/1000,P=[[x/1000 for x in p] for p in t[1]],end_r=m.get("end_r",.15),touch=m.get("touch",[]))
    if len(t)>4: d["only"]=t[4]
    T.append(d)
D={t["id"]:t for t in T}; import copy; OLD=copy.deepcopy(T)
for s,n in((1,"right"),(-1,"left")):
    D[f"end lamps {n}"]["P"]=[[3.48*s,1.94,6.90],[3.48*s,Y,6.90],[3.48*s,Y,6.99],[2.645*s,Y,6.99]]; D[f"end lamps {n}"]["moved"]="E-568"
    D[f"end lamps {n}, top"]["P"]=[[2.645*s,2.18,7.0],[2.645*s,1.16,7.0]]; D[f"end lamps {n}, top"]["moved"]="E-568"; D[f"end lamps {n}, top"]["id"]=f"end lamps {n}, from the top plug to the lower one"
a=D["gas detector of the outside heater"]; a["P"]=[[3.48,1.962,6.87],[3.48,2.35,6.87],[3.48,2.35,6.955],[1.30,2.35,6.955],[1.30,1.56,6.955],[1.30,1.56,7.06],[1.30,1.53,7.06]]; a["moved"]="E-568"; a["end_r"]=.03
a=D["plant food pump A"]; assert a["P"][0][2]==.51; a["P"][0][2]=a["P"][1][2]=.57; a["moved"]="E-568"   # it came down through the hanger of its tray; the old test left out the first 0.25 m
T.append(dict(id="heater gas, methane head at the ceiling",n=len(T),role="signal",r=.006,P=[[-.75,4.34,.30],[-.75,4.60,.30],[-.935,4.60,.30]],end_r=.15,touch=[],moved="E-568"))   # A5: AT-Gn-352 has two heads
D["gas detector of the outside heater"]["id"]="heater gas, carbon monoxide head at the cooler"
for f,s,r in(("fan A and heater",1,.018),("fan B",-1,.016)):   # a channel 50 x 25 x 2 mm: under the cable from the tray, down behind it, and a foot to the front edge of the cooler
    z=6.84+r+.001; y=4.34-r-.001; x=.75*s; q=lambda c,h:B.append(dict(id=f"channel {f}",c=c,h=h,ax=None,role="hold",touch=["CBT-Gn","HX-Gn"]))
    q([x,y,6.69],[.025,.001,.172]); q([x,(y+1.965)/2,z],[.025,(y-1.965)/2,.001])
    for e in(-1,1): q([x+e*.024,(y+1.965)/2,z-.0125],[.001,(y-1.965)/2-.03,.0125])
    q([x,1.966,(z+7.0245)/2],[.025,.001,(7.0245-z)/2])
import sys
if "before" in sys.argv: json.dump(dict(boxes=B[:len(S["boxes"])],tubes=OLD),open("layout_before.json","w")); sys.exit()
json.dump(dict(_about="E-568, sheet D-424: trays, cables and holds of a growth room, in m. AI safety gate not yet passed; human review required (DR-25).",boxes=B,tubes=T),open("layout568.json","w")); print(len(B),len(T))
