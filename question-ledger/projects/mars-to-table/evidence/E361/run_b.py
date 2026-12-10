"""E-361 B1-B8: mutate one manifest in a scratch copy of the Rev EQ build, run the drawing checker, restore."""
import json, shutil, subprocess, glob, os
SRC="/home/claude/m2t_research/E071/revEQ"; B="/tmp/b2/revEQ"; CK="/home/claude/m2t_research/E331/checker"
def run():
    subprocess.run(f"python3 check_e331d.py {B} /tmp/b2/out.json E-245",shell=True,cwd=CK,capture_output=True)
    d=json.load(open("/tmp/b2/out.json")); return ("PASS" if d.get("PASS") else "FAIL"), {k:v for k,v in d["counts"].items() if v}
def mut(sheet, f):
    p=f"{B}/manifest_{sheet}.json"; m=json.load(open(p)); f(m); json.dump(m,open(p,"w"))
def restore(sheet): shutil.copy(f"{SRC}/manifest_{sheet}.json", f"{B}/manifest_{sheet}.json")
def num_text(m): return next(t for t in m["texts"] if t["text"]=="357.0")
R={}
A=[("B1","D-205",lambda m: num_text(m).pop("src")),
   ("B2","D-205",lambda m: num_text(m).__setitem__("text","358.3")),
   ("B3","D-205",lambda m: num_text(m).__setitem__("text","297.5")),
   ("B4","D-205",lambda m: (m["hold_refs"].append("HOLD 999"), m["texts"].append(dict(num_text(m),text="HOLD 999",role="note",src=[])))),
   ("B5","D-300",lambda m: m["title_block"].__setitem__("rev","EP")),
   ("B6","D-300",lambda m: m["offsheet"].__setitem__(0, dict(m["offsheet"][0],to="D-999"))),
   ("B7","D-300",lambda m: m["symbols"].append(dict(m["symbols"][0]))),
   ("B8","D-205",lambda m: num_text(m).__setitem__("text","357.0 [CL]"))]
assert run()[0]=="PASS"
for aid,sh,f in A:
    mut(sh,f); R[aid]=run(); restore(sh)
assert run()[0]=="PASS"
json.dump(R,open("results_B.json","w"),indent=1)
for k,v in R.items(): print(k,v)
