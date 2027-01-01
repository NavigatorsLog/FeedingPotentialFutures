"""E-554: does the habitat door swing free in the built page, and do the lines in the lock keep apart? python3 check_lock.py PAGE_DIR SERVICES.json OUT.json [planted]   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys, math, numpy as np
from playwright.async_api import async_playwright
from scipy.spatial import cKDTree
JS = """()=>{const f=__fpf,V=f.T.Vector3,h=f.hatches().find(e=>e.id==='HT-SP-01'),leaf=h.world.h.userData.leaf,O=[],inLeaf=o=>{for(let p=o;p;p=p.parent)if(p===leaf)return true;return false};f.ren.setAnimationLoop(null);const P={};
 for(const d of [0,15,30,45,60,75,90]){h.pose(d);f.scene.updateMatrixWorld(true);const L=[];leaf.traverse(m=>{if(!m.isMesh||!m.geometry)return;const g=m.geometry.index?m.geometry.toNonIndexed():m.geometry,a=g.attributes.position,v=new V();for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(m.matrixWorld);L.push(+v.x.toFixed(4),+v.y.toFixed(4),+v.z.toFixed(4))}});P[d]=L}
 h.pose(0);f.scene.updateMatrixWorld(true);f.spine().traverse(m=>{if(!m.isMesh||!m.geometry||inLeaf(m)||!m.visible)return;const a=m.geometry.attributes.position,ix=m.geometry.index,n=ix?ix.count:a.count,v=[new V(),new V(),new V()];for(let i=0;i<n;i+=3){let ok=true;for(let k=0;k<3;k++){v[k].fromBufferAttribute(a,ix?ix.getX(i+k):i+k).applyMatrix4(m.matrixWorld);}const x0=Math.min(v[0].x,v[1].x,v[2].x),x1=Math.max(v[0].x,v[1].x,v[2].x);if(x0>-.08||x1<-1.75)continue;for(let k=0;k<3;k++)O.push(+v[k].x.toFixed(4),+v[k].y.toFixed(4),+v[k].z.toFixed(4))}});return JSON.stringify([P,O])}"""
def sample(t, s=.012):
    t = np.array(t).reshape(-1, 3, 3); out = []
    for a, b, c in t:
        n = max(1, int(math.ceil(max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)) / s))); n = min(n, 260); i, j = np.mgrid[0:n + 1, 0:n + 1]; k = i + j <= n; u, w = i[k] / n, j[k] / n; p = a + u[:, None] * (b - a) + w[:, None] * (c - a); out.append(p[(p[:, 0] < -.075) & (p[:, 0] > -1.8)])
    return np.concatenate(out)
async def page(d):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); c = await b.new_page(viewport={"width": 700, "height": 500})
        await c.goto(f"file://{d}/base.html?place=spine&site=moon&shot=1", timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); r = json.loads(await c.evaluate(JS)); await b.close(); return r
P, O = asyncio.run(page(sys.argv[1])); S = sample(O); R = {"leaf": {}}; S = S[S[:, 1] > .199]; S = np.unique(np.round(S, 2), axis=0); K = cKDTree(S)
for d, L in P.items():
    q = np.unique(np.round(sample(L, .02), 2), axis=0); q = q[q[:, 0] < -.10]
    if not len(q): R["leaf"][d] = "in its frame"; continue
    e, i = K.query(q, distance_upper_bound=.3); m = int(e.argmin()); e = np.minimum(e, .3); R["leaf"][d] = [round(float(e[m]), 3), q[m].round(2).tolist()]
L = [x for x in json.load(open(sys.argv[2]))["sp"] if x[1] in ("pipe", "duct") and min(p[0] for p in x[5]) < 300]
if len(sys.argv) > 4: [x[5].__setitem__(slice(None), [[p[0], p[1], 700 if p[2] == 980 else p[2]] for p in x[5]]) for x in L if x[0] == "A-SP-03x"]
def pts(x):
    P = np.array(x[5]) / 1000; o = []
    for a, b in zip(P, P[1:]): n = max(1, int(np.linalg.norm(b - a) / .01)); o.append(a + np.linspace(0, 1, n + 1)[:, None] * (b - a))
    o = np.concatenate(o); return o[o[:, 0] < .3]
R["lines"] = []; Q = [(x[0], pts(x), x[4] / 1000) for x in L]
for i, (a, p, r) in enumerate(Q):
    for b, q, s in Q[i + 1:]:
        if a.rstrip("x") == b.rstrip("x") or not len(p) or not len(q): continue
        g = float(cKDTree(q).query(p)[0].min()) - r - s
        if g < .03: R["lines"].append([a, b, round(g, 3)])
W = pts(next(x for x in L if x[0] == "A-SP-03x")); lp = np.unique(np.round(np.concatenate([sample(P[d], .02) for d in ("75", "90")]), 2), axis=0); R["exhaust duct to the open leaf"] = round(float(cKDTree(W).query(lp)[0].min()) - .05, 3)
bad = [k for k, x in R["leaf"].items() if x != "in its frame" and x[0] < .02] + [x for x in R["lines"] if x[2] < .01] + (["duct"] if R["exhaust duct to the open leaf"] < .02 else []); R["bad"] = bad; R["passes"] = not bad; json.dump(R, open(sys.argv[3], "w"), indent=1); print(json.dumps(R)[:1500])
