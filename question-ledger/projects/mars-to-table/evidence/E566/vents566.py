"""E-566 rule 6: do the heads of the relief lines stand above the soil, on both sites? python3 vents566.py BUILD OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio,json,sys
from playwright.async_api import async_playwright
JS=r"""(site)=>{const f=__fpf,T=f.T;f.go('outside',{cut:false});f.ren.setAnimationLoop(null);const g=f.out();g.updateMatrixWorld(true);const o={};
const soil=[];g.traverse(e=>{if(!e.isMesh)return;let q=e,v=true;while(q){if(!q.visible)v=false;q=q.parent}if(v&&/COVER|BED|KERB|INSUL/.test(e.userData.part||''))soil.push(e)});
const V=[["C1",4.35,-10.08],["G2",13.05,-10.58],["G4",21.75,-10.58],["G1",4.35,10.58],["G3",13.05,10.58]];const rc=new T.Raycaster();
for(const [n,vx,vz] of V){const s=Math.sign(vz),R=f.R[n]||f.room&&(f.room(n),f.R[n]);const heads=[];R.traverse(e=>{if(!e.isMesh)return;const p=e.userData.part||'';if(!/^(VENT-C1|PSV-Gn|PSV-C1-02)$/.test(p))return;e.geometry.computeBoundingBox();const mat=e.material&&e.material.color?e.material.color.getHexString():'';const P=e.geometry.attributes.position,I=e.geometry.index;const c={};for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);if(y<4.6)continue;const k=Object.keys(c).find(k=>{const q=c[k];return Math.hypot(q.x/q.n-x,q.z/q.n-z)<.25})||String(i);(c[k]??={x:0,z:0,n:0,y:-9});c[k].x+=x;c[k].z+=z;c[k].n++;c[k].y=Math.max(c[k].y,y)}for(const k in c)heads.push([c[k].x/c[k].n,c[k].y,c[k].z/c[k].n])});
 const u=[];for(const h of heads){const q=u.find(a=>Math.hypot(a[0]-h[0],a[2]-h[2])<.25);if(q)q[1]=Math.max(q[1],h[1]);else u.push(h)}
 o[n]=u.map(([x,y,z])=>{const X=vx+s*x,Z=vz+s*z;let top=-9,w='';for(const [dx,dz] of [[0,0],[.2,0],[-.2,0],[0,.2],[0,-.2]]){rc.set(new T.Vector3(X+dx,40,Z+dz),new T.Vector3(0,-1,0));const h=rc.intersectObjects(soil,false)[0];if(h&&h.point.y>top){top=h.point.y;w=h.object.userData.part}}return {room:[+x.toFixed(2),+z.toFixed(2)],head_y:+y.toFixed(2),soil_y:+top.toFixed(2),what:w,above_m:+(y-top).toFixed(2)}})}return o}"""
async def main():
    O={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for site in("moon","mars"):
            c=await b.new_page(viewport={"width":500,"height":400}); await c.goto(f"file://{sys.argv[1]}/base.html?place=growth&site={site}&shot=1&detail=high&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>{for(const n of ['G1','G2','G3','G4','C1'])__fpf.room(n)}"); O[site]=await c.evaluate(JS,site); await c.close()
        await b.close()
    json.dump(O,open(sys.argv[2],"w"),indent=1)
    for s,v in O.items():
        for n,l in v.items(): print(s,n,[(h["room"],h["head_y"],h["soil_y"],h["above_m"]) for h in l])
asyncio.run(main())
