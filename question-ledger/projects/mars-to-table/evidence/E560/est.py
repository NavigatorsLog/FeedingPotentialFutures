import asyncio,sys,json
from playwright.async_api import async_playwright
P=sys.argv[1]
JS="""()=>{const f=__fpf,G=new Map();let n=0,skip={},sm=0;f.scene.traverseVisible(e=>{if(!e.isMesh)return;n++;if(e.isInstancedMesh){skip.inst=(skip.inst||0)+1;return}if(Array.isArray(e.material)){skip.multi=(skip.multi||0)+1;return}const k=e.parent.uuid+e.material.uuid+e.castShadow+e.receiveShadow;G.set(k,(G.get(k)||0)+1)});let byp={};for(const e of [1]){}const H=new Map();f.scene.traverseVisible(e=>{if(!e.isMesh||e.isInstancedMesh||Array.isArray(e.material))return;const q=e.parent;const k=(q.name||q.uuid.slice(0,6))+':'+q.children.length;const r=H.get(k)||[0,new Set()];r[0]++;r[1].add(e.material.uuid+e.castShadow);H.set(k,r)});return{n,skip,after:G.size,groups:[...H].map(([k,v])=>[k,v[0],v[1].size]).sort((a,b)=>b[1]-a[1]).slice(0,45),ng:H.size}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]); x=await b.new_context(viewport={"width":412,"height":915},is_mobile=True,has_touch=True); c=await x.new_page(); await c.goto(f"file://{P}/base.html?place=outside&site=moon&shot=1",timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
        for s in ("outside","growth","commons","spine"): await c.evaluate("(s)=>{const f=__fpf;f.go(s,{cut:true});f.ren.setAnimationLoop(null);f.ren.render(f.scene,f.cam)}",s); r=await c.evaluate(JS); print(s,json.dumps(r)[:1800])
        await b.close()
asyncio.run(main())
