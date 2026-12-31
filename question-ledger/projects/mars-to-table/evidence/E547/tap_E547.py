"""As E-524 (tap_E524.py), but the two doors of the surface lock get time to pump or let in air first (E-548).
E-524 T1 and T2: taps only, on an emulated phone. Usage: python3 tap_E524.py PAGE_DIR OUT.json [t1 only]. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
PAGE, OUT = os.path.abspath(sys.argv[1]), sys.argv[2]; ONLY, SKIP = "t1" in sys.argv[3:], "t2" in sys.argv[3:]
PLACE = r"""([id,far])=>{const f=__fpf,e=f.HL.find(q=>q.id===id),s=far?-1:1;let b=null,bd=9;for(let i=-10;i<=10;i++)for(let j=0;j<=20;j++){const l=i*.05,d=.6+j*.05,x=e.x+e.nx*d*s-e.nz*l,z=e.z+e.nz*d*s+e.nx*l;if(f.onFloor&&!f.onFloor(x,z))continue;const q=Math.hypot(l,d-1.25);if(q<bd){bd=q;b=[x,z,l,d]}}if(!b)return null;e.h.userData.reset?.();f.cam.position.set(b[0],e.y+1.62,b[1]);window.__spot=b;return Math.atan2(f.cam.position.x-e.x,f.cam.position.z-e.z)}"""
TURN = r"""(want)=>{const f=__fpf,c=document.querySelector('canvas'),r=c.getBoundingClientRect(),have=f.cam.rotation.y;let d=want-have;d=Math.atan2(Math.sin(d),Math.cos(d));const px=d/.0045,x=r.left+r.width/2,y=r.top+r.height*.35,o={pointerId:77,pointerType:'touch',bubbles:true,isPrimary:true};c.dispatchEvent(new PointerEvent('pointerdown',{...o,clientX:x,clientY:y}));c.dispatchEvent(new PointerEvent('pointermove',{...o,clientX:x+px,clientY:y}));c.dispatchEvent(new PointerEvent('pointerup',{...o,clientX:x+px,clientY:y}));return [have,want]}"""
async def main():
    R = dict(T1={}, T2={}, errors=[])
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        x = await b.new_context(viewport={"width": 360, "height": 700}, has_touch=True, is_mobile=True, device_scale_factor=1)
        async def page(q):
            c = await x.new_page(); c.on("pageerror", lambda e: "setPointerCapture" in str(e) or R["errors"].append(str(e))); await c.goto(f"file://{PAGE}/base.html?{q}"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); await c.wait_for_timeout(1200); return c
        async def tap(c, sel):
            l = c.locator(sel).first; await l.scroll_into_view_if_needed(); q = await l.bounding_box(); await c.touchscreen.tap(q["x"] + q["width"] / 2, q["y"] + q["height"] / 2)
        async def hatch(c, id, far=False):
            want = await c.evaluate(PLACE, [id, far])
            if want is None: R["T1"][id + " from inside"] = dict(button=False, ok=True, note="no floor on this side"); print(id, far, "no floor on this side"); return
            spot = await c.evaluate("()=>window.__spot.map(v=>+v.toFixed(2))"); await c.evaluate(TURN, want); await c.wait_for_timeout(900)
            seen = await c.locator("#hb").is_visible(); who = await c.evaluate("()=>document.querySelector('#hb').dataset.id"); word = await c.locator("#hb").text_content()
            if seen: await tap(c, "#hb")
            await c.wait_for_timeout(600); await c.evaluate("()=>{const r=__fpf.ren;r.__d=r.render;r.render=()=>{}}")                                    # drawing is switched off while the hatch swings, only to save time
            mode = "shut"
            for _ in range(240):
                await c.wait_for_timeout(500); mode = await c.evaluate("h=>__fpf.HL.find(q=>q.id===h).h.userData.st.mode", id)
                if mode == "open" or mode == "shut" and _ > (60 if id in ("HT-SL-01", "HT-SP-04") else 8): break
            await c.evaluate("()=>{const r=__fpf.ren;r.render=r.__d}"); R["T1"][id + (" from inside" if far else "")] = dict(button=seen, says=word, on=who, after=mode, stood_at=spot, ok=seen and who == id and mode == "open"); print(id, far, R["T1"][id + (" from inside" if far else "")], flush=True)
        if not SKIP:
            c = await page("place=spine&site=moon"); await tap(c, "#walk"); await c.wait_for_timeout(1500); ids = await c.evaluate("()=>__fpf.HL.map(e=>e.id)"); print(ids)
            for i in [i for i in ids if i != "HT-LK-01"]: await hatch(c, i)
            for i in ("HT-SP-01", "HT-SP-02", "HT-SP-03"): await hatch(c, i, True)
            await c.close()
            for g in ("G1", "G2", "G3", "G4"): c = await page(f"place=growth&room={g}&site=moon"); await tap(c, "#walk"); await c.wait_for_timeout(1500); await hatch(c, f"HT-{g}-01", True); await c.close()
            c = await page("place=commons&site=moon"); await tap(c, "#walk"); await c.wait_for_timeout(1500); await hatch(c, "HT-C1-01", True); await hatch(c, "HT-LK-01"); await hatch(c, "HT-LK-01", True); await c.close()
        json.dump(R, open(OUT, "w"), indent=1)
        if not ONLY:
            SIG = "()=>JSON.stringify([__fpf.st,[...document.querySelectorAll('[aria-pressed=true]')].map(e=>e.textContent),document.querySelector('#ttl').textContent,document.querySelector('#sub').textContent,document.querySelector('#cap p')?.textContent,[...document.querySelectorAll('#info,#stg,#cap,#stick,#rooms,#help')].map(e=>e.hidden+e.textContent.slice(0,60)),document.body.className,document.querySelector('#stg .y')?.textContent])"
            LIST = "()=>[...document.querySelectorAll('button,select')].filter(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return !e.closest('[hidden]')&&!e.disabled&&r.width>0&&s.visibility!=='hidden'&&s.display!=='none'}).map((e,i)=>{e.dataset.t=e.dataset.t||('t'+Math.random().toString(36).slice(2));return [e.dataset.t,(e.id||e.className||'')+' '+(e.dataset.p||e.dataset.r||e.dataset.s||'')+' '+e.textContent.trim().slice(0,28),e.tagName,e.getAttribute('aria-pressed')]})"
            for q in ("place=outside&site=mars", "place=build&site=moon", "place=growth&room=G1&site=moon", "place=hatch&site=moon", "place=top&room=G1&site=moon", "place=spine&site=moon"):
                c = await page(q); await c.evaluate("()=>{__fpf.ren.setAnimationLoop(null);__fpf.ren.render=()=>{}}")   # time stands still, so whatever changes was changed by the tap
                for t, nm, tag, pr in await c.evaluate(LIST):
                    if tag == "SELECT" or pr == "true" and not nm.startswith(("walk", "lab", "night")): continue
                    if not await c.locator(f"[data-t={t}]").is_visible(): continue
                    if nm.startswith("spot") and await c.locator("#info").is_visible(): await tap(c, "#info button")          # put the last card away first, as a person would
                    a = await c.evaluate(SIG)
                    try: await tap(c, f"[data-t={t}]" + (" i" if nm.startswith("spot") else ""))
                    except Exception as e: R["T2"][q + " | " + nm] = "could not tap: " + str(e)[:80]; continue
                    await c.wait_for_timeout(700); z = await c.evaluate(SIG); R["T2"][q + " | " + nm.strip()] = a != z
                await c.close(); print(q, "taps", sum(k.startswith(q) for k in R["T2"]), "dead", [k for k, v in R["T2"].items() if k.startswith(q) and v is not True], flush=True)
        await b.close()
    R["T1_pass"] = all(v["ok"] for v in R["T1"].values()); R["T2_pass"] = all(v is True for v in R["T2"].values()) and not R["errors"]; json.dump(R, open(OUT, "w"), indent=1); print("T1", R["T1_pass"], "T2", R["T2_pass"], "errors", R["errors"][:3])
asyncio.run(main())
