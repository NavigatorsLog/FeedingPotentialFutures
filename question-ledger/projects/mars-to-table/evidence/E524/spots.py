import asyncio, os, sys, json
from playwright.async_api import async_playwright
PAGE=os.path.abspath(sys.argv[1])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        x=await b.new_context(viewport={"width":360,"height":700},has_touch=True,is_mobile=True,device_scale_factor=1)
        for q in ("place=outside&site=mars","place=growth&room=G1&site=moon","place=hatch&site=moon","place=spine&site=moon","place=commons&site=moon","place=under&site=moon","place=top&room=G1&site=moon"):
            c=await x.new_page(); await c.goto(f"file://{PAGE}/base.html?{q}"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.wait_for_timeout(1500); await c.evaluate("()=>{__fpf.ren.setAnimationLoop(null)}")
            r=await c.evaluate("""()=>[...document.querySelectorAll('.spot')].filter(e=>e.offsetWidth&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none').map(e=>{const d=e.querySelector('i').getBoundingClientRect(),x=d.left+d.width/2,y=d.top+d.height/2,h=document.elementFromPoint(x,y),s=h&&h.closest('.spot');return [e.textContent,e.className,Math.round(x),Math.round(y),s===e?'ok':s?'covered by '+s.textContent:h?(h.id||h.className||h.tagName)+'':'off screen']})""")
            print(q,len(r),'reachable',sum(k[4]=='ok' for k in r)); [print('   ',k) for k in r if k[4]!='ok']; await c.screenshot(path=f"shots/spots_{q[6:11]}.png"); await c.close()
        await b.close()
asyncio.run(main())
