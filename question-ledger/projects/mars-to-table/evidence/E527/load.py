"""E-528 R7: what a phone and a desktop have to draw, in every state of both views. Usage: load.py PAGE_DIR OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    o = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        for scr, vp in (("phone", dict(viewport={"width": 412, "height": 760}, is_mobile=True, has_touch=True)), ("desk", dict(viewport={"width": 1280, "height": 800}))):
            x = await b.new_context(**vp)
            for site in ("mars", "moon"):
                c = await x.new_page(); await c.goto(f"file://{sys.argv[1]}/base.html?place=outside&site={site}&shot=1", timeout=120000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
                r = await c.evaluate("()=>{const f=__fpf,o={};const m=()=>{f.orb.update();f.stats();const b=f.stats();return [b.calls,b.triangles]};for(const k of ['cut','off','full']){f.st.cover=k;f.go('outside',{cut:true});o['outside '+k]=m()}for(let i=0;i<f.stages.length;i++){f.stage(i,{cut:true});o['step '+(i+1)]=m()}return o}"); o[f"{scr} {site}"] = r; print(scr, site, "most calls", max((v[0], k) for k, v in r.items()), "most triangles", max((v[1], k) for k, v in r.items())); await c.close()
        await b.close()
    json.dump(o, open(sys.argv[2], "w"), indent=1)
asyncio.run(main())
