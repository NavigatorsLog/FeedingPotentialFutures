"""Y8: how wide is the way to each escape door? Walks a disc from the middle lane to the clear floor in front of the door, over everything drawn between 0.10 and 1.90 m up, and finds the widest disc that gets through.
python3 way_check.py BUILD OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
import numpy as np
from collections import deque
from playwright.async_api import async_playwright
XO = {"G1": [[1, 6]], "G2": [[1, 5], [-1, 6]], "G3": [[-1, 6]], "G4": [[1, 6]], "C1": [[-1, 5.5]]}
JS = """(n)=>{const f=__fpf,T=f.T,R=f.R[n];if(n!=='C1')f.forSite(R,'moon');R.updateMatrixWorld(true);const inv=R.matrixWorld.clone().invert(),o=[],m=new T.Matrix4(),v=new T.Vector3();const skip=/^(CREW|SHL|XO|crop:|FLR|NS-|LED|A-Gn|WM)/;
 R.traverseVisible(e=>{if(!e.isMesh||skip.test(e.userData.part||''))return;let p=e;while(p&&p!==R){if(p===R.userData.cart?.g)return;p=p.parent}const g=e.geometry,P=g.attributes.position,I=g.index,N=e.isInstancedMesh?e.count:1;for(let k=0;k<N;k++){m.copy(inv).multiply(e.matrixWorld);if(e.isInstancedMesh){const q=new T.Matrix4();e.getMatrixAt(k,q);m.multiply(q)}const c=I?I.count:P.count;for(let i=0;i<c;i+=3){let b=[9e9,9e9,9e9,-9e9,-9e9,-9e9];for(let j=0;j<3;j++){v.fromBufferAttribute(P,I?I.getX(i+j):i+j).applyMatrix4(m);b[0]=Math.min(b[0],v.x);b[1]=Math.min(b[1],v.y);b[2]=Math.min(b[2],v.z);b[3]=Math.max(b[3],v.x);b[4]=Math.max(b[4],v.y);b[5]=Math.max(b[5],v.z)}if(b[4]>.10&&b[1]<1.90)o.push([b[0],b[2],b[3],b[5]].map(x=>+x.toFixed(3)))}}});return o}"""
D = .02
def widest(boxes, s, z):
    X0, Z0, nx, nz = -3.7, -7.0, 371, 726; G = np.zeros((nx, nz), bool)
    for a, b, c, d in boxes: G[max(0, int((a - X0) / D)):max(0, int((c - X0) / D) + 1), max(0, int((b - Z0) / D)):max(0, int((d - Z0) / D) + 1)] = True
    xs = X0 + np.arange(nx) * D; G[np.abs(xs) > 3.42, :] = True
    from scipy.ndimage import distance_transform_edt, label
    dt = distance_transform_edt(~G) * D; goal = (int((s * 2.95 - X0) / D), int((z - Z0) / D)); start = (int((0 - X0) / D), int((4.6 - Z0) / D)); lo, hi = 0, 1.2
    for _ in range(12):
        r = (lo + hi) / 2; L, _n = label(dt >= r); g = L[max(0, goal[0] - 12):goal[0] + 13, goal[1] - 8:goal[1] + 9]; st = L[start[0] - 20:start[0] + 21, max(0, start[1] - 20):start[1] + 60]
        ok = bool((set(np.unique(g)) - {0}) & (set(np.unique(st)) - {0})); lo, hi = (r, hi) if ok else (lo, r)
    return round(2 * lo, 2)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); o = {}
        for n, L in XO.items():
            c = await b.new_page(viewport={"width": 300, "height": 200}); await c.goto(f"file://{sys.argv[1]}/base.html?place={'commons' if n == 'C1' else 'growth'}&site=moon&shot=1&detail=low&room={n if n != 'C1' else 'G1'}"); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); await c.evaluate("__fpf.ren.setAnimationLoop(null)")
            B = await c.evaluate(JS, n); await c.close()
            for s, z in L: o[f"{n} {s} {z}"] = widest(B, s, z)
        await b.close(); json.dump(o, open(sys.argv[2], "w"), indent=1); print(o)
asyncio.run(main())
