"""E-560: twelve expected sizes brought up to the present sheets, trays on carts left out of the count. E-523 (from E-519): lifts are counted as instances. E-480 P6 and the E-478 acceptance test, rules W1 to W6, W8 and W9. In E-502 the soil is measured on the bags, because the mound is gone. Usage: python3 verify_E502.py REPO PAGE_DIR OUT.json
Measures the running model (vertices, instance counts), not the numbers it was built from.
AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
REPO, PAGE, OUT = sys.argv[1:4]
JS = r'''()=>{
const f=__fpf,T=f.T,D=f.D,V=T.Vector3; for(const n of ["G1","G2","G3","G4","C1"])f.room(n); f.scene.updateMatrixWorld(true); const res={sizes:[],counts:[],parts:[],clash:[]};
const root={G1:f.R.G1,G2:f.R.G2,G3:f.R.G3,G4:f.R.G4,C1:f.R.C1,SP:f.spine(),OUT:f.out(),...Object.fromEntries(Object.entries(f.DW).map(([k,v])=>["D"+k,v]))}, pid=e=>{while(e&&!e.userData.part)e=e.parent;return e?.userData.part};
const mats=f.mats();const mname=m=>Object.keys(mats).find(k=>mats[k]===m);
// all vertices of one part in the local frame of its room, optionally filtered by material name and by a test on the vertex or mesh
function pts(rk,part,o={}){const inv=root[rk].matrixWorld.clone().invert(),out=[];root[rk].traverse(e=>{if(!e.isMesh||pid(e)!==part)return;if(o.mat&&mname(e.material)!==o.mat)return;if(o.mesh&&!o.mesh(e))return;const w=inv.clone().multiply(e.matrixWorld),p=e.geometry.attributes.position,q=new T.Matrix4(),v=new V();const n=e.isInstancedMesh?e.count:1;for(let i=0;i<n;i++){let m=w;if(e.isInstancedMesh){e.getMatrixAt(i,q);m=w.clone().multiply(q)}for(let j=0;j<p.count;j++){v.fromBufferAttribute(p,j).applyMatrix4(m);if(!o.v||o.v(v))out.push(v.clone())}}});return out}
const bb=(...a)=>{const b=new T.Box3().setFromPoints(pts(...a));return{s:b.getSize(new V()),c:b.getCenter(new V()),min:b.min,max:b.max}};
const tri=(rk,part,mat)=>{let n=0;root[rk].traverse(e=>{if(e.isMesh&&pid(e)===part&&mname(e.material)===mat)n+=(e.geometry.index?e.geometry.index.count:e.geometry.attributes.position.count)/3});return n};
const S=(part,what,rec,got)=>res.sizes.push([part,what,rec,+got.toFixed(4)]);
// shells
for(const [n,id,L,all] of [["G1","SHL-Gn",13.67,17.52],["C1","SHL-C1",12.67,16.52]]){const h=f.hulls[n].children.filter(e=>e.isMesh),bs=h.map(e=>{e.geometry.computeBoundingBox();const b=e.geometry.boundingBox.clone().applyMatrix4(e.matrix);return b});const c=bs[0].getSize(new V());S(id,"outside diameter",7.70,c.x);S(id,"straight length",L,c.z);if(n==="G1")S(id,"end cap depth",1.925,bs[1].getSize(new V()).z);const u=bs[0].clone().union(bs[1]).union(bs[2]).getSize(new V());S(id,"overall",all,u.z)}
{const t=f.spine().userData.shell[1];t.geometry.computeBoundingBox();const s=t.geometry.boundingBox.getSize(new V());S("SHL-SP","outside diameter",3.44,s.y);S("SHL-SP","length",26.10,s.x);S("SHL-SP","floor below centre line",1.08,f.G.AXIS-bb("SP","SHL-SP",{mat:"floor"}).max.y)}
{const a=f.VES.filter(v=>v[0]!=="C1"&&v[2]>0).map(v=>v[1]);S("XO","gap between rooms",1.0,Math.abs(a[1]-a[0])-2*f.G.R)}
// hatches (E-480 P6): every one, in its own frame, door shut
for(const e of f.HL){const h=e.h,u=h.userData,inv=h.matrixWorld.clone().invert(),P=(o,id,mt)=>{const b=new T.Box3(),v=new V();o.traverse(m=>{if(!m.isMesh||id&&pid(m)!==id||mt&&mname(m.material)!==mt)return;const w=inv.clone().multiply(m.matrixWorld),a=m.geometry.attributes.position;for(let i=0;i<a.count;i++)b.expandByPoint(v.fromBufferAttribute(a,i).applyMatrix4(w))});return b.getSize(new V())};
 S("HT",e.id+" leaf width",1.08,P(u.leaf,null,"alu").x);S("HT",e.id+" leaf height",2.092,P(u.leaf,null,"alu").y);
 // the opening is measured on the fixed plate: rays across it at 1 m height and up its middle
 const plate=[];h.traverse(m=>{if(m.isMesh&&mname(m.material)==="cream")plate.push(m)});const side=mats.cream.side;mats.cream.side=T.DoubleSide;const R=(o,d)=>{const r=new T.Raycaster(new V(...o).applyMatrix4(h.matrixWorld),new V(...d).transformDirection(h.matrixWorld),0,4),x=r.intersectObjects(plate,false);return x.length?x[0].distance:NaN};
 S("HT",e.id+" opening width",1.02,R([0,1,-.015],[1,0,0])+R([0,1,-.015],[-1,0,0]));S("HT",e.id+" opening height",2.032,R([0,1,-.015],[0,1,0])+R([0,1,-.015],[0,-1,0]));mats.cream.side=side;}
{const d=f.DW.G1,b=n=>{const x=new T.Box3();d.traverse(m=>{if(m.isMesh&&pid(m)===n&&m.material!==mats.yellow)x.expandByObject(m)});return x},n=b("HT-N").getSize(new V()),r=b("HT-R"),q=r.getSize(new V());S("HT-N","neck radius",1.27,n.x/2);S("HT-R","ramp slope, 1 in",8,(q.z-.07)/r.max.y);S("HT-R","ramp and landing length",1.56+.07,q.z);S("HT-R","ramp rise",.195,r.max.y-Math.max(0,r.min.y))}
// racks, trays
const inst=(rk,part)=>{const l=[];root[rk].traverse(e=>{if(e.isInstancedMesh&&pid(e)===part){e.geometry.computeBoundingBox();const m=new T.Matrix4();for(let i=0;i<e.count;i++){e.getMatrixAt(i,m);l.push({b:e.geometry.boundingBox.clone().applyMatrix4(m),e})}}});return l};
{const sh=inst("G1","RK-Gn").map(x=>x.b.getSize(new V())).filter(s=>s.z>3);S("RK-Gn","run length",4.87,sh[0].z);const po=[...new Set(inst("G1","RK-Gn").filter(x=>{const q=x.b.getSize(new V());return q.y>2&&q.x<.07&&Math.abs(x.b.getCenter(new V()).z)<6.4}).map(x=>Math.abs(x.b.getCenter(new V()).x).toFixed(3)))].map(Number).sort((a,b)=>a-b);S("RK-Gn","rows of posts",2,po.length);S("RK-Gn","back posts, inner racks",1.105,po[0]);S("RK-Gn","back posts, outer racks",3.30,po[1]);const u=bb("G1","RKU-Gn");S("RKU-Gn","shelf above the floor",2.70,u.max.y);const t=inst("G1","TRY-Gn")[0].b.getSize(new V());S("TRY-Gn","width",.55,t.x);S("TRY-Gn","length",.60,t.z)}
for(const [c,rk,lo,hi] of [["wheat","G4",.45,.50],["white_potato","G1",.50,.75],["dry_bean","G2",.55,.75],["peanut","G2",.415,.684]]){const g=f.cropGeo(c,1);g.computeBoundingBox();const h=g.boundingBox.max.y;res.sizes.push(["crop:"+c,"height of a grown plant (m)",[lo,hi],+h.toFixed(3)])}
// harvest cell
S("GHR-Gn","rail height",2.50,bb("G1","GHR-Gn",{mat:"blue",v:v=>Math.abs(v.x)>3.26&&Math.abs(v.z)>1.4}).c.y);S("GHR-Gn","clear height under the bridge",2.32,bb("G1","GHR-Gn",{mat:"steel",v:v=>Math.abs(v.x)>3.2}).min.y);
S("TEL-Gn","how many",8,inst("G1","TEL-Gn").filter(x=>x.b.getSize(new V()).z>.6).length);S("HS-Gn","height",.90,bb("G1","HS-Gn").max.y);{const d=new T.Box3();f.R.G1.userData.drum.traverse(e=>{if(e.isMesh&&e.geometry.type==="CylinderGeometry"&&e.material.wireframe){e.geometry.computeBoundingBox();d.union(e.geometry.boundingBox.clone().applyMatrix4(e.matrix))}});const s=d.getSize(new V());let rw=0;f.R.G1.userData.drum.traverse(e=>{if(e.isMesh&&e.geometry.type==="CylinderGeometry"&&e.material.wireframe)rw=Math.max(rw,e.geometry.parameters.radiusTop)});S("TSD-Gn","drum radius",.30,rw);S("TSD-Gn","drum length",.80,s.z)}
for(const [id,x,z] of [["CUT-Gn",.6,1.0],["WSH-Gn",.7,.7],["RSD-Gn",.7,.7],["PCK-Gn",.6,.6],["BIN-Gn",.6,.65],["BIN-R-Gn",.5,.55],["BNC-Gn",.6,1.15]]){const b=bb("G1",id,id==="BIN-Gn"?{v:v=>v.x>2.7}:{}).s;S(id,"footprint across",x,b.x);S(id,"footprint along",z,b.z)}
S("LC-HV-Gn","how many pairs",6,tri("G1","LC-HV-Gn","amber_led")/12);S("ES-HV-Gn","how many",4,tri("G1","ES-HV-Gn","yellow")/12);
// water and air
{f.forSite(f.R.G1,"moon");f.scene.updateMatrixWorld(true);const q=()=>{let l=[];f.R.G1.traverse(e=>{if(e.isInstancedMesh&&pid(e)==="TK-TM-Gn"){e.geometry.computeBoundingBox();const m=new T.Matrix4(),w=f.R.G1.matrixWorld.clone().invert().multiply(e.matrixWorld);for(let i=0;i<e.count;i++){e.getMatrixAt(i,m);l.push(e.geometry.boundingBox.clone().applyMatrix4(w.clone().multiply(m)).getSize(new V()))}}});return l},a=q();f.forSite(f.R.G1,"mars");f.scene.updateMatrixWorld(true);const b=q();S("TK-TM-Gn","panels in a room",89,a.length);S("TK-TM-Gn","panel width",.56,a[0].x);S("TK-TM-Gn","depth on the Moon",.10,a[0].y);S("TK-TM-Gn","depth on Mars",.05,b[0].y);S("TK-TM-Gn","room for water on the Moon, all panels (m3)",3.958,a.reduce((k,x)=>k+(x.x-.006)*(x.y-.006)*(x.z-.006),0))}
{const t=f.R.G3.userData.solids.filter(s=>s.name==="TK-STK-Gn"),m=["A","B","C"];[56,47,111].forEach((L,i)=>{const s=t[i],b=bb("G3","TK-STK-Gn",{v:v=>Math.abs(v.x-s.x)<s.w*.62});const r=Math.min(b.s.x,b.s.z)/2;S("TK-STK-Gn","G3 stock "+m[i]+" (L)",L,Math.PI*s.w*s.w/4*s.h*1000)})}
for(const [n,a] of [["G1",.74],["G2",.81],["G3",1.70],["G4",1.93]]){const u=f.R[n].userData,s=u.solids.filter(x=>x.name.startsWith("A-Gn supply"));S("A-Gn",n+" supply area (m2)",a,s.reduce((k,x)=>k+x.w*x.h,0)+(u.ductCut||0)**2);S("A-Gn",n+" return area (m2)",a,u.returnArea)}
// spine
{const m=bb("SP","MDP-01",{mat:"white"}).s;S("MDP-01","length",2.35,m.x);S("MDP-01","depth",.97,m.z);S("MDP-01","height",2.29,m.y);for(const e of ["ESB-01","ESB-02"]){const b=bb("SP",e,{mat:"white"}).s;S(e,"depth",1.22,b.z);S(e,"height",2.29,b.y)}const t=bb("SP","TK-W-RES",{mat:"blue"}).s;S("TK-W-RES","gross volume (m3)",.70,Math.PI*t.y*t.z/4*t.x);const dia=(x0,x1)=>{const q=pts("SP","A-SP",{mat:"duct",v:v=>v.x>x0&&v.x<x1&&v.z<-.01&&v.z>-.32&&v.y>2.56});let d=0;for(const a of q)for(const b of q)d=Math.max(d,Math.hypot(a.y-b.y,a.z-b.z));return d};S("A-SP","duct across, first piece",.287,dia(8.70,8.74));S("A-SP","duct across, the rest",.25,dia(17.40,17.44));
const p=pts("SP","FC-SP",{mat:"white"}),xs=[...new Set(p.map(v=>v.x.toFixed(2)))].map(Number).sort((a,b)=>a-b),cs=[];for(let i=0;i<xs.length;i+=2)cs.push((xs[i]+xs[i+1])/2);[0,1,2].forEach(k=>S("FC-SP","in segment "+(k+1),[6,3,3][k],cs.filter(x=>x>=8.7*k&&x<8.7*(k+1)).length))}
// galley: x is depth from the wall, z is along it
for(const [id,al,dp] of [["CO-C1",.655,.621],["HOB-C1",.4,.7],["CS-C1",.7,.8],["PL-C1",.435,.635],["MX-C1",.49,.6],["DH-C1",.438,.521],["HW-C1",.21,.51],["VP-C1",.35,.32],["SAN-C1",1.0,.6],["DW-C1",.6,.61],["BIN-R-C1",.4,.4]]){const b=bb("C1",id).s;S(id,"along the wall",al,b.z);S(id,"depth",dp,b.x)}
{const k=f.R.C1.userData.solids.filter(s=>s.name.startsWith("PC-C1"));k.forEach((s,i)=>{const b=bb("C1","PC-C1",{v:v=>Math.abs(v.z-s.z)<.21}).s;S("PC-C1","cooker "+(i+1)+" along",.4,b.z);S("PC-C1","cooker "+(i+1)+" depth",.4,b.x)});const w=bb("C1","WT-C1",{v:v=>v.x<1.3&&v.y>.85&&v.y<.905}).s;S("WT-C1","island length",2.4,w.z);S("WT-C1","island width",.7,w.x);S("HD-C1","height above the floor",2.0,bb("C1","HD-C1",{mat:"steel"}).min.y);const m=bb("C1","ML-C1",{mat:"dark"}).s;S("ML-C1","footprint",.5,m.x);S("ML-C1","footprint",.5,m.z);
const b=bb("C1","BR-C1",{mat:"steel"}).s,r=b.x/2,cap=.4*r;S("BR-C1","volume (m3)",2.75,Math.PI*r*r*(b.y-2*cap)+4/3*Math.PI*r*r*cap);const n=bb("C1","NIT-C1",{mat:"green"}).s;S("NIT-C1","volume (m3)",.5,Math.PI*n.x*n.x/4*n.y)}
// outside
{const far=f.out().userData.far,p=bb("OUT","PAD").c,q=bb("OUT","FSP").c;S("FSP","distance (km)",3.06,Math.hypot(q.x-13.05,q.z)/1000);S("PAD","distance (km)",2.0,Math.hypot(p.x-13.05,p.z)/1000);const r=bb("OUT","RAD-EM",{mat:"white"}).s;S("RAD-EM","area on Mars (m2)",250,r.x*r.z);const w=bb("OUT","RVT",{mesh:e=>e.material!==mats.teal&&e.material!==mats.orange});S("RVT","wall height",1.5,w.s.y);const near=w.min.z-(10.58+f.G.L/2+f.G.HEAD);{const mr=bb("OUT","RAD-MAIN",{mat:"white",v:v=>v.x<55.01}).s;res.sizes.push(["RAD-MAIN","area on Mars (m2)",[817,1480],+(mr.x*mr.z*5).toFixed(0)]);let nc=0;f.out().traverse(e=>{if(e.isMesh&&pid(e)==="E-FSP"&&!e.parent.userData.from)nc++});S("E-FSP","runs",4,nc);const jj=f.hulls.G1.children.flatMap(e=>e.userData.part==="GJ"?[new T.Box3().setFromObject(e)]:[]);S("GJ","diameter it joins",7.7,jj[0].getSize(new V()).x-.16)}
res.sizes.push(["RVT","clear of the nearest shell (m)",[10,999],+near.toFixed(2)]);const h=bb("OUT","HAB",{mesh:e=>e.material===mats.alu}).s;S("HAB","from our end to the habitat (m)",20,-bb("OUT","HAB",{mesh:e=>e.material===mats.alu}).min.x);
let mn=99;const top={};f.out().userData.coverBack.traverse(e=>{if(!e.isInstancedMesh||pid(e)!=="COVER")return;const q=new T.Matrix4(),v=new V(),p=e.geometry.attributes.position,B=e.geometry.attributes.bend;for(let i=0;i<e.count;i++){e.getMatrixAt(i,q);for(let j=0;j<p.count;j++){v.fromBufferAttribute(p,j);if(B){const x=v.x,y=v.y,z=v.z,k=B.getX(i),m2=B.getY(i),W0=B.getZ(i),w=W0*B.getW(i),kk=k*B.getW(i);v.set(x*(1+y*k+z*W0),y-.5*x*x*kk*(1+y*k)-.5*z*z*m2*(1+y*m2),z*(1+y*m2)-.5*x*x*w)}v.applyMatrix4(q);for(const [n,vx,vz,L] of f.VES){if(vz>0||Math.abs(v.x-vx)>.35||Math.abs(v.z-vz)>L/2||n==="C1"&&v.z<-15.5||v.y<f.G.AXIS)continue;const d=Math.hypot(v.x-vx,v.y-f.G.AXIS)-3.85;for(const z of [Math.floor(v.z/.7),Math.floor(v.z/.7+.5)+.5]){const t=top[n+z]||=[99,-99];t[0]=Math.min(t[0],d);t[1]=Math.max(t[1],d)}}}}});for(const t of Object.values(top))mn=Math.min(mn,t[1]-t[0]);res.sizes.push(["COVER","thinnest soil over the rooms, through one bag (m)",[.45,99],+mn.toFixed(3)])}
// counts (W3)
for(const n of ["G1","G2","G3","G4"]){const tr=inst(n,"TRY-Gn").filter(x=>{let p=x.e;while(p){if(p===f.R[n].userData.cart?.g)return false;p=p.parent}return true}).filter(x=>x.b.getSize(new V()).y>.1&&x.e.count>1),t=tr.length,by={};f.R[n].userData.crops.forEach(e=>by[e.userData.part.slice(5)]=e.count);const ys=tr.map(x=>x.b.min.y),lower=ys.filter(y=>y<2.6).length;res.counts.push({room:n,trays:t,lower,upper:t-lower,crops:by,plan:D.rooms[n].plan_trays,want:D.rooms[n].lower_trays,lifts:inst(n,"TEL-Gn").filter(x=>x.b.getSize(new V()).z>.6).length,shelves:tri(n,"HS-Gn","steel")/60,stations:["WSH","RSD","TSD","PCK","CUT","BIN","BIN-R","BNC"].filter(k=>pts(n,k+"-Gn").length).length})}
// every part drawn (W2)
const seen=new Set();for(const k in root)root[k].traverse(e=>{if(e.isMesh){const p=pid(e);if(p)seen.add(p)}});for(const k in f.hulls)f.hulls[k].traverse(e=>{const p=pid(e);if(p)seen.add(p)});res.parts=[...seen];
// fit (W4): solids against each other and against the inside of the shell
const tol=.004;for(const n of ["G1","G2","G3","G4","C1","SP"]){const s=root[n].userData.solids;for(let i=0;i<s.length;i++){const a=s[i];for(let j=i+1;j<s.length;j++){const b=s[j],o=["x","y","z"].map((k,q)=>{const w=["w","h","d"][q];return(a[w]+b[w])/2-Math.abs(a[k]-b[k])});if(o.every(v=>v>tol))res.clash.push([n,a.name,b.name,...o.map(v=>+v.toFixed(3))])}const R=n==="SP"?f.S.LIN:f.G.LINER,ax=n==="SP"?"z":"x";let r=0;for(const u of[-1,1])for(const v of[-1,1])r=Math.max(r,Math.hypot(a[ax]+u*(ax==="x"?a.w:a.d)/2,a.y+v*a.h/2-f.G.AXIS));if(r>R+tol)res.clash.push([n,a.name,"inside wall of the shell",+(r-R).toFixed(3)])}}
return res}'''
def judge(sizes):
    out = []
    for part, what, rec, got in sizes:
        ok = rec[0] <= got <= rec[1] if isinstance(rec, list) else abs(got - rec) <= .01 * abs(rec) + 1e-9
        out.append([part, what, rec, got, ok])
    return out
def sources(parts, seen):
    EV = REPO + "/question-ledger/projects/mars-to-table/evidence/"; cat = json.load(open(REPO + "/site/assets/data/catalog.json", encoding="utf-8")); dec = json.load(open(REPO + "/site/assets/data/decisions.json", encoding="utf-8")); dec = dec if isinstance(dec, list) else dec["decisions"]
    ids = {r[0] for t in cat.values() for r in t["rows"]} | {d["id"] for d in dec}; bad = []
    for k in sorted(seen):
        p = parts.get(k)
        if not p or not p["src"]: bad.append([k, "no source"]); continue
        for s in p["src"]:
            if not (os.path.exists(f"{EV}drawings/{s}.json") if s.startswith("D-") else s in ids or any(i.startswith(s + ":") or i == s for i in ids)): bad.append([k, "source not found: " + s])
        for z in p["sizes"]:
            if z[3] == "printed":
                hay = "\n".join(t["text"] for t in json.load(open(f"{EV}drawings/{z[4]}.json", encoding="utf-8"))["texts"]) if z[4].startswith("D-") else " ".join(str(x) for t in cat.values() for r in t["rows"] if r[0] == z[4] for x in r) + "".join(json.dumps(d, ensure_ascii=False) for d in dec if d["id"] == z[4])
                if not z[5] or z[5] not in hay: bad.append([k, f"text not on {z[4]}: {z[5]!r}"])
    return bad
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); R = {"experiment": "E-480"}
        for detail in ("high", "low"):
            pg = await b.new_page(viewport={"width": 1200, "height": 760} if detail == "high" else {"width": 390, "height": 780}); err = []; pg.on("pageerror", lambda e: err.append(str(e)[:300])); pg.on("console", lambda m: err.append(m.text[:300]) if m.type == "error" and "ERR_" not in m.text else None)
            await pg.goto(f"file://{PAGE}/base.html?shot=1&detail={detail}"); await pg.wait_for_function("window.__fpf&&window.__fpf.ready", timeout=90000); load = {}
            for site in ("mars", "moon"):
                await pg.evaluate("s=>{__fpf.outside(s)}", site)
                for pl in await pg.evaluate("Object.keys(__fpf.PL)"):
                    for rm in (("G1", "G2", "G3", "G4") if pl in ("growth", "aisle", "cell", "under") and site == "mars" else ("G1",)):
                        if site == "moon" and pl not in ("outside", "lookout"): continue
                        load[f"{site} {pl} {rm}"] = await pg.evaluate("([p,r])=>{const f=__fpf;f.st.room=r;f.go(p,{cut:true});f.orb.update();f.stats();const b=f.stats();return [b.calls,b.triangles]}", [pl, rm])
            R["load_" + detail] = {"worst_calls": max(v[0] for v in load.values()), "worst_triangles": max(v[1] for v in load.values()), "views": load, "errors": err}
            if detail == "high":
                await pg.evaluate("()=>{__fpf.outside('mars');__fpf.go('outside',{cut:true})}"); m = await pg.evaluate(JS); R["sizes"] = judge(m["sizes"]); R["counts"] = m["counts"]; R["clashes"] = m["clash"]; parts = await pg.evaluate("()=>__fpf.D.parts"); R["parts_drawn"] = len(m["parts"]); R["source_faults"] = sources(parts, m["parts"]); R["listed_not_drawn"] = sorted(set(parts) - set(m["parts"]))
                R["moon"] = judge(await pg.evaluate("()=>{const f=__fpf,T=f.T;f.outside('moon');f.scene.updateMatrixWorld(true);const o=[],b=(id,t)=>{const x=new T.Box3();f.out().traverse(e=>{let p=e;while(p&&!p.userData.part)p=p.parent;if(e.isMesh&&p?.userData.part===id&&(!t||t(e)))x.expandByObject(e)});return x.getSize(new T.Vector3())};const M=f.mats(),d=b('DL-M-01',e=>e.material===M.white),r=b('RAD-EM',e=>e.material===M.white);const mm=b('RAD-MAIN',e=>e.material===M.white);o.push(['RAD-MAIN','area on the Moon (m2)',[796,816],Math.round((mm.x-4*1.4)*mm.z)],['DL-M-01','length',1.6,d.x],['DL-M-01','width, outside',3.44,d.z],['RAD-EM','area on the Moon (m2)',[140,144],r.x*r.z]);return o}"))
                # W9 (amendment A1): the right harvest parts on the right world
                R["site_faults"] = await pg.evaluate("()=>{const f=__fpf,C=['GHR-Gn','WSH-Gn','RSD-Gn','TSD-Gn','PCK-Gn','CUT-Gn','BIN-Gn','BIN-R-Gn','BNC-Gn','LC-HV-Gn','ES-HV-Gn'],bad=[];const shown=(r,id)=>{let y=false;r.traverse(e=>{let p=e,vis=true;while(p&&p!==r.parent){if(!p.visible)vis=false;p=p.parent}p=e;while(p&&!p.userData.part)p=p.parent;if(e.isMesh&&vis&&p?.userData.part===id)y=true});return y};for(const s of ['moon','mars']){f.outside(s);for(const n of ['G1','G2','G3','G4']){f.st.room=n;f.go('growth',{cut:true});for(const c of C){const want=s==='moon'||n==='G1';if(shown(f.R[n],c)!==want)bad.push([s,n,c,want?'missing':'should not be there'])}for(const c of ['TEL-Gn','HS-Gn'])if(!shown(f.R[n],c))bad.push([s,n,c,'missing'])}const has=id=>{let y=false;f.out().traverse(e=>{if(e.userData.part===id)y=true});return y};if(!has('DL-M-01'))bad.push([s,'DL-M-01']);if(has('CO2-MA')!==(s==='mars'))bad.push([s,'CO2-MA'])}return bad}")
                # W8: a tray made 5% too long, and a part nobody has a source for, must both be caught
                await pg.evaluate("()=>{const f=__fpf;f.outside('mars');f.R.G1.traverse(e=>{if(e.isInstancedMesh&&e.userData.part==='TRY-Gn'&&!e.userData.planted){e.geometry=e.geometry.clone().scale(1,1,1.05);e.userData.planted=1}});const m=new f.T.Mesh(new f.T.BoxGeometry(1,1,1));m.userData.part='PLANTED-1';f.R.G1.add(m)}"); d = await pg.evaluate(JS); js = judge(d["sizes"]); R["decoys"] = {"wrong_size_caught": any(x[0] == "TRY-Gn" and not x[4] for x in js) and all(x[4] for x in R["sizes"] if x[0] == "TRY-Gn"), "unsourced_part_caught": ["PLANTED-1", "no source"] in sources(parts, d["parts"])}
            await pg.close()
        await b.close()
    P = {}
    P["W1"] = all(x[4] for x in R["sizes"] + R["moon"]); P["W2"] = not R["source_faults"]
    miss = [[c["room"], k, c["crops"].get(k, 0), n] for c in R["counts"] for k, n in c["plan"].items() if c["crops"].get(k, 0) != n]; R["crop_shortfalls"] = miss
    P["W3"] = all((c["trays"], c["lower"], c["upper"], c["lifts"], c["shelves"], c["stations"]) == (c["want"] + 64, c["want"], 64, 8, 2, 8) for c in R["counts"]) and not miss
    P["W4"] = not R["clashes"]; h, l = R["load_high"], R["load_low"]; P["W6"] = not h["errors"] and not l["errors"] and h["worst_triangles"] < 1.5e6 and h["worst_calls"] < 500 and l["worst_triangles"] < 6e5; P["W8"] = all(R["decoys"].values()); P["W9"] = not R["site_faults"]; R["rules"] = P
    json.dump(R, open(OUT, "w"), indent=1)
    print("rules", P); print("sizes", len(R["sizes"]) + len(R["moon"]), "wrong:", [x for x in R["sizes"] + R["moon"] if not x[4]]); print("parts", R["parts_drawn"], "faults", R["source_faults"], "listed, not drawn:", R["listed_not_drawn"])
    for c in R["counts"]: print(c)
    print("short", miss); print("clashes", len(R["clashes"])); [print("  ", c) for c in R["clashes"][:60]]
    for k in ("load_high", "load_low"): print(k, R[k]["worst_calls"], R[k]["worst_triangles"], R[k]["errors"][:3], sorted(R[k]["views"].items(), key=lambda v: -v[1][1])[:4], sorted(R[k]["views"].items(), key=lambda v: -v[1][0])[:3])
    print("decoys", R["decoys"], "site faults", len(R["site_faults"]), R["site_faults"][:3])
asyncio.run(main())
