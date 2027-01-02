"""E-566: the picture of the report, before and now. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio,base64
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
JS=open('shot.py').read().split('JS = r"""')[1].split('"""')[0]
V=[([.9,3.5,-.75],[-2.3,.75,.95],["SHL-C1"]),([-.95,1.72,.35],[-2.75,1.15,.55],None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"])
        for k,d in(("old","/home/claude/e565w/out"),("new","/home/claude/e566w/out")):
            c=await b.new_page(viewport={"width":1100,"height":800}); await c.goto(f"file://{d}/base.html?place=galley&site=mars&shot=1",timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=120000); await c.wait_for_timeout(1500)
            for i,(a,t,h) in reversed(list(enumerate(V))):
                if k=="old" and i: a,t=[-.25,1.72,.35],[-2.0,1.1,1.5]
                r=await c.evaluate(JS,[a,t,h]); open(f"shots/p_{k}{i}.png","wb").write(base64.b64decode(r.split(",")[1]))
            await c.close()
        await b.close()
asyncio.run(main())
F=lambda s,b=1: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s); W,H=1100,800; im=Image.new("RGB",(2*W+60,2*H+250),"white"); d=ImageDraw.Draw(im); d.text((20,18),"The waste corner of the commons: before, and with everything the drawings ask for (E-566, D-428)",font=F(34),fill="#111")
for i in(0,1):
    for j,k in enumerate(("old","new")): im.paste(Image.open(f"shots/p_{k}{i}.png").convert("RGB"),(20+j*(W+20),120+i*(H+20)))
for j,s in enumerate(("Before (Rev GW): the green tank blocks the burner door","Now (Rev GX): room to work at every machine")): d.text((20+j*(W+20),72),s,font=F(28),fill=("#a8322a","#1e7d4f")[j])
d.text((20,2*H+155),"50 of 106 machines, pipes and valves were missing in the 3D model. Now all are there, and 48 places for hands are within reach of a short woman and a tall man.",font=F(24,0),fill="#222"); d.text((20,2*H+195),"AI safety gate not yet passed; human review required. 3D model, nothing built. Feeding Potential Futures, Navigator's Log R&D",font=F(22,0),fill="#555"); im.save("E566_waste_corner_before_after.png"); im.resize((1180,int(1180*im.size[1]/im.size[0]))).save("shots/pic_small.png")
