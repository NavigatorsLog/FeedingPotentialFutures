"""E-568: which things of the two old tests are not reached with the new rule. python3 fails.py TAG   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,os
T=sys.argv[1]; n=0
for g in("G1","G2","G3","G4"):
    f=f"r563_{T}_{g}.json"
    if os.path.exists(f):
        r=json.load(open(f))["rooms"][g]; 
        for s in("things","pole","top_lamps","planted"):
            for o in r[s]:
                b=[k for k in o if k in("short woman","tall man") and o[k] is None]
                n+=s!="planted"; 
                if b: print(g,"E-563",s,o["id"],o["at_"],b)
    f=f"r564_{T}_{g}.json"
    if os.path.exists(f):
        for k,o in json.load(open(f))[g].items():
            n+=1; b=[x for x in("short woman","tall man") if x in o and o[x] is None]
            if b: print(g,"E-564",k,o["at"],b)
print(n,"things")
