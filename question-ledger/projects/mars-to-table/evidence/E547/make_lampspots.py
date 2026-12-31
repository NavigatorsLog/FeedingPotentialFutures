"""lamps.json (base frame) to src/lampspots.js (room frames)"""
import json, collections
L=json.load(open('/home/claude/e547w/lamps.json'))['lamps']; X=dict(C1=4.35,G1=4.35,G2=13.05,G3=13.05,G4=21.75); Z=dict(C1=-10.08,G1=10.58,G2=-10.58,G3=10.58,G4=-10.58); out=[]
for l in L:
    s,x,h,z,part=l[:5]; kind='rod' if part=='ROD' else 'end' if part=='RK-Gn' else 'on'; base=-2.25 if s=='CEL' else .195 if s[0]=='S' else 0; r='C1' if s=='CEL' else s
    if r in X: sg=1 if Z[r]>0 else -1; u,w=sg*(x-X[r]),sg*(z-Z[r])
    else: u,w=x,z
    if s=='C1' and (round(u,2),round(w,2))==(1.70,1.20): u+=.06   # A6: its rods ran into the fire mist line
    out.append([s,round(u,3),round(base+h,3),round(w,3),kind])
for x in (27.35,28.75): out.append(['LOCK',x,round(.195+2.33,3),.35,'on'])
open('/home/claude/e502_walk/src/lampspots.js','w').write('// Where the escape lamps hang: found by looking up from every way and taking the fewest that light all of it (lampspots.py, lamps_choose.py, E-547 D2). [space, across, height of the top, along, how it is held]; rooms in their own frame, the corridor and the lock in the base\'s. AI safety gate not yet passed; human review required (DR-25).\nexport const LAMPS = '+json.dumps(out)+';\n'); print(len(out))
