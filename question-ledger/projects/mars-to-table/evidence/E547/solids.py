import asyncio, sys, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width":600,"height":400}); o={}
        for pl,rm in (("growth","G1"),("commons",""),("spine","")):
            await c.goto(f"file://{sys.argv[1]}/base.html?place={pl}&site=moon&shot=1"+(f"&room={rm}" if rm else "")); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
            o[pl]=await c.evaluate("""(pl)=>{const f=__fpf,g=pl==='spine'?f.spine||f.scene.children[0]:f.R[pl==='growth'?'G1':'C1'];const S=(g?.userData?.solids||[]).map(e=>[e.name,...[e.x,e.y,e.z,e.w,e.h,e.d].map(v=>+v.toFixed(2)),e.note]);const L=(g?.userData?.lifts||[]).map(e=>e.position.toArray().map(v=>+v.toFixed(2)));return {S,L,keys:Object.keys(g?.userData||{})}}""",pl)
        json.dump(o,open("/home/claude/e547w/solids.json","w")); await b.close()
asyncio.run(main())
