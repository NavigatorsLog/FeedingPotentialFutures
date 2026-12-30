"""E-528 version: bags drape round the curve, and the last step shows the finished base. E-502: does the 3D walkthrough show the soil plan of D-802? Measures the running model (vertices and instances). Usage: python3 soil_check_E502.py PAGE_DIR OUT.json
AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS = r'''()=>{const f=__fpf,T=f.T,V=T.Vector3,out={};f.stage(7,{cut:true});const g=f.stage3();g.updateMatrixWorld(true);const A=f.G.AXIS,R=f.G.R,HD=f.G.HEAD,GY=f.GY,VS=f.VES.filter(v=>["C1","G1","G2"].includes(v[0]));
const pid=e=>{while(e&&!e.userData.part)e=e.parent;return e?.userData.part},vis=e=>{while(e){if(!e.visible)return false;e=e.parent}return true};
const pts=(root,id,fn,test)=>{root.traverse(e=>{if(!e.isMesh||pid(e)!==id||test&&!test(e))return;const p=e.geometry.attributes.position,n=e.isInstancedMesh?e.count:1,q=new T.Matrix4(),v=new V();for(let i=0;i<n;i++){let m=e.matrixWorld;if(e.isInstancedMesh){e.getMatrixAt(i,q);m=e.matrixWorld.clone().multiply(q)}const B=e.geometry.attributes.bend,cp=e.material.clippingPlanes||[];for(let j=0;j<p.count;j++){v.fromBufferAttribute(p,j);if(B){const x=v.x,y=v.y,z=v.z,k=B.getX(i),m2=B.getY(i),W0=B.getZ(i),w=B.getZ(i)*B.getW(i),kk=k*B.getW(i);v.set(x*(1+y*k+z*W0),y-.5*x*x*kk*(1+y*k)-.5*z*z*m2*(1+y*m2),z*(1+y*m2)-.5*x*x*w)}v.applyMatrix4(m);if(cp.some(q=>q.distanceToPoint(v)<0))continue;fn(v,e,i)}}})};
// how far a point is outside the straight part of a room's shell (m); along the room only
const off=(v,o,m=0)=>Math.abs(v.z-o[2])<=o[3]/2-m?Math.hypot(v.x-o[1],v.y-A)-R:null;
const G1=VS.find(v=>v[0]==="G1");
// bed: width where it meets the shell
{const w=[];pts(g,"BED",v=>{if(Math.abs(v.x-G1[1])<4.4&&Math.abs(v.z-G1[2])<G1[3]/2+.1&&v.y>GY+.9)w.push(v.x)});out.bed_width=w.length?Math.max(...w)-Math.min(...w):0}
// bags inside any shell, or nearer than the deck on the Moon. Ellipsoid test on the domed ends
{let worst=9,crown=0,n=0,inside=0,below=9;const seen={};pts(g,"COVER",(v,e,i)=>{n++;for(const o of VS){const dz=Math.max(0,Math.abs(v.z-o[2])-o[3]/2);let d;if(dz===0)d=Math.hypot(v.x-o[1],v.y-A)-R;else{const x=v.x-o[1],y=v.y-A,k=Math.hypot(x/R,y/R,dz/HD);d=(k-1)*k/Math.hypot(x/R/R,y/R/R,dz/HD/HD)}if(d<worst)worst=d;if(d<0)seen[e.uuid+i]=1;}
 const d=off(v,G1,1);if(d!==null&&Math.abs(v.x-G1[1])<.5&&v.y>A&&d>crown)crown=d;if(d!==null&&Math.abs(v.x-G1[1])<.5&&v.y>A&&d<below)below=d});out.bag_nearest=worst;out.bags_inside=Object.keys(seen).length;out.crown_thickness=crown-below}
// deck
{let lo=9,hi=0,n=0;pts(g,"DECK",v=>{const d=off(v,G1,.2);if(d===null||v.y<A||Math.abs(v.x-G1[1])>4.3)return;n++;lo=Math.min(lo,d);hi=Math.max(hi,d)},e=>e.geometry.type==="CylinderGeometry"&&!e.isInstancedMesh);out.deck_sheet=n?[lo,hi]:null;
 const P=[];g.traverse(e=>{if(e.isInstancedMesh&&pid(e)==="DECK"){const q=new T.Matrix4(),v=new V();e.geometry.computeBoundingBox();out.post_h=e.geometry.boundingBox.max.y-e.geometry.boundingBox.min.y;for(let i=0;i<e.count;i++){e.getMatrixAt(i,q);v.setFromMatrixPosition(e.matrixWorld.clone().multiply(q));if(Math.abs(v.x-G1[1])<.05&&Math.abs(v.z-G1[2])<G1[3]/2+.01&&v.y>A)P.push(v.z)}}});const z=[...new Set(P.map(x=>+x.toFixed(2)))].sort((a,b)=>a-b);out.post_step=z.length>1?(z.at(-1)-z[0])/(z.length-1):null}
out.site=location.search;out.days=f.stages.map(s=>s[0]);out.steps=f.stages.length;
// the step before the last: nothing of G1's outer half
f.stage(f.stages.length-2,{cut:true});f.scene.updateMatrixWorld(true);{let n=0;for(const id of ["BED","COVER","DECK","INSUL","SHL-Gn","RK-Gn"])pts(f.scene,id,v=>{if(v.z>G1[2]+.75&&Math.abs(v.x-G1[1])<5&&v.z<G1[2]+12)n++},vis);out.outer_half_left=n}
// outside view: bags, not a mound; and the Lookout's window sees out
f.go("outside",{cut:true});const u=f.out().userData;let k=0;u.coverBack.traverse(e=>{if(e.isInstancedMesh)k+=e.count});u.coverFront.traverse(e=>{if(e.isInstancedMesh)k+=e.count});out.outside_bags=k;
{let n=0;for(const r of [g,u.coverBack])pts(r,"COVER",v=>{if(v.z<-17.6&&Math.abs(v.x-4.35)<.75&&v.y>A-1.0&&v.y<A+1.0)n++});out.lookout_blocked=n}
return out}'''
async def main():
    page, outf = sys.argv[1:3]; R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        for site in ("mars", "moon"):
            c = await b.new_page(viewport={"width": 900, "height": 600}); err = []; c.on("pageerror", lambda e: err.append(str(e)[:200]))
            await c.goto(f"file://{page}/base.html?place=build&stage=7&site={site}&shot=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); R[site] = await c.evaluate(JS); R[site]["errors"] = err; await c.close()
        await b.close()
    D = [20, 66, 78, 98, 136, 151, 229, 269]; want = [D[0]] + [d + 14 for d in D[1:]] + [283, "Later"]; m, o = R["mars"], R["moon"]; near = lambda x, y, t: x is not None and abs(x - y) <= t
    P = {"R1 bed 6.00 m, both worlds": near(m["bed_width"], 6, .02) and near(o["bed_width"], 6, .02), "R1 posts 0.15 m tall, 1.0 m apart": near(o.get("post_h"), .15, .02) and near(o["post_step"], 1, .1), "R1 deck 0.15 to 0.215 m off the shell": bool(o["deck_sheet"]) and o["deck_sheet"][0] >= .15 - .001 and o["deck_sheet"][1] <= .216,
         "R1 no bag inside a shell": m["bag_nearest"] >= 0 and o["bag_nearest"] >= .215 - .02, "R1 soil at least 0.45 m over the crown": min(m["crown_thickness"], o["crown_thickness"]) >= .45, "R2 deck on the Moon only": m["deck_sheet"] is None and bool(o["deck_sheet"]),
         "R3 ten steps, the ninth cut open": m["steps"] == 10 and m["outer_half_left"] == 0 and o["outer_half_left"] == 0, "R3 days": m["days"] == want, "outside view uses bags": m["outside_bags"] > 1000 and o["outside_bags"] > 1000, "the Lookout sees out": m["lookout_blocked"] == 0 and o["lookout_blocked"] == 0, "no page errors": not m["errors"] and not o["errors"]}
    json.dump(dict(rules=P, ALL=all(P.values()), measured=R), open(outf, "w"), indent=1); print(json.dumps(P, indent=1)); print("ALL" if all(P.values()) else "NOT ALL"); [print(s, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in R[s].items()}) for s in R]
asyncio.run(main())
