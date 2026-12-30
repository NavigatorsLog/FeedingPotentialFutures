"""E-528 R3: how much of the soil cover can be seen through? Rays straight at each shell from outside. Usage: rays.py PAGE_DIR OUT.json. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys, base64
import numpy as np
from playwright.async_api import async_playwright
JS = r"""()=>{const f=__fpf,T=f.T,o=f.outside_()||null,u=f.outNow().userData,L=[];for(const g of [u.coverBack,u.coverFront]){g.updateMatrixWorld(true);g.traverse(e=>{if(!e.isInstancedMesh||e.userData.posts)return;let p=e;while(p&&p.userData.part!=='COVER')p=p.parent;if(!p||e.count<200)return;const G=e.geometry,P=G.attributes.position,I=G.index,b=G.attributes.bend,m=new T.Matrix4(),v=new T.Vector3();for(let i=0;i<e.count;i++){e.getMatrixAt(i,m);const c=[];for(let k=0;k<P.count;k++){v.fromBufferAttribute(P,k);if(b){const x=v.x,y=v.y,z=v.z,k=b.getX(i),m2=b.getY(i),W0=b.getZ(i),w=b.getZ(i)*b.getW(i),kk=k*b.getW(i);v.set(x*(1+y*k+z*W0),y-.5*x*x*kk*(1+y*k)-.5*z*z*m2*(1+y*m2),z*(1+y*m2)-.5*x*x*w)}v.applyMatrix4(m).applyMatrix4(e.matrixWorld);c.push(v.x,v.y,v.z)}for(let k=0;k<I.count;k++){const q=I.getX(k)*3;L.push(c[q],c[q+1],c[q+2])}}})}const a=new Float32Array(L);let s='';const by=new Uint8Array(a.buffer);for(let i=0;i<by.length;i+=32768)s+=String.fromCharCode.apply(null,by.subarray(i,i+32768));return btoa(s)}"""
VES = [["C1", 4.35, -10.08, 12.67], ["G2", 13.05, -10.58, 13.667], ["G4", 21.75, -10.58, 13.667], ["G1", 4.35, 10.58, 13.667], ["G3", 13.05, 10.58, 13.667]]; A, R, HD, SR = 1.275, 3.85, 1.925, 1.72; GY = -(R - A)
def rays(n, seed=528):
    r = np.random.default_rng(seed); O = []; D = []; who = []
    while len(O) < n:
        k = r.integers(0, 6); phi = r.uniform(-np.pi / 2, np.pi / 2)          # only the top half: below the widest line the soil is an upright wall
        if k == 5: x = r.uniform(0, 26.1); nrm = np.array([0, np.cos(phi), np.sin(phi)]); p = np.array([x, A, 0]) + SR * nrm; w = "SP"
        else:
            w, vx, vz, L = VES[k]
            if r.uniform() < .78: z = r.uniform(-L / 2, L / 2); nrm = np.array([np.sin(phi), np.cos(phi), 0]); p = np.array([vx, A, vz + z]) + R * nrm
            else:
                t = np.arccos(r.uniform(0, 1)); s = r.choice([-1, 1]); c, q = np.sin(t), np.cos(t); p0 = np.array([R * c * np.sin(phi), R * c * np.cos(phi), s * HD * q]); nrm = p0 / np.array([R * R, R * R, HD * HD]); nrm /= np.linalg.norm(nrm); p = np.array([vx, A, vz + s * L / 2]) + p0
        o = p + nrm * 1.4; bad = np.hypot(p[0] - 4.35, p[1] - 1.02) < 1.75 and p[2] < -16                # the Lookout
        for (w2, x2, z2, L2) in VES:                                                                      # the ray's way must not end inside another room, or start in one's soil
            if w2 != w and all(abs(a) < b for a, b in ((o[0] - x2, R + .6), (o[2] - z2, L2 / 2 + HD + .6))) and o[1] < A + R + .6: bad = True
        if w != "SP" and abs(o[2]) < SR + .8 and -.5 < o[0] < 26.6 and o[1] < A + SR + .8: bad = True
        if w == "SP" and any(abs(p[0] - x2) < R + .8 and abs(p[2]) > .8 for _, x2, _, _ in VES): bad = True
        if bad: continue
        O.append(o); D.append(-nrm); who.append(w)
    return np.array(O), np.array(D), np.array(who)
def thru(tri, O, D):
    a = tri[:, 0]; e1 = tri[:, 1] - a; e2 = tri[:, 2] - a; c = tri.mean(1); rad = np.linalg.norm(tri - c[:, None], axis=2).max(1); hit = np.zeros(len(O), bool)
    for i in range(len(O)):
        w = c - O[i]; t = w @ D[i]; k = np.nonzero((((w - t[:, None] * D[i]) ** 2).sum(1) < rad ** 2) & (t > -1) & (t < 1.40 + 1))[0]
        if not len(k): continue
        h = np.cross(D[i], e2[k]); d = (e1[k] * h).sum(1); ok = np.abs(d) > 1e-9; f = np.where(ok, 1 / np.where(ok, d, 1), 0); s = O[i] - a[k]; u = f * (s * h).sum(1); q = np.cross(s, e1[k]); v = f * (q @ D[i]); T = f * (e2[k] * q).sum(1); hit[i] = (ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (T > 0) & (T < 1.40)).any()
    return ~hit
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
        x = await b.new_context(viewport={"width": 412, "height": 760}, is_mobile=True, has_touch=True)
        for site in ("mars", "moon"):
            c = await x.new_page(); await c.goto(f"file://{sys.argv[1]}/base.html?place=outside&site={site}&shot=1", timeout=120000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000)
            js = JS.replace("f.outside_()||null", "null").replace("f.outNow()", "f.outg()") if await c.evaluate("()=>!!__fpf.outg") else JS.replace("f.outside_()||null", "null").replace("f.outNow().userData", "(()=>{let r=null;f.scene.traverse(e=>{if(e.userData.coverBack)r=e.userData});return r})()")
            s = await c.evaluate(js); tri = np.frombuffer(base64.b64decode(s), np.float32).reshape(-1, 3, 3).astype(float); N = int(sys.argv[3]) if len(sys.argv) > 3 else 20000; O, D, w = rays(N); g = thru(tri, O, D)
            out[site] = dict(triangles=len(tri), rays=N, through_share=round(float(g.mean()), 4), by_part={k: round(float(g[w == k].mean()), 4) for k in sorted(set(w))}, some=[[k, *[round(float(v), 2) for v in O[i] + D[i] * 1.4]] for i in np.nonzero(g)[0][:12] for k in [w[i]]]); print(site, {k: v for k, v in out[site].items() if k != "some"}); await c.close()
        await b.close()
    json.dump(out, open(sys.argv[2], "w"), indent=1)
asyncio.run(main())
