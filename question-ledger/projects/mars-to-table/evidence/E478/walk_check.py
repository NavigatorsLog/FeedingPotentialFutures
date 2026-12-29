"""E-478: walk through every room by script; each step must say ok. Usage: python3 walk_check.py PAGE_DIR. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1200,'height':760}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300]))
        await pg.goto(f'file://{sys.argv[1]}/base.html?shot=1&detail=low'); await pg.wait_for_function('window.__fpf&&window.__fpf.ready',timeout=60000)
        r=await pg.evaluate('''()=>{const f=__fpf,out=[]; f.ren.setAnimationLoop(null); f.go('spine',{cut:true}); f.setWalk(true); const p=f.cam.position; const go=(tx,tz,max=4000)=>{let n=0; f.keys.KeyW=1; while(Math.hypot(p.x-tx,p.z-tz)>.12&&n++<max){f.aim(Math.atan2(p.x-tx,p.z-tz),0); f.step(1/30)} f.keys.KeyW=0; return Math.hypot(p.x-tx,p.z-tz)<.13?'ok':'stuck at '+p.x.toFixed(2)+','+p.z.toFixed(2)};
          const log=(k,v)=>out.push(k+': '+v+' ['+f.st.place+' '+(f.zone.n||'spine')+']');
          log('start',p.toArray().map(v=>v.toFixed(2)));
          log('to hatch 2',go(8.7,0)); log('into segment 1',go(8.0,-.4)); log('past ESB-01',go(6.5,-.65)); log('to C1/G1 doors',go(4.35,-.3)); log('into C1',go(4.35,-3.2)); log('down C1',go(4.35,-9)); 
          const W=(n,x,z)=>{const v=f.R[n].localToWorld(f.V(x,0,z));return [v.x,v.z]}; log('C1 dining',go(...W('C1',-.1,4.9))); log('C1 galley',go(...W('C1',1.8,4.9))); log('galley aisle',go(...W('C1',1.8,.2))); log('back',go(...W('C1',1.8,4.9))); log('back2',go(...W('C1',-.1,4.9))); log('C1 far',go(...W('C1',0,7.0))); log('Lookout',go(...W('C1',0,10.4)));
          log('return',go(...W('C1',0,7.0))); log('r2',go(...W('C1',-.1,4.9))); log('r3',go(...W('C1',-.1,-5.5))); log('r3b',go(...W('C1',0,-7.6))); log('r4',go(4.35,-1.4)); log('into G1',go(4.35,1.5)); log('G1 in',go(4.35,3.4)); log('G1 far',go(...W('G1',0,6.6))); log('G1 side',go(...W('G1',2.15,6.6))); log('G1 side aisle',go(...W('G1',2.15,-6.6))); log('eye',p.y.toFixed(2)); log('G1 door',go(...W('G1',0,-6.7))); log('out',go(4.35,1.0)); log('spine again',go(4.35,0));
          // try to walk through things: random walk, must always stay on an allowed floor
          return out}''')
        print('\n'.join(r)); print(er); await b.close()
asyncio.run(m())
