"""E-561, amendment A1: places and trays of every part. AI safety gate not yet passed; human review required (DR-25)."""
import json
P=json.load(open('parts.json')); other=["AT-Gn-140","LT-Gn-207","PT-Gn-209","AT-Gn-141","AT-Gn-152","AT-Gn-415","AT-Gn-416","AT-Gn-417","AT-Gn-418","AT-Gn-420","AT-Gn-421"]
own=[k for k,v in P.items() if v[0]=="D-340" and len(v)==1]
many={"LED-Gn":36,"TEL-Gn":8,"LC-HV-Gn":6,"ZSE-HV-Gn":8,"ES-HV-Gn":4,"ZS-HV-Gn":2}
W="room"; p={}
def s(tray,xyz,*t):
    for k in t: p[k]={"tray":tray,"at":xyz}
# signals and valves: RO, LO overhead right/left; RU, LU under the floor right/left
s("RO",[.95,3.9,-1.0],"AT-Gn-101","AT-Gn-102","MT-Gn-103","TT-Gn-104","PT-Gn-105"); s("LO",[-.95,3.9,1.0],"AT-Gn-112","AT-Gn-113")
s("RO",[.95,3.9,0.2],"AT-Gn-108","AT-Gn-111","TT-Gn-110"); s("LO",[-.95,3.9,-.4],"AT-Gn-143","AT-Gn-153","PT-Gn-114"); s("RU",[3.35,.9,-.1],"AT-Gn-144","AT-Gn-154")
s("RO",[.75,4.6,0.9],"AT-Gn-361"); s("LU",[-2.0,-.25,-3.8],"AT-Gn-362"); s("LO",[-1.1,4.2,3.8],"AT-Gn-363"); s("LO",[-.95,3.9,-1.0],"AT-Gn-364")
s("RO",[.6,1.7,6.85],"VT-Gn-131","TT-Gn-133","AT-Gn-109","FS-Gn-135","TSH-Gn-136","TSH-Gn-134"); s("RO",[1.15,2.0,7.0],"AT-Gn-139","FCV-Gn-106"); s("LO",[-.75,2.9,-6.5],"PDT-Gn-138")
s("RO",[.9,2.3,-8.2],"DMP-Gn-01","XV-Gn-31"); s("LO",[-.9,2.3,-8.2],"DMP-Gn-02","XV-Gn-32"); s("LO",[-1.5,1.3,-7.4],"HS-Gn-361"); s("RO",[1.5,2.6,7.9],"AT-Gn-352")
s("RO",[.72,2.9,-7.4],"XV-WM-Gn","FS-WM-Gn","FL-WM-Gn")
s("RU",[1.5,-1.3,.5],"TS-Gn-308","TT-Gn-303","FT-Gn-302","TT-Gn-301","FS-Gn-307","LS-Gn-305","PDCV-Gn-304","TCV-Gn-107","TCV-Gn-119","TT-Gn-120"); s("LU",[1.0,-1.3,.5],"TS-Gn-318","TT-Gn-313","FT-Gn-312","TT-Gn-311","FS-Gn-317","LS-Gn-315","PDCV-Gn-314","TCV-Gn-117","TCV-Gn-129","TT-Gn-130","TCV-Gn-321")
s("LU",[-.9,-.9,1.4],"LT-Gn-201","AT-Gn-202","AT-Gn-203","AT-Gn-208","LCV-Gn-205","XV-RN-Gn","FT-Gn-206"); s("LU",[-2.1,-.6,.9],"PDT-Gn-341","SOL-Gn-01","TSL-Gn-340"); s("LU",[-.6,-.9,2.7],"LT-Gn-204")
# power: section, kW per room from inputs
q={"FN-Gn-A":["RO","A",[.6,1.6,6.85]],"FN-Gn-B":["LO","B",[-.6,1.6,6.85]],"P-CW-Gn-A":["RU","A",[1.4,-1.25,-.2]],"P-CW-Gn-B":["LU","B",[1.0,-1.25,-.2]],"P-NS-Gn-A":["RU","A",[-.45,-1.25,.75]],"P-NS-Gn-B":["LU","B",[-.85,-1.25,.75]],
 "HTR-Gn":["RO","OR-A",[.3,1.7,7.1]],"HTT-Gn":["LU","OR-B",[-2.5,-.45,0]],"P-CD-Gn":["LU","OR-B",[-.65,-.9,2.75]],"UV-CD-Gn":["LU","OR-B",[-.65,-.9,2.75]],"P-DOS-Gn":["LU","OR-B",[-1.3,-.9,-.5]],"P-TM-Gn":["LU","OR-B",[-1.9,-.36,-6.5]],"UV-TM-Gn":["LU","OR-B",[-1.9,-.36,-6.5]],"FN-TC-Gn":["RO","OR-A",[1.15,1.9,7.0]],"CTL-Gn":["panel","OR-B",[-1.0,1.5,-7.5]],
 "PNL-HV-Gn":["RO","N",[3.5,1.3,-.55]],"CTL-HV-Gn":["RO","OR-A",[3.5,1.3,-.55]],"SR-HV-Gn":["RO","OR-A",[3.5,1.3,-.55]]}
for k,(t,c,a) in q.items(): p[k]={"tray":t,"section":c,"at":a}
# harvest cell, from its own panel
h={"GHR-Gn":[3.4,2.7,0],"EOT-Gn":[3.4,2.7,0],"WT-HV-Gn":[3.4,2.7,0],"VC-HV-Gn":[3.4,2.7,0],"TSD-Gn":[-1.1,.4,-.3],"ZSG-HV-Gn":[-1.1,1.1,-.3],"PCK-Gn":[-1.1,.4,.4],"WSH-Gn":[1.1,.4,-.36],"RSD-Gn":[1.1,.4,.36]}
for k,a in h.items(): p[k]={"tray":"HV","at":a}
p["TEL-Gn"]={"tray":"HV","at":[[x,2.9,z] for x in(-1.42,-.79,.79,1.42) for z in(-1.05,1.05)]}; p["ZSE-HV-Gn"]={"tray":"HV","at":p["TEL-Gn"]["at"]}
p["LC-HV-Gn"]={"tray":"HV","at":[[x,2.15,z] for x in(-1.81,.4,2.61) for z in(-3.57,3.57)]}; p["ES-HV-Gn"]={"tray":"HV","at":[[x,1.35,z] for x in(-3.69,3.69) for z in(-1.23,1.23)]}; p["ZS-HV-Gn"]={"tray":"HV","at":[[0,.2,-1.4],[0,.2,1.4]]}
p["LED-Gn"]={"tray":"lamps","at":"36 lamps of the 3D model"}
want=[k for k in P if k not in other and k not in own]; extra=[k for k in p if k not in P]; print(len(P),len(other),len(own),len(want),"no place:",[k for k in want if k not in p],"not on the list:",extra)
json.dump({"_about":"E-561, amendment A1. AI safety gate not yet passed; human review required (DR-25). Places marked [CL] unless the part has a body in the 3D model.","other_places":other,"power_free_heater_own":own,"many":many,"place":p},open('inputs_A1.json','w'),indent=1)
