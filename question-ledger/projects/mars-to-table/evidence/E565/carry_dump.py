"""E-565: the plants on the tray in the robot's hooks, room by room, for both sides, at x 0, z 0, 1 m. python3 carry_dump.py PAGE OUT_DIR   AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, base64, sys, numpy as np
from playwright.async_api import async_playwright
GET=r"""([w,s])=>{const f=__fpf,T=f.T,g=f.R[w],u=g.userData;u.setArm(0,1,0,s,1,0);g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),e=u.carry.userData.crop,P=[],q=e.geometry.index?e.geometry.toNonIndexed():e.geometry,a=q.attributes.position,v=new T.Vector3(),m=new T.Matrix4(),b=inv.clone().multiply(e.matrixWorld);e.scale.y;for(let i=0;i<e.count;i++){e.getMatrixAt(i,m);m.premultiply(b);for(let k=0;k<a.count;k++){v.fromBufferAttribute(a,k).applyMatrix4(m);P.push(v.x,v.y,v.z)}}const B=new Uint8Array(new Float32Array(P).buffer);let t='';for(let k=0;k<B.length;k+=32768)t+=String.fromCharCode(...B.subarray(k,k+32768));return [t.length,btoa(t),e.userData.part,e.scale.y,u.row?.crop]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]); c=await b.new_page(viewport={"width":500,"height":400}); await c.goto(f"file://{sys.argv[1]}/base.html?place=growth&site=moon&shot=1&lite=0"); await c.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); await c.evaluate("()=>{const f=__fpf;f.ren.setAnimationLoop(null);for(const n of ['G1','G2','G3','G4'])f.room(n)}")
        D={}
        for w in ("G1","G2","G3","G4"):
            await c.evaluate("(w)=>{const f=__fpf;f.st.room=w;f.robotAt(0);const c=f.R[w].userData.carry.userData.crop;c.scale.set(1,1,1)}",w)
            for s in (1,-1): n,a,p_,sc,cr=await c.evaluate(GET,[w,s]); D[f"{w} {s}"]=np.frombuffer(base64.b64decode(a),np.float32).reshape(-1,3,3); x=D[f"{w} {s}"].reshape(-1,3); print(w,s,p_,cr,sc,len(x)//3,x.min(0).round(2),x.max(0).round(2))
        np.savez_compressed(f"{sys.argv[2]}/carried.npz",**D)
        await b.close()
asyncio.run(main())
