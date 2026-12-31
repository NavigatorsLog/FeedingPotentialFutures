"""E-537 check: walk down stair A, along the cellar, past stair B, up stair B and back. python3 walkdown.py BUILD OUT.json [pictures]   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys, json, base64
from playwright.async_api import async_playwright
B, OUT = sys.argv[1:3]; PIC = len(sys.argv) > 3
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c = await b.new_page(viewport={"width":412,"height":780}, has_touch=True, is_mobile=True); err = []; c.on("pageerror", lambda e: err.append(str(e))); await c.goto(f"file://{B}/base.html?place=commons&site=mars&shot=1"); await c.wait_for_function("window.__fpf && __fpf.R && __fpf.R.C1", timeout=120000); await c.wait_for_timeout(1500); L = []
        ev = c.evaluate
        async def st(): return await ev("()=>{const f=__fpf,p=(f.cam||f.camera).position,[u,w]=f.inC1(p),k=document.querySelector('#hb');return {u:+u.toFixed(2),w:+w.toFixed(2),eye:+p.y.toFixed(2),low:f.low(),climb:f.climbOn(),button:k.hidden?null:k.textContent,title:document.querySelector('#ttl').textContent}}")
        async def pic(n):
            if PIC: await c.screenshot(path=f"/home/claude/viz/e537_{n}.png")
        async def goto(u, w):   # steer straight for a point with the walking keys
            for _ in range(400):
                s = await st()
                if abs(s["u"]-u) < .06 and abs(s["w"]-w) < .06: return True
                await ev("""([u,w])=>{const f=__fpf,p=(f.cam||f.camera).position,[a,b]=f.inC1(p),s=f.VES?1:1;window.__aim=[u-a,w-b];}""", [u, w])
                k = await ev("()=>{const [x,z]=window.__aim,d=Math.hypot(x,z);return [x/d,z/d,d]}"); r = await ev("([x,z,d])=>__fpf.nudge(x,z,Math.min(.05,d))", k)
                if not r: return False
            return False
        await ev("()=>document.querySelector('#walk').click()"); await c.wait_for_timeout(600); L.append(("start", await st()))
        async def leg(n, pts):
            ok = True
            for q in pts: ok = ok and await goto(*q)
            await c.wait_for_timeout(700); s = await st(); L.append((n, ok, s)); await pic(n); return s
        async def tap(n):
            await c.click("#hb"); 
            for i in range(200):
                await c.wait_for_timeout(100)
                if i == 22: await pic(n + "_mid")
                if not await ev("()=>__fpf.climbOn()"): break
            await c.wait_for_timeout(500); s = await st(); L.append((n, s)); await pic(n)
        await leg("at stair A", [(-.1, -4.0), (.5, -4.0)]); await tap("down A"); await leg("middle", [(0, -5.8), (0, 0)]); await leg("stair B foot", [(0, 2.3), (.6, 2.34)]); await leg("far end", [(.62, 3.75), (0, 3.8), (0, 5.8)]); await leg("back", [(0, 3.8), (.62, 3.75), (.6, 2.34), (-.1, 2.3)]); await tap("up B"); await leg("table end", [(-.1, 4.4)]); await tap2(c, L, st) if False else None
        await leg("over B", [(-.12, 3.86)]); await tap("down B"); await leg("to A", [(0, -5.8)]); await tap("up A")
        json.dump(dict(steps=L, errors=err), open(OUT, "w"), indent=1); print(json.dumps(L, indent=0)[:5000]); print("errors", err); await b.close()
asyncio.run(main())
