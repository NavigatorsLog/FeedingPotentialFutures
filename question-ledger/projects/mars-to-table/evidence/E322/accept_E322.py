"""E-322 checks B1, B2, B4, B5, B6 in headless Chrome from disk."""
import json, asyncio
from playwright.async_api import async_playwright
BASE = "file:///home/claude/m2t_site2/site/walkthrough/index.html"
ARGS = ["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
N = {"1": 48, "2": 98}
async def page(b, q, errs):
    pg = await b.new_page(viewport={"width": 1280, "height": 800})
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(BASE + q); await pg.wait_for_function("window.__wt && window.__wt.ready", timeout=30000); await pg.wait_for_timeout(500); return pg
async def main():
    R = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=ARGS)
        b1 = []; b2 = []; b4 = []; b6 = []
        for m in ("1", "2"):
            pg = await page(b, f"?m={m}", errs)
            title = await pg.title(); h1 = await pg.inner_text("header h1"); oos = await pg.inner_text("#oos")
            b1.append(f"module {m}" in title.lower() and f"module {m}" in h1.lower() and "first module" not in oos)
            ex = await pg.evaluate("__wt.exceptions"); ids = await pg.evaluate("Array.from(document.querySelectorAll('#pick option')).map(o=>o.value)")
            marked = set(await pg.evaluate("__wt.marked"))
            ok = bool(ex)
            for e in ex:
                ok &= e["oi"] == "OI-417"
                for part in e["parts"]:
                    t = await pg.evaluate("id => __wt.showNode(id)", part)
                    ok &= part in ids and part in marked and "Open drawing question" in t and "OI-417" in t
            b2.append(ok)
            rows = await pg.evaluate("document.querySelectorAll('#ctable tr').length - 1"); b4.append(rows == N[m])
            parts = await pg.evaluate("__wt.parts"); good = True
            for part in parts:
                t = await pg.evaluate("id => __wt.showNode(id)", part); good &= "not established in the reviewed records" in t
            live = await pg.get_attribute("#panel", "aria-live"); lab = await pg.evaluate("document.querySelector('#view canvas').getAttribute('aria-label')")
            b6.append(good and live == "polite" and bool(lab))
            await pg.close()
        b5 = []
        for m, src, want, tm in (("1", "D-310 (HX-Gn)", "HX-Gn", "2"), ("2", "D-300 (TK-CD-Gn)", "TK-CD-Gn", "1")):
            pg = await page(b, f"?m={m}", errs)
            await pg.evaluate("id => __wt.showNode(id)", src)
            href = await pg.get_attribute("#panel a.xref", "href"); await pg.close()
            pg = await page(b, href, errs); got = await pg.evaluate("__wt.selected()"); await pg.close()
            b5.append(href == f"?m={tm}&sel={want.replace('-', '-')}" or href.endswith(f"sel={want}") and got == want)
            b5[-1] = b5[-1] and got == want
        await b.close()
    R = dict(B1=all(b1), B2=all(b2), B4=all(b4), B5=all(b5), B6=all(b6), console_errors=errs[:5], detail=dict(b1=b1, b2=b2, b4=b4, b5=b5, b6=b6))
    R["all"] = all(R[k] for k in ("B1", "B2", "B4", "B5", "B6")) and not errs
    json.dump(R, open("/home/claude/m2t_research/E322/accept_result.json", "w"), indent=1); print(json.dumps(R))
asyncio.run(main())
