"""E-565 A5: where does the robot really go? Logs every place setArm gets over the whole cycle. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); c = await b.new_page(viewport={"width": 500, "height": 400}); await c.goto("file:///home/claude/e565w/out/base.html?place=growth&site=moon&shot=1&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
        r = await c.evaluate("()=>{const f=__fpf;f.ren.setAnimationLoop(null);const O={};for(const w of ['G1','G2','G3','G4']){f.room(w);f.st.room=w;const u=f.R[w].userData,o=u.setArm,L=[];if(!o){O[w]=[];continue}u.setArm=(x,y,z,s=1,h=1,r=0)=>{L.push([x,y,z,s,h,r]);return o(x,y,z,s,h,r)};for(let t=0;t<400;t+=.25)f.robotAt(t);u.setArm=o;O[w]=L.map(v=>v.map(a=>+a.toFixed(3)))}return O}"); json.dump(r, open("path_moon.json", "w")); await b.close()
        import numpy as np
        for w, L in r.items():
            if not L: print(w, 'no robot path'); continue
            A = np.array(L); print(w, len(A), 'min', A.min(0), 'max', A.max(0), 'first', A[0], 'different', len(np.unique(A.round(2), axis=0)))
asyncio.run(main())
