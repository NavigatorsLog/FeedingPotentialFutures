"""E-567 A4: two parts of E-566 stood where a hand or a body could not get: the refuge's CO2 kit in the mouth of the way to the breathing sets, and the mill's explosion stop at the back of its hood. python3 move_parts.py (from the file as E-566 left it, same result each time)   AI safety gate not yet passed; human review required (DR-25)."""
import json
S="/home/claude/e502_walk/src_before_E567/digester.json"; O="/home/claude/e502_walk/src/digester.json"; J=json.load(open(S))
MOVE={"ESS-C1-01":(-.25,0,0)}; out=[]
for p in J["parts"]:
    if p[1] in MOVE: p=p[:4]+[round(p[4+i]+MOVE[p[1]][i],4) for i in range(3)]+p[7:]
    if p[1]=="KIT-CO2-C1": p=["b","KIT-CO2-C1","orange",0,-1.90,.175,-6.975,.45,.35,.30] if p[2]=="orange" else ["b","KIT-CO2-C1","white",1,-1.90,.185,-6.822,.25,.13,.006]
    out.append(p)
J["parts"]=out; json.dump(J,open(O,"w")); print([p for p in out if p[1] in("KIT-CO2-C1","ESS-C1-01")])
