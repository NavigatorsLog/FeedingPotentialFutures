"""E-566: the digester corner, the vents, the mill's cleaner and the small things of the commons, as one list for the 3D model. Writes digester.json. AI safety gate not yet passed; human review required (DR-25). Metres, room coordinates."""
import json,math
AX,LN,RS=1.275,3.699,3.85; D=[]; L=[]; S=[]; DR={}; r3=lambda v:round(v,4)
def box(part,m,x0,x1,y0,y1,z0,z1,fine=0): D.append(["b",part,m,fine]+[r3(v) for v in((x0+x1)/2,(y0+y1)/2,(z0+z1)/2,x1-x0,y1-y0,z1-z0)])
def cyl(part,m,r,ax,x,y,z,l,r2=None,fine=0): D.append(["c",part,m,fine]+[r3(v) for v in(x,y,z,r,l)]+[ax,r3(r2 if r2 is not None else r)])
def pipe(tag,part,m,r,*P,bend=.05): L.append([tag,part,m,round(r*1000,2),[[round(c*1000,1) for c in p] for p in P],bend]); DR[tag]=[r3(c) for c in P[0]]
def valve(tag,part,ax,x,y,z,r,l,kind="drive",side=(1,0,0)):
    """kind: drive (a motor box), hand (a lever), plain (check valve, limiter or filter: only the body)"""
    R=r*1.7+.006; cyl(part,"steel",R,ax,x,y,z,l); DR[tag]=[r3(x),r3(y),r3(z)]; dx,dy,dz=side
    for s in(-1,1): cyl(part,"alu",R+.008,ax,x+(ax=="x")*s*(l/2-.005),y+(ax=="y")*s*(l/2-.005),z+(ax=="z")*s*(l/2-.005),.01,fine=1)
    if kind=="drive": c=R+.035; box(part,"orange",x+dx*c-.032,x+dx*c+.032,y+dy*c-.032,y+dy*c+.032,z+dz*c-.032,z+dz*c+.032); e=c+.036; box(part,"yellow",x+dx*e-.012,x+dx*e+.012,y+dy*e-.012,y+dy*e+.012,z+dz*e-.012,z+dz*e+.012)
    if kind=="hand": c=R+.02; box(part,"red",*((x-.012,x+.012) if not dx else (x+min(dx*R,dx*(R+.022)),x+max(dx*R,dx*(R+.022)))),y-.045 if ax=="y" else y-.012,y+.045 if ax=="y" else y+.012,*((z-.012,z+.012) if not dz else (z+min(dz*R,dz*(R+.022)),z+max(dz*R,dz*(R+.022)))))
def solid(n,x0,x1,y0,y1,z0,z1,k="zone"): S.append([n]+[r3(v) for v in((x0+x1)/2,(y0+y1)/2,(z0+z1)/2,x1-x0,y1-y0,z1-z0)]+[k])
top=lambda x,R=LN:AX+math.sqrt(R*R-x*x); OUT=4.95   # OUT: how far from the room's axis a vent's head is, above the bags of both sites
def vent(tag,part,r,x,z,y0,hv,hy,side=(1,0,0)):
    """a line of its own to the outside: shut-off inside, two seals in the shell, head above the soil"""
    ye=top(x,OUT); pipe(tag,part,"red" if "OG" in tag else "duct",r,(x,y0,z),(x,ye,z)); valve(hv,part,"y",x,hy,z,r,.08,"hand",side); cyl(part,"steel",r+.03,"y",x,top(x)-.03,z,.06); cyl(part,"orange",max(.05,r*2.1),"y",x,ye+.06,z,.14)
# ---- the box round the digester, EN-C1-03: outer x -3.355..-1.80, z 0.785..2.205, top 2.74; panels 30 mm
E="EN-C1-03"; X0,X1,Z0,Z1,YT,w=-3.355,-1.80,.785,2.205,2.74,.03
box(E,"white",X0,X0+w,0,YT,Z0,Z1); box(E,"white",X1-w,X1,0,YT,Z0,Z1); box(E,"white",X0+w,X1-w,0,YT,Z1-w,Z1); box(E,"white",X0+w,X1-w,YT-w,YT,Z0,Z1-w)
xd=-2.545; box(E,"white",X0+w,xd,0,YT-w,Z0,Z0+w); box(E,"white",xd,X1-w,2.16,YT-w,Z0,Z0+w); box(E,"white",xd,X1-w,0,.06,Z0,Z0+w)   # left half closed, right half a door
solid(E,X0,X1,0,YT,Z0,Z1)
# the door is a part that moves: drawn by digester.js from this entry
DOOR=dict(part=E,x0=xd+.008,x1=X1-w-.004,y0=.066,y1=2.154,z=Z0+w/2,t=.02,hinge="x0")
box(E,"dark",-2.30,-2.06,.10,.20,Z0-.004,Z0,1)   # louvre with a flap: room air comes in low
# extraction: a riser with an open end under the top and one near the floor, through the closed half, arrestor, into the burner box
pipe("A-C1-06","A-EN","duct",.038,(-2.91,2.64,.864),(-2.91,.24,.864)); pipe("A-C1-06b","A-EN","duct",.038,(-2.91,2.30,.864),(-2.91,2.30,.64),(-2.72,2.30,.64),(-2.72,2.18,.64),bend=.06); cyl("FA-C1-02","steel",.10,"y",-2.72,2.04,.64,.28); pipe("A-C1-06c","A-EN","duct",.038,(-2.72,1.90,.64),(-2.72,1.855,.64),(-2.88,1.855,.64),(-2.88,1.60,.64),bend=.045)
# gas: dome, scrubber, analyser, check valve, shut-off, arrestor, burner
G="SV-OG"; pipe("OG-C1-02",G,"red",.0127,(-2.20,2.42,1.20),(-2.20,2.57,1.20),(-1.858,2.57,.845),(-1.858,1.37,.845),(-1.92,1.34,.92),(-1.92,1.245,.92)); cyl("SCR-C1","yellow",.135,"y",-1.985,.65,.965,1.20); cyl("SCR-C1","steel",.138,"y",-1.985,1.235,.965,.03); cyl("SCR-C1","steel",.138,"y",-1.985,.065,.965,.03); box("SCR-C1","alu",-2.085,-1.885,0,.05,.885,1.045); box("SCR-C1","dark",-2.045,-1.925,1.0,1.08,.823,.833,1)
pipe("OG-C1-02b",G,"red",.0127,(-2.0,1.245,.965),(-2.0,1.31,.965),(-2.0,1.34,.925),(-2.0,1.88,.925),(-2.17,1.88,.925),(-2.17,1.74,.925)); valve("CV-OG-C1","VLV-C1","y",-2.0,1.46,.925,.0127,.08,"plain"); valve("XV-OG-C1","VLV-C1","y",-2.0,1.64,.925,.0127,.09,"drive",(1,0,0)); cyl("FA-C1-01","steel",.07,"y",-2.17,1.64,.925,.20)
pipe("OG-C1-02c",G,"red",.0127,(-2.17,1.54,.925),(-2.17,1.44,.925),(-2.24,1.44,.845),(-2.64,1.44,.845),(-2.64,1.44,.76))
# burner box EN-C1-01 with TOX-C1 in it: door to the right
t="TOX-C1"; box(t,"white",-3.40,-2.55,0,1.60,-.135,.765); box(t,"black",-2.552,-2.532,.75,1.25,.065,.565); box(t,"amber_led",-2.534,-2.524,.80,1.20,.115,.515); box(t,"dark",-2.535,-2.505,.90,1.10,.035,.055,1); box(t,"screen",-2.552,-2.542,1.38,1.48,.60,.74,1); solid(t,-3.40,-2.55,0,1.60,-.135,.765)
# ash drawer
box(t,"alu",-2.552,-2.536,.15,.35,.115,.515); box(t,"dark",-2.538,-2.518,.24,.26,.215,.415,1)
n="FN-C1-02"; pipe("A-C1-04","A-EN","duct",.04,(-2.68,1.60,.62),(-2.68,1.68,.62)); box(n,"dark",-2.7595,-2.6005,1.68,1.795,.5285,.7115); cyl(n,"steel",.05,"y",-2.68,1.80,.62,.01,fine=1)
pipe("A-C1-04b","A-EN","duct",.04,(-2.68,1.74,.53),(-2.68,1.74,.375)); cyl("CAT-C1","orange",.085,"z",-2.68,1.74,.22,.32); cyl("SB-C1","green",.13,"z",-2.68,1.74,-.165,.42)
# exhaust to the outside if it is not clean: branch before the catalyst
pipe("A-C1-07a","A-EN","duct",.025,(-2.68,1.74,.45),(-2.68,1.84,.45)); valve("XV-C1-424","VLV-C1","y",-2.68,1.90,.45,.025,.10,"drive"); valve("RO-C1-01","VLV-C1","y",-2.68,2.01,.45,.025,.03,"plain"); valve("CV-C1-02","VLV-C1","y",-2.68,2.10,.45,.025,.08,"plain"); vent("A-C1-07","VENT-C1",.025,-2.68,.45,1.84,"HV-A-C1-07",2.28)
# relief of the burner box
pipe("EV-C1-01a","A-EN","duct",.025,(-2.66,1.60,.06),(-2.66,1.60,.061)) if 0 else None
valve("EV-C1-01","VLV-C1","y",-2.84,1.94,.20,.02,.12,"plain"); vent("EV-C1-01v","VENT-C1",.02,-2.84,.20,1.60,"HV-EV-C1-01",2.12)
# relief of the digester and of its box
pipe("OG-C1-05",G,"red",.0127,(-2.40,2.42,1.05),(-2.40,2.56,1.05),(-2.40,2.62,.88),(-2.40,2.71,.88)); valve("PSV-C1-01","VLV-C1","y",-2.40,2.795,.88,.0127,.10,"plain"); cyl("VLV-C1","yellow",.042,"y",-2.40,2.795,.88,.03); vent("OG-C1-09","VENT-C1",.0127,-2.40,.88,2.70,"HV-OG-C1-09",2.90,(0,0,-1));
valve("CV-C1-04","VLV-C1","y",-2.08,2.785,.88,.02,.08,"plain"); vent("A-C1-12","VENT-C1",.02,-2.08,.88,2.71,"HV-A-C1-12",2.88,(0,0,-1))
# the cabin's own relief, at the crown
vent("PSV-C1-02v","VENT-C1",.06,3.03,-4.50,2.42,"HV-PSV-C1-02",2.58,(-1,0,0)); DR["PSV-C1-02"]=[3.03,r3(top(3.03,OUT)),-4.50]
# CO2 over the digester: limiter, shut-off and lockable hand valve on the outside of the box
c="SV-W"; pipe("CO2-C1-01b",c,"yellow",.0063,(-1.18,2.59,.52),(-1.18,2.59,.85),(-1.755,2.59,.85),(-1.755,1.28,.85),(-1.755,1.28,1.22),(-1.863,1.28,1.22),(-1.863,2.61,1.22),(-2.20,2.61,1.60),(-2.20,2.46,1.60),bend=.03); valve("RO-C1-03","VLV-C1","y",-1.755,1.98,.85,.0063,.03,"plain"); valve("XV-BL-C1","VLV-C1","y",-1.755,1.78,.85,.0063,.07,"drive",(1,0,0)); valve("HV-BL-C1","VLV-C1","y",-1.755,1.52,.85,.0063,.06,"hand",(1,0,0))
# nitrogen for cleaning out
b="CYL-N2-C1"; cyl(b,"steel",.115,"y",-1.8425,.70,-.36,1.30); cyl(b,"alu",.10,"y",-1.8425,.025,-.36,.05); cyl(b,"dark",.03,"y",-1.8425,1.38,-.36,.06); cyl(b,"steel",.022,"y",-1.8425,1.445,-.36,.07); box(b,"alu",-1.96,-1.725,1.0,1.03,-.495,-.478); solid(b,-1.9575,-1.7275,0,1.45,-.475,-.245)
pipe("PG-C1-01",c,"teal",.0063,(-1.8425,1.48,-.36),(-1.8425,2.655,-.36),(-1.95,2.655,-.10),(-1.95,2.655,1.30),(-2.27,2.655,1.38),(-2.27,2.47,1.38),bend=.03); valve("HV-PG-C1","VLV-C1","y",-1.8425,1.60,-.36,.0063,.06,"hand",(0,0,1))
# the digester's agitator motor, above the box; its hopper and screw
BR="BR-C1"; cyl(BR,"steel",.02,"y",-2.58,2.64,1.51,.24); cyl(BR,"blue",.09,"y",-2.58,2.88,1.51,.28); cyl(BR,"alu",.12,"y",-2.58,2.75,1.51,.02); cyl(BR,"glass",.10,"z",-2.30,1.35,.955,.03)
box(BR,"steel",-1.79,-1.40,.05,.98,1.415,1.815); box(BR,"alu",-1.79,-1.40,.98,1.00,1.405,1.815); box(BR,"dark",-1.70,-1.49,1.00,1.02,1.42,1.45,1)
for x in(-1.77,-1.42):
    for z in(1.435,1.795): box(BR,"alu",x-.015,x+.015,0,.05,z-.015,z+.015,1)
solid("BR-C1 hopper",-1.79,-1.40,0,1.0,1.415,1.815); pipe("SOL-C1-03",BR,"steel",.05,(-1.78,.50,1.615),(-1.99,.50,1.615)); cyl(BR,"dark",.07,"x",-1.79,.50,1.615,.012)
# digestate under the floor to its pump and up into the press
s="SV-SL"; pipe("SOL-C1-05",s,"orange",.025,(-2.58,.145,1.25),(-2.58,-.115,1.25),(-2.58,-.115,1.02),(-.855,-.115,1.02),(-.855,-.115,.60),(-.855,.07,.60)); P="P-BR-C1"; box(P,"blue",-.965,-.745,.06,.28,.48,.72); box(P,"alu",-.965,-.745,.0,.06,.50,.70); pipe("SOL-C1-05b",s,"orange",.02,(-.75,.20,.60),(-.632,.20,.60),(-.632,1.34,.60),(-.84,1.34,.60),(-.84,1.16,.60)); valve("HV-BR-C1","VLV-C1","y",-.632,1.20,.60,.014,.07,"hand",(0,0,1))
# the press on its stand, its front to the left
p="PR-C1"; x0,x1,z0,z1=-1.035,-.669,-.475,.744; xm=(x0+x1)/2; box(p,"steel",x0+.03,x1-.03,.60,.90,z0+.16,z1-.30); cyl(p,"alu",.12,"z",xm,.75,z0+.35,.38); box(p,"blue",x0+.06,x1-.06,.62,.88,z1-.30,z1); cyl(p,"steel",.14,"y",xm,1.04,.60,.20,.11); box(p,"steel",x0+.06,x1-.06,.88,.95,.48,.72); box(p,"steel",x0,x1,.45,.49,z0,z1); cyl(p,"dark",.09,"z",xm,.75,z0+.08,.16)
for x in(x0+.02,x1-.02):
    for z in(z0+.02,.34,z1-.02): box(p,"alu",x-.015,x+.015,0,.45,z-.015,z+.015)
box(p,"steel",x0+.05,x1-.05,.49,.60,z0+.20,z1-.34); solid(p,x0,x1,0,1.15,z0,z1); pipe("NS-C1-03a","SV-NS","green",.0095,(-.85,.46,-.05),(-.85,.24,-.05)); q="P-PR-C1"; box(q,"blue",-.94,-.76,.06,.24,-.14,.04); box(q,"alu",-.94,-.76,0,.06,-.13,.03)
n="SV-NS"; pipe("NS-C1-03",n,"green",.0095,(-.765,.15,-.05),(-.632,.15,-.05),(-.632,2.42,-.05),(-.632,2.42,1.82),(-.80,2.42,1.82),(-.80,1.33,1.82),bend=.04)
# nitrifier, with its air pump on the lid
k="NIT-C1"; xn,zn=-1.005,1.82; cyl(k,"green",.3642,"y",xn,.68,zn,1.24); cyl(k,"steel",.365,"y",xn,1.32,zn,.04); cyl(k,"dark",.365,"y",xn,.03,zn,.06); box(k,"dark",-1.20,-1.06,1.34,1.46,1.62,1.76); solid(k,-1.37,-.64,0,1.34,1.455,2.185)
pipe("NS-C1-04",n,"green",.0095,(-1.36,1.15,1.86),(-1.388,1.15,1.86),(-1.388,-.085,1.86),(-2.05,-.085,1.86),(-2.05,-.165,1.70),(-2.05,-.165,-.10),(-2.15,-.165,-.10),(-2.15,.06,-.10),bend=.03)
# ash tank
k="TK-RN-C1"; xt,zt=-2.26,-.195; cyl(k,"white",.274,"y",xt,.45,zt,.80); cyl(k,"alu",.275,"y",xt,.865,zt,.03); cyl(k,"blue",.06,"y",xt,.95,zt,.14); cyl(k,"dark",.07,"y",xt+.13,.89,zt+.13,.025,fine=1); solid(k,-2.54,-1.98,0,1.02,-.475,.085)
for x in(-.16,.16):
    for z in(-.16,.16): box(k,"alu",xt+x-.015,xt+x+.015,0,.05,zt+z-.015,zt+z+.015)
q="P-RN-C1"; box(q,"blue",-1.47,-1.35,1.10,1.26,-.478,-.358); box(q,"alu",-1.47,-1.35,1.08,1.28,-.495,-.478); pipe("NS-C1-05",n,"green",.0063,(-2.30,.06,-.30),(-2.30,-.085,-.30),(-1.41,-.085,-.30),(-1.41,-.085,-.42),(-1.41,1.11,-.42),bend=.03); pipe("NS-C1-05b",n,"green",.0063,(-1.36,1.20,-.42),(-1.335,1.20,-.42),bend=.005)
k="F-RN-C1"
for x in(-1.28,-1.14): cyl(k,"glass",.06,"y",x,1.28,-.42,.24); cyl(k,"blue",.065,"y",x,1.43,-.42,.06)
box(k,"alu",-1.35,-1.07,1.40,1.46,-.495,-.48); pipe("NS-C1-05c",n,"green",.0063,(-1.22,1.44,-.42),(-1.20,1.44,-.42),bend=.01)
# on to the corridor when a test says it is good; until then to the waste water tank
pipe("NS-C1-02b",n,"green",.0063,(-1.30,2.59,-.60),(-1.30,2.59,-.43),(-1.30,2.38,-.43),(-1.14,2.38,-.43),(-1.14,1.45,-.43),bend=.03); valve("HV-NS-C1-02","VLV-C1","y",-1.14,1.66,-.43,.0063,.06,"hand",(0,0,1))
pipe("NS-C1-06",n,"green",.0063,(-1.14,1.56,-.43),(-1.058,1.56,-.45),(-1.058,-.20,-.45),(-1.058,-.20,-.32),(.33,-.20,-.32),(.33,-.20,1.06),(.38,-.13,1.06),(1.56,-.13,1.06),(1.56,-.575,1.045),bend=.03); valve("HV-NS-C1-06","VLV-C1","y",-1.058,1.05,-.45,.0063,.06,"hand",(0,0,1))
# mist inside the box round the digester
pipe("WM-C1-05","WM-C1-02","red",.0095,(-1.66,4.48,2.0),(-1.66,2.92,2.0),(-2.05,2.92,2.0),(-2.05,2.66,2.0),bend=.04); cyl("WM-C1-02","steel",.016,"y",-2.05,2.655,2.0,.03); cyl("WM-C1-02","red",.005,"y",-2.05,2.637,2.0,.01,fine=1)
# ---- the mill: cleaner and fan in the lower half of its box, clean gas back in; what leaves goes to the exhaust
m="F-DX-C1"; cyl(m,"steel",.15,"y",2.66,.66,-.98,.30); cyl(m,"steel",.15,"y",2.66,.42,-.98,.18,.06) if 0 else None; cyl(m,"steel",.10,"y",2.66,.42,-.98,.18); cyl(m,"white",.13,"y",2.30,.52,-1.20,.44); box(m,"alu",2.10,2.90,.10,.13,-1.36,-.62); cyl(m,"dark",.09,"y",2.66,.23,-.98,.20)
box("FN-C1-03","dark",2.21,2.39,.16,.28,-1.28,-1.12); pipe("A-C1-03a","A-ML","duct",.035,(2.66,.90,-.98),(2.66,.80,-.98)); pipe("A-C1-03b","A-ML","duct",.035,(2.66,.72,-1.12),(2.66,.72,-1.20),(2.42,.72,-1.20),(2.30,.74,-1.20)); pipe("A-C1-08","A-ML","duct",.035,(2.30,.20,-1.12),(2.30,.20,-.74),(2.30,.94,-.74)); valve("XV-C1-35","VLV-C1","y",2.30,.56,-.74,.022,.10,"drive",(-1,0,0))
pipe("A-C1-03","A-ML","duct",.025,(2.25,1.78,-1.15),(2.25,3.05,-1.15),(-1.03,3.05,-1.15),(-1.03,2.75,-1.15)); valve("EIV-C1-01","VLV-C1","y",2.25,1.92,-1.15,.025,.12,"drive",(0,0,1)); valve("RO-C1-02","VLV-C1","y",2.25,2.05,-1.15,.025,.03,"plain"); valve("CV-C1-03","VLV-C1","y",2.25,2.15,-1.15,.025,.08,"plain")
pipe("CO2-C1-02",c,"yellow",.0063,(-1.18,2.59,-1.36),(-1.18,3.16,-1.36),(2.55,3.16,-1.36),(2.55,1.78,-1.36),bend=.03); valve("RO-C1-04","VLV-C1","y",2.55,2.16,-1.36,.0063,.03,"plain"); valve("XV-IN-C1","VLV-C1","y",2.55,1.98,-1.36,.0063,.07,"drive",(-1,0,0))
cyl("ESS-C1-01","red",.06,"y",2.85,1.97,-.66,.28); cyl("ESS-C1-01","steel",.02,"y",2.85,1.81,-.66,.05); cyl("ESS-C1-01","steel",.03,"y",2.85,2.13,-.66,.04)
# ---- hood: grease filter and back to the room
k="F-GR-C1"; xh,zh=3.015,3.215; cyl("DMP-C1-02","alu",.115,"y",xh,2.32,zh,.10) ; box("DMP-C1-02","dark",xh-.19,xh-.11,2.28,2.36,zh-.04,zh+.04); DR["DMP-C1-02"]=[xh,2.32,zh]; pipe("A-C1-05","A-HD","duct",.11,(xh,2.20,zh),(xh,2.46,zh)); box(k,"steel",xh-.22,xh+.14,2.45,2.72,zh-.28,zh+.28); box(k,"dark",xh-.226,xh-.22,2.48,2.69,zh-.25,zh+.25)
for i in range(6): box(k,"alu",xh-.236,xh-.226,2.49+i*.035,2.498+i*.035,zh-.25,zh+.25,1)
# ---- small things
k="KIT-CO2-C1"; box(k,"orange",-1.07,-.62,.0,.35,-6.75,-6.40); box(k,"white",-.62,-.614,.12,.25,-6.70,-6.45,1)
k="PFE-C1-02"; cyl(k,"red",.07,"y",.86,.30,4.40,.46); cyl(k,"steel",.02,"y",.86,.56,4.40,.06); cyl(k,"dark",.074,"y",.86,.04,4.40,.08); pipe("PFEh",k,"black",.008,(.86,.56,4.40),(.94,.56,4.40),(.94,.28,4.40),bend=.04)
k="P-WW-C1"; box(k,"blue",1.34,1.50,-.68,-.52,.69,.83)
valve("XV-W-C1","VLV-C1","y",-1.86,1.60,-7.56,.0063,.07,"drive",(1,0,0))
json.dump(dict(_about="E-566, sheet D-428. AI safety gate not yet passed; human review required (DR-25).",parts=D,lines=L,solids=S,door=DOOR),open("digester.json","w")); json.dump(DR|{t:[0,0,0] for t in("FN-C1-02","FN-C1-03","BL-C1","PS-C1")},open("drawn_E566.json","w"),indent=1); print(len(D),len(L),len(S),len(DR))
