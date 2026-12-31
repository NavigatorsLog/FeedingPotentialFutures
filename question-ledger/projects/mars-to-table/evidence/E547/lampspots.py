"""E-547: where can the escape lamps hang? For points along each way: what is straight above, up to 0.45 m to each side. python3 lampspots.py PAGE site OUT.json"""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r"""async(W)=>{const f=__fpf,T=f.T;f.go('spine',{cut:true});const out=[],R=new T.Raycaster(),up=new T.Vector3(0,1,0);
 for(const n of ['C1','G1','G2','G3','G4']){if(!f.R[n])f.room(n);f.R[n].updateMatrixWorld(true)}
 const lk=f.scene.getObjectByName?.('x');const meshes={};const grab=(k,root)=>{const L=[];root.traverse(o=>{if(o.isMesh||o.isInstancedMesh){if(o.material?.transparent&&o.material.opacity<.2)return;L.push(o)}});meshes[k]=L};
 for(const n of ['C1','G1','G2','G3','G4'])grab(n,f.R[n]);grab('SP',f.spine());
 const seen=new Set();for(const [a,b,door] of W.E){if(door)continue;const A=W.N[a],B=W.N[b],dx=B.p[0]-A.p[0],dz=B.p[1]-A.p[1],l=Math.hypot(dx,dz),n=Math.max(1,Math.ceil(l/.5));if(A.space==='HAB'||A.space==='LOCK')continue;
  for(let i=0;i<=n;i++){const t=i/n,key=(A.p[0]+dx*t).toFixed(2)+'|'+(A.p[1]+dz*t).toFixed(2)+A.space;if(seen.has(key))continue;seen.add(key);for(const o of [0,.15,-.15,.3,-.3,.45,-.45]){const x=A.p[0]+dx*t-dz/l*o,z=A.p[1]+dz*t+dx/l*o,sp=A.space,base=sp==='CEL'?-2.25:sp[0]==='S'?.195:0;R.set(new T.Vector3(x,base+1.95,z),up);R.far=3.2;const k=sp[0]==='S'?'SP':sp==='CEL'?'C1':sp;let h=null;for(const m of meshes[k]){if(m.geometry.boundingSphere===null)m.geometry.computeBoundingSphere();const q=R.intersectObject(m,false)[0];if(q&&(!h||q.distance<h.d))h={d:q.distance,p:m.userData.part||m.parent?.userData.part||'?',n:q.face?+q.face.normal.clone().transformDirection(m.matrixWorld).y.toFixed(2):0}}out.push([sp,a,b,+t.toFixed(3),o,+x.toFixed(3),+z.toFixed(3),h?+(h.d+1.95).toFixed(3):null,h?.p,h?.n])}}}return out}"""
OK={'S':('SHL-SP','A-SP'),'G':('A-Gn','SHL-Gn'),'CEL':('SHL-C1','CEL-C1'),'C1':('SHL-C1','LK-C1-01','A-C1','A-Gn')}
def choose(r):   # one candidate for each half metre of way: the lowest allowed thing overhead that leaves 2.15 m of head room, straight above if two are alike
    g={}
    for s,a,b,t,o,x,z,h,p,n in r:
        ok=OK['CEL' if s=='CEL' else s[0]+('1' if s=='C1' else '')]
        if h is None or p not in ok or h<(2.13 if s=='CEL' else 2.20) or n>-.35: continue
        q=(round(h,2)+.35*abs(o),); k=(s,a,b,t)
        if k not in g or q<g[k][0]: g[k]=(q,[s,x,round(h,3),z,p,a,b,t])
    L=[v[1] for v in g.values()]
    for i in range(6):   # the commons: heads built into the ends and the middle of its hanging light panels
        for u in (-.6,-.1,.4): L.append(['C1',round(4.35-u,3),2.602,round(-10.08-(-5.4+1.75*i),3),'SHL-C1','panel',str(i),u])
    L.append(['C1',4.35,2.4,-2.75,'SHL-C1','door','',0])
    for u,w in ((1.11,4.38),(1.70,1.2),(1.45,2.8),(-2.62,4.98),(-1.6,4.98)): L.append(['C1',round(4.35-u,3),2.62,round(-10.08-w,3),'ROD','rod','',u])
    L+=[['C1',q[5],round(q[7],3),q[6],q[8],'look',str(q[3]),q[4]] for q in r if q[0]=='C1' and q[8]=='LK-C1-01' and q[9]<0 and q[7]>=2.2]
    for n,X,Z in (('G1',4.35,10.58),('G2',13.05,-10.58),('G3',13.05,10.58),('G4',21.75,-10.58)):   # on the ends of the racks, over the cross lanes
        sg=1 if Z>0 else -1
        for u in (-1.08,1.08):
            for w in (-6.30,6.30): L.append([n,round(X+sg*u,3),2.32,round(Z+sg*w,3),'RK-Gn','rack end',str(w),u])   # over the hatch, on the end wall
    return L
SEE=r"""async([W,L])=>{const f=__fpf,T=f.T,R=new T.Raycaster(),P=[],S=[],BASE=s=>s==='CEL'?-2.25:s[0]==='S'?.195:0;
 for(const [a,b,door] of W.E){if(door)continue;const A=W.N[a],B=W.N[b];if(A.space==='HAB'||A.space==='LOCK')continue;const dx=B.p[0]-A.p[0],dz=B.p[1]-A.p[1],l=Math.hypot(dx,dz),n=Math.max(1,Math.round(l/.3));for(let i=0;i<n;i++)for(const o of [-.3,0,.3]){const t=(i+.5)/n;P.push([A.space,A.p[0]+dx*t-dz/l*o,A.p[1]+dz*t+dx/l*o])}}
 const M={};const grab=(k,root)=>{const q=[],no=new Set();for(const e of [...(root.userData.people||[]),root.userData.cart?.g])e?.traverse(z=>no.add(z));root.traverse(o=>{if(!no.has(o)&&!/CART|TROL/.test(o.userData.part||'')&&(o.isMesh||o.isInstancedMesh)&&!(o.material?.transparent)&&!/^crop|HV|CREW|ESCL|SIGN/.test(o.userData.part||o.parent?.userData.part||'')){o.geometry.boundingSphere||o.geometry.computeBoundingSphere();q.push(o)}});M[k]=q};for(const n of ['C1','G1','G2','G3','G4'])grab(n,f.R[n]);grab('SP',f.spine());
 let under=0;for(let i=P.length-1;i>=0;i--){const p=P[i],b=BASE(p[0]),k=p[0][0]==='S'?'SP':p[0]==='CEL'?'C1':p[0];R.set(new T.Vector3(p[1],b+.03,p[2]),new T.Vector3(0,1,0));R.far=1.85;if(M[k].some(m=>R.intersectObject(m,false).length)){P.splice(i,1);under++}}
 for(let j=0;j<L.length;j++){const [s,x,h,z]=L[j],b=BASE(s),o=new T.Vector3(x,b+h-.05,z),k=s[0]==='S'?'SP':s==='CEL'?'C1':s;for(let i=0;i<P.length;i++){const p=P[i];if(p[0]!==s)continue;const d=new T.Vector3(p[1]-x,.08-(h-.05),p[2]-z),l=d.length();if(l>6.2)continue;R.set(o,d.clone().divideScalar(l));R.far=l;let hit=false;for(const m of M[k]){if(R.intersectObject(m,false).length){hit=true;break}}if(!hit)S.push([j,i,+((h-.05)*(h-.05)/l**4).toFixed(5)])}}return {P,S,under}}"""
async def main():
    pg,site,o=sys.argv[1:4]; W=json.load(open('ways.json'))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":500,"height":400}); c.set_default_timeout(560000)
        await c.goto(f"file://{pg}/base.html?place=spine&site={site}&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready"); await c.evaluate("__fpf.ren.setAnimationLoop(null)")
        r=await c.evaluate(JS,W); json.dump(r,open(o,'w')); print(len(r)); L=choose(r); json.dump(L,open('cand.json','w')); m=await c.evaluate(SEE,[W,L]); json.dump(m,open('see.json','w')); print(len(L),len(m['P']),len(m['S'])); await b.close()
asyncio.run(main())
