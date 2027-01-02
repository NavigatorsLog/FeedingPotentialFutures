"""E-568: the two planted faults left: a valve 0.9 m behind the last free spot behind the end rack (must not be reached), and a cable 5 cm beside its clips (must count as not held). python3 planted568.py   AI safety gate not yet passed; human review required (DR-25)."""
import json,subprocess,os,sys
S=json.load(open("/home/claude/e502_walk/src/cables.json"))
for t in S["tubes"]:
    if t[0]=="lamps right middle near": t[1]=[[x+50,y,z] for x,y,z in t[1]]
json.dump(S,open("planted_cables.json","w")); print(subprocess.run([sys.executable,"held568.py","planted_cables.json","/tmp/dl_568","held_planted.json","G1"],capture_output=True,text=True).stdout[:900])
e=dict(os.environ,DUMP="/tmp/dl_568",JOINRULE="1",PLANTV="1",PYTHONPATH="/home/claude/e563w"); print(subprocess.run([sys.executable,"/home/claude/e568w/reach564j.py","/home/claude/e568w/clouds_new","/home/claude/e568w/planted_valve.json","no","G1"],capture_output=True,text=True,env=e,cwd="/home/claude/e564w").stdout[-600:]); print(json.dumps(json.load(open("planted_valve.json"))["G1"])[:700])
