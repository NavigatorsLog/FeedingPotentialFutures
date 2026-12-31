"""python3 walk.py PAGE site WxH steps...  each step: name|js  (js runs, then the page runs on its own for the given ms): name|ms|js"""
import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    pg, site, wh, *st = sys.argv[1:]; w, h = map(int, wh.split("x"))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width":w,"height":h}); er=[]; c.on("pageerror", lambda e: er.append(str(e)[:300]))
        await c.goto(f"file://{pg}/base.html?place=growth&room=G1&site={site}&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        for s in st:
            n, ms, js = s.split("|", 2); r = await c.evaluate("async ([js,ms])=>{const f=__fpf,T=f.T;const at=(n,u,w,tu,tw,h=1.62,th=1.2)=>{const g=f.R[n]||f.room(n),a=g.localToWorld(new T.Vector3(u,0,w)),b=g.localToWorld(new T.Vector3(tu,0,tw));f.cam.position.set(a.x,h,a.z);f.orb.target.set(b.x,th,b.z);f.cam.fov=70;f.cam.updateProjectionMatrix();f.orb.minDistance=.05;f.orb.update();f.aim(Math.atan2(a.x-b.x,a.z-b.z),Math.atan2(th-h,Math.hypot(a.x-b.x,a.z-b.z)))};const r=await eval('(async()=>{'+js+'})()');await new Promise(q=>setTimeout(q,ms));return [r,document.querySelector('#sub').textContent,document.querySelector('#hb').hidden?'':document.querySelector('#hb').textContent,f.st.place]}", [js, int(ms)]); await c.screenshot(path=f"/home/claude/viz/{n}.png"); print(n, r, flush=True)
        print(er); await b.close()
asyncio.run(main())
