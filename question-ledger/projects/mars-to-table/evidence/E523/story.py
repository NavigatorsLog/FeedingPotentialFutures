"""E-523 pictures: six stills of the top shelf, and a card for every crop. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, html
from playwright.async_api import async_playwright
from PIL import Image
OUT="/home/claude/feedingpotentialfutures/site/walkthrough/views/"; SH="/home/claude/e502_walk/shots/"
S=[("top",1.6,"The lift comes level with the top shelf."),("top",4.6,"Its hook draws all eight trays forward one place."),("top",8.9,"The front tray comes down to waist height."),("top",13.3,"The robot takes it by the side, standing in the lane."),("cell",22,"Potatoes tumble out in the drum. The tray is washed and replanted."),("top",99.5,"New trays wait on the other lifts until the row is empty.")]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for i,(pl,t,_) in enumerate(S,1):
            c=await b.new_page(viewport={"width":1500,"height":940}); await c.goto(f"file:///home/claude/e502_walk/out_e523/base.html?place={pl}&room=G1&site=moon&shot=1&detail=high&clean=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000)
            await c.evaluate("t=>{const f=__fpf;f.ren.setAnimationLoop(null);f.robotAt(t);for(let i=0;i<2;i++)f.frame1()}",t); await c.wait_for_timeout(200); f=f"{SH}s523_{i}.png"; await c.screenshot(path=f); Image.open(f).convert("RGB").resize((1200,752),Image.LANCZOS).save(f"{OUT}top_shelf_{i}.webp",quality=80,method=6); await c.close()
        css="body{margin:0;background:#f4f1ea;font-family:Inter,'DejaVu Sans',Arial,sans-serif;color:#1d2b26}.w{width:1080px;padding:44px 40px}h1{font-size:46px;margin:0 0 8px}p.l{font-size:27px;margin:0 0 26px;color:#43544d}.g{display:grid;grid-template-columns:1fr 1fr;gap:20px}.f{background:#fff;border-radius:14px;overflow:hidden}.f img{width:100%;display:block}.f div{padding:16px 18px 20px;font-size:26px;line-height:1.32}.f b{display:inline-block;background:#1e6b4a;color:#fff;border-radius:50%;width:40px;height:40px;line-height:40px;text-align:center;margin-right:10px}.c{background:#fff;border-radius:16px;padding:26px 28px;margin-bottom:22px}.c h2{font-size:36px;margin:0}.c .m{font-size:24px;color:#43544d;margin:4px 0 14px}.c li{font-size:25px;line-height:1.34;margin:0 0 9px}.c ol{margin:0;padding-left:36px}.n{font-size:21px;color:#5b6a64;margin-top:18px}"
        import base64; im=lambda i:"data:image/webp;base64,"+base64.b64encode(open(f"{OUT}top_shelf_{i}.webp","rb").read()).decode()
        pg={"Top_shelf_step_by_step":"<div class=w><h1>How the top shelf is harvested</h1><p class=l>Nobody climbs. The eight trays in a row are hooked together like railway cars.</p><div class=g>"+"".join(f"<div class=f><img src='{im(i)}'><div><b>{i}</b>{html.escape(t)}</div></div>" for i,(_,_,t) in enumerate(S,1))+"</div><p class=n>Room G1, 3D model, E-523. A concept: nothing is built, and no human expert has checked it yet.</p></div>"}
        C=json.load(open("crop_steps.json"))["crops"]
        for k,(nm,part) in enumerate((("Crops_seed_to_store_1",C[:3]),("Crops_seed_to_store_2",C[3:6]),("Crops_seed_to_store_3",C[6:]))):
            pg[nm]=f"<div class=w><h1>Every crop, seed to store ({k+1} of 3)</h1><p class=l>Steps marked with a star were settled today.</p>"+"".join(f"<div class=c><h2>{c['name']}</h2><div class=m>{c['where']}. {c['days']} days. About {c['trays']*7:.0f} trays a week, {c['kg']:.1f} kg a day to eat.</div><ol>"+"".join(f"<li><strong>{s[0]}{'*' if s[2]=='new' else ''}.</strong> {html.escape(s[1])}</li>" for s in c['steps'])+"</ol></div>" for c in part)+"<p class=n>E-523. A plan on paper: no grow test has run, and no human expert has checked it yet.</p></div>"
        for n,h in pg.items():
            c=await b.new_page(viewport={"width":1080,"height":900}); await c.set_content(f"<style>{css}</style>{h}"); await c.wait_for_timeout(300); await (await c.query_selector(".w")).screenshot(path=f"/mnt/user-data/outputs/{n}.png"); await c.close()
        await b.close()
asyncio.run(main())
