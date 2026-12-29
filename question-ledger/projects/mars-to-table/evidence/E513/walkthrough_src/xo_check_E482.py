"""E-482 walkthrough checks: can a person walk to each crossover hatch and along the far aisle without crossing anything? and pictures."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r'''()=>{const f=__fpf,o={};f.ren.setAnimationLoop(null);f.go("growth",{cut:true});for(const n of ["G1","G2","G3","G4","C1"])f.room(n);f.scene.updateMatrixWorld(true);
const XO={G1:[[1,5.63]],G2:[[1,4.41],[-1,5.63]],G3:[[-1,5.63]],G4:[[1,5.63]],C1:[[-1,4.91]]},r=.20;
for(const n in XO){const S=f.R[n].userData.solids;for(const [s,z] of XO[n]){const box={x:[Math.min(s*2.40,s*3.40),Math.max(s*2.40,s*3.40)],z:[z-.6,z+.6]};o[n+" "+z]=S.filter(a=>a.y+a.h/2>.05&&a.y-a.h/2<2.0&&a.x+a.w/2>box.x[0]+.01&&a.x-a.w/2<box.x[1]-.01&&a.z+a.d/2>box.z[0]+.01&&a.z-a.d/2<box.z[1]-.01).map(a=>[a.name,+a.x.toFixed(2),+a.z.toFixed(2),a.w,a.d])}
 if(n!=="C1"){const S2=S.filter(a=>a.y-a.h/2<2&&a.y+a.h/2>.05);o[n+" far aisle"]=S2.filter(a=>a.z+a.d/2>6.26&&a.z-a.d/2<6.90&&Math.abs(a.x)-a.w/2<3.2).map(a=>[a.name,+a.z.toFixed(2)])}}return o}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1280,"height":820}); er=[]; pg.on("pageerror",lambda e:er.append(str(e))); await pg.goto(f"file://{sys.argv[1]}/base.html?shot=1&detail=high"); await pg.wait_for_function("window.__fpf&&window.__fpf.ready",timeout=90000)
        for k,js in (("wayout","f=>0"),):
            await pg.evaluate("()=>{__fpf.go('wayout',{cut:true});}"); await pg.wait_for_timeout(1500); await pg.evaluate("()=>{__fpf.frame1()}"); await pg.screenshot(path="/tmp/x_wayout.png",timeout=120000)
        await pg.evaluate("()=>{const f=__fpf;f.go('growth',{cut:true})}"); await pg.wait_for_timeout(1200); await pg.evaluate("()=>{const f=__fpf,v=f.R.G1;f.cam.position.copy(v.localToWorld(f.V(7.6,5.6,11.6)));f.orb.target.copy(v.localToWorld(f.V(.4,1.0,5.6)));f.orb.update();f.frame1()}"); await pg.screenshot(path="/tmp/x_far.png",timeout=120000)
        await pg.evaluate("()=>{const f=__fpf;f.go('loop',{cut:true});}"); await pg.wait_for_timeout(1200); await pg.evaluate("()=>__fpf.frame1()"); await pg.screenshot(path="/tmp/x_loop.png",timeout=120000)
        print(json.dumps(await pg.evaluate(JS),indent=0)[:2500]); print(er); await b.close()
asyncio.run(main())
