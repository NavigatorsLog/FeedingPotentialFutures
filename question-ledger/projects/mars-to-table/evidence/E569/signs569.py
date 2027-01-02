"""E-569 A4: signs_E569.py twice (a cover sign in an aisle is judged from the aisle). First on the ways between the rooms, as since E-547. A sign that no such way faces is judged on the ways with the corners where people work. python3 signs569.py PAGE OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,subprocess,sys
pg,out=sys.argv[1:3]; J={}
for k,d in(("between rooms","/home/claude/e547s"),("with the corners","/home/claude/e547w")): subprocess.run(["python3","signs_E569.py",pg,f"/tmp/s569_{d[-1]}.json"],cwd=d,capture_output=True); J[k]=json.load(open(f"/tmp/s569_{d[-1]}.json"))
ok=True; A,B=J.values()
for site in("moon","mars"):
    key=lambda s:(s["space"],s["sign"],*s["at"]); b={key(s):s for s in B[site]["signs"]}; good=lambda s:s["height_m"]>=.10 and s["seen"]>=1 and s["share"]>=.8; bad=[s for s in A[site]["bad"] if s["points"] or not good(b[key(s)])]; own=[s for s in A[site]["signs"] if not s["points"]]; print(site,len(A[site]["signs"]),"signs, not good:",len(bad),"judged in a corner:",[(s["sign"],s["at"],b[key(s)]["points"],b[key(s)]["share"]) for s in own]); [print("  ",s) for s in bad]; ok&=not bad
J["PASS"]=ok; json.dump(J,open(out,"w"),indent=1); print("PASS" if ok else "FAIL")
