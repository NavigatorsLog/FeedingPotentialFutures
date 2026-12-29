"""E-513: take the running walkthrough's own triangles out of the page. Usage: python3 dump_model.py PAGE_DIR OUT_DIR
Every room with a robot (as on the Moon), the commons, the corridor and the outside. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, json, os, sys
import numpy as np
from playwright.async_api import async_playwright
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]; os.makedirs(OUT, exist_ok=True)
JS = r'''(what)=>{const f=__fpf,T=f.T;if(!window.__mt){window.__mt=new Map(Object.entries(f.mats()).map(([k,v])=>[v,k]))}
const g=what==="SP"?f.spine():what==="OUT"?f.out():f.R[what];g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),out=[],u=g.userData.gantry,carry=g.userData.carry;
const under=(e,r)=>{while(e){if(e===r)return true;e=e.parent}return false},shown=e=>{while(e&&e!==g){if(!e.visible)return false;e=e.parent}return true};
g.traverse(e=>{if(!e.isMesh||!shown(e))return;let p=e;while(p&&!p.userData.part)p=p.parent;const part=p?.userData.part||"";if(e===carry?.userData.crop||part.startsWith("crop:")||part==="CREW"||e.material.isShaderMaterial||e.material.isSpriteMaterial)return;
 const move=u?(under(e,u.arm)?"arm":under(e,u.carriage)?"carriage":under(e,u.bridge)?"bridge":under(e,carry)?"tray":""):"";
 const a=e.geometry.attributes.position,ix=e.geometry.index,n=ix?ix.count:a.count,c=e.isInstancedMesh?e.count:1,o=new Float32Array(n*3*c),v=new T.Vector3(),m=new T.Matrix4(),q=new T.Matrix4();let k=0;
 for(let i=0;i<c;i++){m.multiplyMatrices(inv,e.matrixWorld);if(e.isInstancedMesh){e.getMatrixAt(i,q);m.multiply(q)}for(let j=0;j<n;j++){v.fromBufferAttribute(a,ix?ix.getX(j):j).applyMatrix4(m);o[k++]=v.x;o[k++]=v.y;o[k++]=v.z}}
 const sti=u&&u.stages?u.stages.findIndex(q=>under(e,q)):-1;const mt=Array.isArray(e.material)?e.material[0]:e.material;let s="";const b=new Uint8Array(o.buffer);for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode.apply(null,b.subarray(i,i+32768));
 out.push({part,move,stage:sti<0?null:sti,mat:(window.__mt.get(mt)||"own:"+mt.color?.getHexString())+(mt.transparent?"~":""),inst:c,b:btoa(s)})});return out}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width": 500, "height": 400}); await c.goto(f"file://{PAGE}/base.html?place=growth&site=moon&shot=1&detail=high"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        await c.evaluate("()=>{for(const n of ['G1','G2','G3','G4','C1']){__fpf.room(n);if(n!=='C1')__fpf.forSite(__fpf.R[n],'moon')}__fpf.ren.setAnimationLoop(null)}")
        for w in ("G1", "G2", "G3", "G4", "C1", "SP", "OUT"):
            if w == "OUT": await c.evaluate("()=>{__fpf.go('outside',{cut:true});__fpf.ren.setAnimationLoop(null)}")
            poses = {}
            if w[0] == "G": poses = await c.evaluate("(w)=>{const f=__fpf,o={};f.st.room=w;f.R[w].visible=true;for(let i=0;i<=340;i++){f.robotAt(i/10);const u=f.R[w].userData;o[i]=[u.gantry.bridge.position.toArray(),u.gantry.carriage.position.toArray(),u.gantry.arm.position.toArray(),u.carry.position.toArray(),(u.gantry.stages||[]).map(e=>e.position.toArray())]}f.robotAt(0);return o}", w)
            d = await c.evaluate(JS, w); meta = []; pts = []
            for e in d: a = np.frombuffer(base64.b64decode(e["b"]), np.float32).reshape(-1, 3, 3); meta.append(dict(part=e["part"], move=e["move"], stage=e["stage"], mat=e["mat"], inst=e["inst"], n=len(a))); pts.append(a)
            np.save(f"{OUT}/{w}.npy", np.concatenate(pts)); json.dump(dict(meshes=meta, poses=poses), open(f"{OUT}/{w}.json", "w")); print(w, sum(m["n"] for m in meta), "triangles", len(meta), "meshes")
        await b.close()
asyncio.run(main())
