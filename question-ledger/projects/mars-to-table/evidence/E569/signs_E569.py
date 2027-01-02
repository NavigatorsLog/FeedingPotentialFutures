"""signs_E547.py with one change (E-555): the lock at the habitat door is a place of its own. E-547 rule C in the page: is every sign tall enough, and can it be read from where people come? Amendment A2, point 2. python3 signs_E547.py PAGE OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r"""async([W,TRY])=>{const f=__fpf,T=f.T,o=[],R=new T.Raycaster();f.ren.setAnimationLoop(null);for(const n of ['C1','G1','G2','G3','G4'])f.R[n]||f.room(n);f.go('spine',{cut:true});f.go('commons',{cut:true});f.scene.updateMatrixWorld(true);
 const roots={C1:f.R.C1,G1:f.R.G1,G2:f.R.G2,G3:f.R.G3,G4:f.R.G4,SP:f.spine(),LK:f.lock()};const hides=(root)=>{const no=new Set(),L=[];for(const e of [...(root.userData.people||[]),root.userData.cart?.g,root.userData.carry,...(root.userData.waiting||[])])e?.traverse(z=>no.add(z));root.traverse(m=>{if((m.isMesh||m.isInstancedMesh)&&!no.has(m)&&!(m.material?.transparent)&&!/^crop|SIGN|CREW|ESCL|HV-|LC-HV|TSD|GHR|TEL/.test(m.userData.part||m.parent?.userData.part||'')){m.geometry.boundingSphere||m.geometry.computeBoundingSphere();L.push(m)}});return L};
 for(const k in roots){const root=roots[k],H=hides(root);const S=[];root.traverse(e=>{if(e.userData.signs)S.push(e)});if(TRY){S.length=0;const t=TRY.filter(q=>q[0]===k).map(q=>q.slice(1));if(!t.length)continue;S.push({userData:{signs:t},visible:true,parent:root,localToWorld:v=>root.localToWorld(v),matrixWorld:root.matrixWorld})}for(const g of S)for(const [n,x,y,z,ry=0,w=.36,rx=0] of g.userData.signs){const h=w*200/512,p=g.localToWorld(new T.Vector3(x,y,z)),e=new T.Euler(rx,ry,0,'YXZ'),nn=new T.Vector3(0,0,1).applyEuler(e).transformDirection(g.matrixWorld);let shown=true;for(let q=g;q;q=q.parent)if(!q.visible&&!['G1','G2','G3','G4','C1'].some(r=>f.R[r]===q))shown=false;
   const low=k==='C1'&&p.y<-.05,base=low?-2.25:k==='SP'||k==='LK'?.195:0,far=Math.min(6,100*h);let tot=0,see=0,near=9,why={};const seenAt=[],from=[];const flat=Math.abs(nn.y)>.9;f.st.low=low;f.zone.n=k==='SP'||k==='LK'?null:k;
   const Q=flat?2.5:far;for(const [X,Z,sp] of W){const a=X-p.x,b=Z-p.z;const d=Math.hypot(a,b,base+1.62-p.y);if(Math.hypot(a,b)>Q||d<.35)continue;const want=low?'CEL':k==='SP'?(p.x<0?'DL':p.x<8.7?'S1':p.x<17.4?'S2':'S3'):k==='LK'?(p.x>29.31?'OUT':'LOCK'):k;if(sp!==want)continue;if(n==='below'&&k[0]==='G'&&Math.abs(X-p.x)>.75)continue;const v=new T.Vector3(a,base+1.62-p.y,b).normalize();if(v.dot(nn)<(flat?.34:.643))continue;
     tot++;from.push(X.toFixed(2)+' '+Z.toFixed(2));const s=p.clone().addScaledVector(nn,.02),ey=new T.Vector3(X,base+1.62,Z),D=s.clone().sub(ey),l=D.length();R.set(ey,D.divideScalar(l));R.far=l-.01;let hit=null;for(const m of H){const q=R.intersectObject(m,false)[0];if(q){hit=m.userData.part||m.parent?.userData.part||'?';break}}if(!hit){see++;seenAt.push(X.toFixed(2)+' '+Z.toFixed(2));near=Math.min(near,l)}else why[hit]=(why[hit]||0)+1}
   o.push({space:k+(low?' cellar':''),sign:n,at:[p.x,p.y,p.z].map(v=>+v.toFixed(2)),height_m:+h.toFixed(3),points:tot,seen:see,from,seenAt,why,share:tot?+(see/tot).toFixed(2):0,shown})}}
 return {signs:o}}"""
def ways():   # amendment A3: the ways people walk, every 0.25 m, the middle and 0.25 m to each side
    import math
    d=json.load(open('ways.json')); N=d['N']; out=[]
    for a,b,door in d['E']:
        if door: continue
        A,B=N[a]['p'],N[b]['p']; l=math.dist(A,B); n=max(1,round(l/.25))
        for i in range(n+1):
            t=i/n
            for o in (-.25,0,.25): out.append([A[0]+(B[0]-A[0])*t-(B[1]-A[1])/l*o,A[1]+(B[1]-A[1])*t+(B[0]-A[0])/l*o,N[a]['space']])
    out+=[[-1.4+.1*i,z,'DL'] for i in range(14) for z in (-.25,0,.25)]   # E-554: the lock at the habitat door is a place of its own
    out+=[[26.9+.25*i,z,'LOCK'] for i in range(10) for z in (-.25,0,.25)]+[[29.7+.25*i,z,'OUT'] for i in range(7) for z in (-.25,0,.25)]; return out
TWINS=[["SP",k] for k in ("habitat","oxygen","vacuum","surface")]+[["C1","below"],["C1","out"],["C1","keep"]]+[["G%d"%i,"stop"] for i in (1,2,3,4)]
TRY=json.load(open(sys.argv[3])) if len(sys.argv)>3 else None   # places to try before one is chosen: [space, sign, x, y, z, turn, width, tilt] in the space's own frame
async def main():
    pg,outp=sys.argv[1:3]; o={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for site in ("moon","mars"):
            c=await b.new_page(viewport={"width":900,"height":600}); c.set_default_timeout(600000); await c.goto(f"file://{pg}/base.html?place=growth&room=G1&site={site}&shot=1",timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
            r=await c.evaluate(JS,[ways(),TRY]); S=r["signs"]
            if TRY: [print(s["space"],s["sign"],s["at"],s["points"],s["share"],dict(sorted(s["why"].items(),key=lambda q:-q[1])[:3])) for s in S]; await b.close(); return
            for s in S:   # a sign that is repeated for one and the same thing counts together with its twins (amendment A3, point 3)
                if [s["space"],s["sign"]] in TWINS:
                    near=lambda q: (q["at"][0]<0)==(s["at"][0]<0) and (s["space"]!="SP" or (q["at"][0]<8.7)==(s["at"][0]<8.7) and (q["at"][0]>17.4)==(s["at"][0]>17.4))
                    T=[q for q in S if q["space"]==s["space"] and q["sign"]==s["sign"] and near(q)]; F=set().union(*[q["from"] for q in T]); Z=set().union(*[q["seenAt"] for q in T]); s["together"]=round(len(Z)/max(1,len(F)),2)
            for s in S: s.pop("from"); s.pop("seenAt")
            bad=[s for s in S if s["height_m"]<.10 or s["seen"]<1 or s.get("together",s["share"])<.8]; o[site]=dict(signs=S,count=len(S),bad=bad,kinds=sorted({s["sign"] for s in S})); print(site,len(S),"signs, not good:",len(bad)); [print("  ",s) for s in bad]; await c.close()
        await b.close()
    need={"robot","lift","hole","below","volt","hot","mill","oxygen","vacuum","head","out","mask","fire","stop","habitat","surface","keep","hands"}; o["missing"]=sorted(need-set(o["moon"]["kinds"])); o["PASS"]=not o["missing"] and not o["moon"]["bad"] and not o["mars"]["bad"]; json.dump(o,open(outp,"w"),indent=1); print("missing",o["missing"],"PASS" if o["PASS"] else "FAIL")
asyncio.run(main())
