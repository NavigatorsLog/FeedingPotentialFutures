"""E-560: what does the cut view from outside draw? python3 calls.py PAGE_DIR [query] [phone|desk]"""
import asyncio,sys,json
from playwright.async_api import async_playwright
P=sys.argv[1]; q=sys.argv[2] if len(sys.argv)>2 else 'place=outside&site=moon&cut=1'; ph=(sys.argv[3] if len(sys.argv)>3 else 'phone')=='phone'
JS="""()=>{const f=__fpf,o={};f.ren.info.autoReset=false;f.ren.info.reset();f.ren.render(f.scene,f.cam);const t=[f.ren.info.render.calls,f.ren.info.render.triangles];f.ren.info.autoReset=true;let n=0;f.scene.traverseVisible(e=>{if(!(e.isMesh||e.isLine||e.isPoints||e.isSprite)||!e.geometry)return;const g=e.geometry,c=(g.index?g.index.count:g.attributes.position.count)/3*(e.isInstancedMesh?e.count:1),m=Array.isArray(e.material)?e.material.length:1;let p=e,nm=[];while(p){if(p.name)nm.push(p.name);p=p.parent}const k=[e.type,e.userData.part||(e.userData.parts||[]).slice(0,1)+'',nm.slice(0,2).join('<'),e.castShadow?'S':'',Array.isArray(e.material)?'multi':(e.material.name||e.material.type)].join('|');const r=o[k]||=[0,0,0];r[0]+=m;r[1]+=c;r[2]++});return{t,shadow:f.ren.shadowMap.enabled,list:Object.entries(o).sort((a,b)=>b[1][0]-a[1][0])}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        kw=dict(viewport={"width":412,"height":915},device_scale_factor=1,is_mobile=True,has_touch=True) if ph else dict(viewport={"width":1280,"height":800}); x=await b.new_context(**kw); c=await x.new_page(); await c.goto(f"file://{P}/base.html?{q}&shot=1",timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.wait_for_timeout(1500); print(await c.evaluate("()=>{const f=__fpf;f.ren.setAnimationLoop(null);if(f.go)f.go('outside',{cut:true});f.ren.setAnimationLoop(null);return f.st.place+' '+JSON.stringify(f.st).slice(0,200)}")); r=await c.evaluate(JS); json.dump(r,open('/home/claude/e560w/calls.json','w')); print(r['t'],r['shadow'],sum(v[0] for k,v in r['list']),round(sum(v[1] for k,v in r['list'])),len(r['list']))
        for k,v in r['list'][:60]: print(v[0],round(v[1]),v[2],k[:170])
        await b.close()
asyncio.run(main())
