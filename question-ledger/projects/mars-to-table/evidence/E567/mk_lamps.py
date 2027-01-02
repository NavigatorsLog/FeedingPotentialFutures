"""E-567: the lamps, old bars kept where they hang, new ones where it is dark [CL]. AI safety gate not yet passed; human review required (DR-25)."""
import json,sys
L={}
def bar(n,a,b,W,c,new=True): L[f"LT-C1-{n:02d}"]=dict([("from",a),("to",b),("W",W),("circuit",c),("new",new)])
for i in range(6): z=-5.4+1.75*i; bar(i+1,(-.6,2.6,z),(.4,2.6,z),(30,30,30,30,30,30)[i],f"room {i%3+1}",False)
bar(7,(-2.3,2.42,-4.95),(-1.6,2.42,-4.95),45,"room 1",False)
bar(8,(-2.30,2.91,-.15),(-2.30,2.91,.55),50,"room 2")           # waste corner, from above
bar(9,(2.60,2.45,.50),(2.60,2.45,1.90),85,"room 1")             # cooking line, left half
bar(10,(3.05,1.88,2.35),(3.05,1.88,4.15),90,"room 2")           # in the hood
bar(18,(-1.65,2.22,5.71),(-1.65,2.22,7.09),30,"room 3",False); bar(19,(1.17,2.22,6.10),(2.67,2.22,6.10),40,"room 1",False); bar(20,(2.30,2.95,-4.9),(2.30,2.95,-4.2),20,"room 3"); bar(21,(-.95,2.40,-6.80),(-.15,2.40,-6.80),25,"room 2"); bar(17,(2.10,2.95,2.70),(2.10,2.95,3.60),30,"room 3")   # the two that hang over the tables already
for i,(z,l) in enumerate(((-5,1.05),(-3,1.05),(-1,1.05),(1,1.05),(4.62,.72),(5.52,1.0))): bar(i+11,(-.27,-.19,z-l/2+.1),(-.27,-.19,z+l/2-.1),round(float(sys.argv[1] if len(sys.argv)>1 else 58)*l/5.92,1),f"cellar {i%3+1}",False)
json.dump(L,open("lamps_E567.json","w"),indent=1); print(len(L),"room W",sum(l["W"] for l in L.values() if l["circuit"][0]=="r"),"cellar W",round(sum(l["W"] for l in L.values() if l["circuit"][0]=="c"),1))
