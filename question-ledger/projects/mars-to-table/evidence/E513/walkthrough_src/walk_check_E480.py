"""E-480 P1 to P5: does the walk cross anything solid? Usage: python3 walk_check_E480.py PAGE_DIR OUT.json
AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r'''()=>{const f=__fpf,T=f.T,out={cross:[],doors:[],legs:[],swing:[],shut:[],closed:null}; f.ren.setAnimationLoop(null); f.ren.render=()=>{}; f.go("spine",{cut:true}); f.setWalk(true); const p=f.cam.position, isNew=!!f.hatches;
for(const n of ["C1","G1","G2","G3","G4"])f.room(n); f.scene.updateMatrixWorld(true);
const pid=e=>{while(e&&!e.userData.part)e=e.parent;return e?.userData.part||"?"}, vis=e=>{while(e){if(!e.visible)return false;e=e.parent}return true};
const skip=i=>/^crop:|CREW/.test(i), ray=new T.Raycaster(); const sides=new Set(); f.scene.traverse(e=>{if(e.isMesh){for(const m of [].concat(e.material))if(m.side!==T.DoubleSide){sides.add(m)}}}); const real=new Map(); for(const m of sides)real.set(m,m.side);
const cast=(a,b,near)=>{const d=b.clone().sub(a),l=d.length(); if(l<1e-6)return[]; ray.set(a,d.divideScalar(l)); ray.near=0; ray.far=l; for(const m of sides)m.side=T.DoubleSide; const list=[]; f.scene.traverse(e=>{if(e.isMesh&&vis(e)&&!skip(pid(e)))list.push(e)}); const h=ray.intersectObjects(list,false); for(const [m,s] of real)m.side=s; return h.map(x=>{last=x.point; return pid(x.object)})}; let last=null;
const V=T.Vector3; const foot=()=>p.y-1.62;
const rays=(a,b)=>{const d=b.clone().sub(a); d.y=0; if(d.lengthSq()<1e-9)return; d.normalize(); const s=new V(-d.z,0,d.x); for(const h of [.5,1.1,1.6])for(const o of [-.2,0,.2]){const A=a.clone().addScaledVector(s,o),B=b.clone().addScaledVector(s,o); A.y=a.y-1.62+h; B.y=b.y-1.62+h; for(const q of cast(A,B))out.cross.push([q,+b.x.toFixed(2),+b.z.toFixed(2),h,o])}};
const tick=()=>{f.step(1/30); f.drive&&f.drive(1/30); !f.drive&&f.doorsT&&f.doorsT(1/30); f.scene.updateMatrixWorld(true)};
let planes=[];
const go=(tx,tz,max=1500)=>{let n=0,a=p.clone(),m=0; f.keys.KeyW=1; while(Math.hypot(p.x-tx,p.z-tz)>.12&&n++<max){f.aim(Math.atan2(p.x-tx,p.z-tz),0); const c=p.clone(); tick(); if(isNew)for(const h of f.hatches()){const u=h.world, s0=(c.x-u.x)*u.nx+(c.z-u.z)*u.nz, s1=(p.x-u.x)*u.nx+(p.z-u.z)*u.nz, lat=Math.abs((p.x-u.x)*u.nz-(p.z-u.z)*u.nx); if(s0*s1<0&&lat<1)out.doors.push([h.id,+h.angle().toFixed(1)])} if(p.distanceTo(a)>.1){rays(a,p); a=p.clone()}} rays(a,p); f.keys.KeyW=0; const ok=Math.hypot(p.x-tx,p.z-tz)<.13; return ok};
const wait=s=>{for(let i=0;i<s*30;i++)tick()};
const open=id=>{if(!isNew){wait(1.5);return} const h=f.hatches().find(x=>x.id===id); h.ask(); wait(4.5)};
const leg=(n,x,z)=>out.legs.push([n,go(x,z),+p.x.toFixed(2),+p.z.toFixed(2),f.zone.n||"spine"]);
const W=(n,x,z)=>{const v=f.R[n].localToWorld(f.V(x,0,z));return [v.x,v.z]};
const D={C1:[4.35,-1],G1:[4.35,1],G2:[13.05,-1],G3:[13.05,1],G4:[21.75,-1]};
// P4: walk at a shut door first
if(isNew){leg("to hatch HT-SP-02 from segment 2",9.6,-.1); f.aim(Math.PI/2,0); const x0=p.x; f.keys.KeyW=1; for(let i=0;i<150;i++)tick(); f.keys.KeyW=0; out.shut.push(["HT-SP-02 closed, walked at for 5 s",+p.x.toFixed(2),p.x>8.7])}
leg("near HT-SP-02",10.2,-.1); open("HT-SP-02"); leg("through HT-SP-02",7.7,-.25); leg("past ESB-01",7.2,-.6); leg("past ESB-01 b",5.2,-.6); 
for(const n of ["G1","C1"]){const [x,s]=D[n]; leg("before "+n,x-.05,-s*.35); open("HT-"+n+"-01"); leg("into "+n,x,s*3.6); leg("in "+n,...W(n,0,-6.0)); wait(1.5);
 if(n==="C1"){leg("C1 hall",...W("C1",-.1,4.9)); leg("C1 far",...W("C1",0,6.2)); open("HT-LK-01"); leg("Lookout",...W("C1",0,10.2)); wait(8); open("HT-LK-01"); leg("back",...W("C1",0,6.0)); leg("C1 hall 2",...W("C1",-.1,4.9)); leg("C1 hall 3",...W("C1",-.1,-5.0)); leg("C1 door",...W("C1",0,-6.3))}
 wait(6); leg("to door "+n,x,s*3.3); open("HT-"+n+"-01"); leg("out of "+n,x-.05,-s*.35); wait(8)}
leg("past ESB-01 again",5.2,-.6); leg("to HT-SP-02 again",7.2,-.60); leg("near",7.85,-.2); open("HT-SP-02"); leg("into segment 2",10.2,-.25);
for(const n of ["G2","G3"]){const [x,s]=D[n]; leg("before "+n,x-.05,-s*.35); open("HT-"+n+"-01"); leg("into "+n,x,s*3.6); leg("in "+n,...W(n,0,-6.0)); wait(8); leg("to door "+n,x,s*3.3); open("HT-"+n+"-01"); leg("out of "+n,x-.05,-s*.35); wait(8)}
leg("near HT-SP-03",15.9,-.3); open("HT-SP-03"); leg("into segment 3",19.0,-.3); {const n="G4",[x,s]=D[n]; leg("before G4",x-.05,-s*.35); open("HT-G4-01"); leg("into G4",x,s*3.6); leg("to door G4",x,s*3.3); wait(7); open("HT-G4-01"); leg("out of G4",x-.05,-s*.35)} wait(12);
// wander at random in the corridor and in every room: still nothing may be crossed
if(isNew){let sd=7; const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647}; out.wander=[]; const starts=[["spine",12,0,S=>null],["spine",5,-.4],["spine",20,0],...["G1","G2","G3","G4"].map(n=>[n,...W(n,0,-5)]),["C1",...W("C1",-.1,0)]]; for(const [n,x,z] of starts){f.zone.n=n==="spine"?null:n; f.st.place=n==="spine"?"spine":n==="C1"?"commons":"growth"; if(n[0]==="G")f.st.room=n; f.show(f.st.place); p.set(x,(n==="spine"?f.S.FLOOR:0)+1.62,z); const c0=out.cross.length; let h=0,a=p.clone(),far=0; f.keys.KeyW=1; for(let i=0;i<1800;i++){if(i%25===0)h=rnd()*6.283; f.aim(h,0); tick(); far=Math.max(far,Math.hypot(p.x-x,p.z-z)); if(p.distanceTo(a)>.1){rays(a,p);a=p.clone()}} f.keys.KeyW=0; out.wander.push([n,+far.toFixed(1),out.cross.length-c0])}}
if(isNew){wait(12);out.closed=f.hatches().map(h=>[h.id,+h.angle().toFixed(1)]);
 // P3: swing every leaf and look for anything in its way
 for(const k in f.R)f.R[k].visible=true; f.spine().visible=true; for(const k in f.DW)f.DW[k].visible=true; f.scene.updateMatrixWorld(true);
 for(const h of f.hatches()){const hit=new Set(),L=h.leafPoints(); for(let a=0;a<90;a+=5){h.pose(a); f.scene.updateMatrixWorld(true); const A=L.map(q=>h.toWorld(q)); h.pose(a+5); f.scene.updateMatrixWorld(true); const B=L.map(q=>h.toWorld(q)); h.pose(0); f.scene.updateMatrixWorld(true); h.hide(true); A.forEach((v,i)=>{for(const q of cast(v,B[i]))hit.add(q+' at '+h.toWorld?q+' '+last.toArray().map(c=>c.toFixed(2)):q)}); h.hide(false)} h.pose(0); out.swing.push([h.id,[...hit]])}}
return out}'''
async def main():
    page,o=sys.argv[1:3]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":900,"height":600}); er=[]; pg.on("pageerror",lambda e:er.append(str(e)[:300]))
        await pg.goto(f"file://{page}/base.html?shot=1&detail=low"); await pg.wait_for_function("window.__fpf&&window.__fpf.ready",timeout=90000)
        r=await pg.evaluate(JS); await b.close()
    s={}
    for q,*_ in r["cross"]: s[q]=s.get(q,0)+1
    r["crossed_parts"]=s; r["errors"]=er
    r["P1"]=not r["cross"] and all(l[1] for l in r["legs"]); r["P2"]=bool(r["doors"]) and all(a>=80 for _,a in r["doors"]); r["P3"]=bool(r["swing"]) and not any(h for _,h in r["swing"]); r["P4"]=bool(r["shut"]) and all(x[2] for x in r["shut"]); r["P5"]=bool(r["closed"]) and all(a<.5 for _,a in r["closed"])
    json.dump(r,open(o,"w"),indent=1); print({k:r[k] for k in("P1","P2","P3","P4","P5")},"crossed:",s,"errors:",er); print("first:",r["cross"][:12]); print("legs not reached:",[l for l in r["legs"] if not l[1]]); print("doors:",r["doors"]); print("swing:",r["swing"]); print("wander:",r.get("wander")); print("closed:",r["closed"],r["shut"])
asyncio.run(main())
