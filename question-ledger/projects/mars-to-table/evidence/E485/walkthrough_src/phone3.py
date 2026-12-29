# every other place, the tour and an open part panel on a 390 x 694 phone: is the middle of the view inside the free band?
import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        c=await b.new_page(viewport={"width":390,"height":694},device_scale_factor=1.5,has_touch=True,is_mobile=True); errs=[]; c.on("pageerror",lambda e:errs.append(str(e)[:300]))
        await c.goto("file:///home/claude/e484_walk/artifact/walkthrough/index.html?place=outside&shot=1"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>__fpf.ren.setAnimationLoop(null)")
        Q='''()=>{const f=__fpf;for(let i=0;i<2;i++)f.frame1();const v=f.orb.target.clone().project(f.cam),y=(1-v.y)/2*innerHeight;let bot=document.querySelector('footer').getBoundingClientRect().top+24;for(const id of ['#stg','#cap','#info']){const r=document.querySelector(id).getBoundingClientRect();if(r.height)bot=Math.min(bot,r.top)}return {y:Math.round(y),bot:Math.round(bot),ok:y>58&&y<bot}}'''
        for pl in ["outside","growth","aisle","wayout","cell","under","spine","hatch","commons","galley","loop","lookout"]:
            await c.evaluate(f"()=>{{__fpf.go('{pl}',{{cut:true}});dispatchEvent(new Event('resize'))}}"); r=await c.evaluate(Q); print(pl,json.dumps(r))
            if pl in("growth","hatch","outside"): await c.screenshot(path=f"shots/o_{pl}.png")
        await c.evaluate("()=>{__fpf.go('growth',{cut:true});__fpf.info('GHR-Gn');dispatchEvent(new Event('resize'))}"); print("part panel",json.dumps(await c.evaluate(Q))); await c.screenshot(path="shots/o_info.png")
        await c.evaluate("()=>{document.querySelector('#info').hidden=true;__fpf.tour(3);dispatchEvent(new Event('resize'))}"); print("tour",json.dumps(await c.evaluate(Q))); await c.screenshot(path="shots/o_tour.png")
        await c.evaluate("()=>{__fpf.stage(4,{cut:true})}"); await c.click("#stg .t"); print("text hidden",json.dumps(await c.evaluate(Q)), await c.evaluate("()=>document.querySelector('#stg').offsetHeight")); await c.screenshot(path="shots/o_short.png"); print("errors",errs); await b.close()
asyncio.run(main())
