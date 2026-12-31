"""E-547 S1 to S3 in the page: signs in view and high enough, the robot stops at the striped line, the cellar's cover and gate, and the lights lead right. python3 areas_E547.py PAGE OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r"""async(site)=>{const f=__fpf,T=f.T,o={};f.ren.setAnimationLoop(null);const cam=f.cam,tick=n=>{for(let i=0;i<n;i++){if(f.climbOn())f.step(.04);f.runs(.04)}},sub=()=>document.querySelector('#sub').textContent,G=n=>f.R[n];
 // the robot: walk down the middle lane towards the work area
 {const n='G1';f.st.room=n;f.go('growth',{cut:true});f.setWalk(true);const p=G(n).localToWorld(new T.Vector3(0,0,-6.4));cam.position.set(p.x,1.62,p.z);tick(5);const lamp=()=>{const e=[];G(n).userData.area.traverse(q=>{if(q.isInstancedMesh)e.push(q.material.emissive.getHex().toString(16))});return e[0]},pose=()=>[f.rob()];const a=o.robot={before:lamp()};let P0=pose();tick(25);let P1=pose();a.moves_before=+Math.hypot(...P1.map((v,i)=>v-P0[i])).toFixed(4);let stop=null;for(let w=-6.4;w<-1.6;w+=.02){const q=G(n).localToWorld(new T.Vector3(0,0,w));cam.position.set(q.x,1.62,q.z);tick(1);if(lamp()!==a.before){stop=w;break}}a.stops_at_w=stop===null?null:+stop.toFixed(2);a.metres_to_the_work_area=stop===null?null:+(-1.3665-stop).toFixed(2);P0=pose();tick(50);P1=pose();a.moves_after=+Math.hypot(...P1.map((v,i)=>v-P0[i])).toFixed(4);a.words=sub();const q=G(n).localToWorld(new T.Vector3(0,0,-5.5));cam.position.set(q.x,1.62,q.z);tick(3);P0=pose();tick(25);P1=pose();a.moves_again=+Math.hypot(...P1.map((v,i)=>v-P0[i])).toFixed(4);a.lamp_again=lamp()===a.before;f.setWalk(false)}
 // power out, then smoke: the words and the first arrow in every space
 {const night=document.querySelector('#night'),smoke=document.querySelector('#smoke');o.lights={};const spots={C1:['commons',-.15,-4.5],CEL:['cellar',0,2.0],G1:['growth',0,-5],G2:['growth',0,5],G3:['growth',2.16,0],G4:['growth',-2.16,3]};for(const k in spots){const [pl,u,w]=spots[k];if(k[0]==='G')f.st.room=k;f.go(pl,{cut:true});f.setWalk(true);const p=G(k==='CEL'?'C1':k).localToWorld(new T.Vector3(u,0,w));cam.position.set(p.x,k==='CEL'?-2.25+1.62:1.62,p.z);night.click();tick(15);const a=o.lights[k]={space:f.spaceNow(),out:sub(),seen:f.esc().visible,smoke_button:!smoke.hidden};smoke.click();tick(15);a.smoke=sub();a.arrows=f.esc().userData.mesh[k].visible;smoke.click();night.click();tick(2);a.back=!f.esc().visible;f.setWalk(false)}}
 // the cellar: up through cover B and down stair A. The cover is up only while somebody is on the stair; the gate shuts by itself
 {f.go('commons',{cut:true});f.setWalk(true);const c=o.cellar={};for(const e of f.STAIRS){for(const dir of ['down','up']){const q=dir==='down'?e.top:e.foot,p=G('C1').localToWorld(new T.Vector3(q[0],0,q[1]));f.st.low=dir==='up';cam.position.set(p.x,(dir==='up'?-2.25:0)+1.62,p.z);tick(2);const b=document.querySelector('#hb'),r=c[e.k+' '+dir]={offered:b.hidden?'':b.textContent};const s=f.stairAt();if(s){f.climb(s);let k=0;let m=[0,0];while(f.climbOn()&&k++<900){tick(1);const q=f.lid();m=[Math.min(m[0],q[0]),Math.max(m[1],q[1])]}r.most=m.map(v=>+v.toFixed(2));r.seconds=+(k*.04).toFixed(1);r.low=f.low();tick(140);r.lid=f.lid().map(v=>+v.toFixed(2))}}}f.setWalk(false)}
 return o}"""
async def main():
    pg,outp=sys.argv[1:3]; o={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for scr,vp in (("phone",dict(viewport={"width":412,"height":780},is_mobile=True,has_touch=True)),("desk",dict(viewport={"width":1280,"height":800}))):
            x=await b.new_context(**vp)
            for site in ("mars","moon"):
                c=await x.new_page(); c.set_default_timeout(600000); er=[]; c.on("pageerror",lambda e:er.append(str(e)[:200])); await c.goto(f"file://{pg}/base.html?place=growth&room=G1&site={site}&shot=1",timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
                r=o[f"{scr} {site}"]=await c.evaluate(JS,site); r["er"]=er; print(scr,site,json.dumps(r),flush=True); await c.close()
                if len(sys.argv)>3: break
            if len(sys.argv)>3: break
        await b.close()
    json.dump(o,open(outp,"w"),indent=1)
asyncio.run(main())
