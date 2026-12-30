"""E-528: reads everything that can be seen, because whole shells now come from the same objects as in the Outside view. The E-484 step check, with every step from the beds on 14 days later, because the wider beds need 102 m3 more soil (E-501). Usage: python3 stage_check_E502.py PAGE_DIR OUT.json
AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys
from playwright.async_api import async_playwright
JS=r'''()=>{const f=__fpf,T=f.T,out={parts:[],stages:[]};f.stage(7,{cut:true});const g=f.scene;g.updateMatrixWorld(true);
const pid=e=>{while(e&&!e.userData.part)e=e.parent;return e?.userData.part},vis=e=>{while(e){if(!e.visible)return false;e=e.parent}return true};
const box=(id,seen)=>{const b=new T.Box3();g.traverse(e=>{if(e.isMesh&&pid(e)===id&&(!seen||vis(e)))b.expandByObject(e,!e.isInstancedMesh)});return b};
const V=new T.Vector3();for(const id of ["MARK","BED","STAND","CRANE","CARRIER","DIGGER","INSUL","COVER","SHL-SP","SHL-C1","SHL-Gn","XO","GJ"])out.parts.push([id,!box(id).isEmpty()]);
for(let i=0;i<8;i++){f.stage(i,{cut:true});g.updateMatrixWorld(true);const s=new Set();g.traverse(e=>{if(e.isMesh&&vis(e))s.add(pid(e))});let bags=0;g.traverse(e=>{if(e.isInstancedMesh&&vis(e)&&pid(e)==="COVER")bags+=e.count});out.stages.push([f.stages[i][0],[...s].sort(),bags])}
f.stage(2,{cut:true});g.updateMatrixWorld(true);let sp=box("SHL-SP",true);out.belly=sp.min.y-f.GY;out.corridor=sp.max.x-sp.min.x;out.corridorAcross=sp.max.y-sp.min.y;
f.stage(4,{cut:true});g.updateMatrixWorld(true);const c1=box("SHL-C1",true).getSize(V.clone());out.commonsLength=c1.z;out.across=c1.y;const G1=new T.Box3();g.traverse(e=>{if(e.isMesh&&vis(e)&&pid(e)==="SHL-Gn"&&!e.isInstancedMesh){const b=new T.Box3().setFromObject(e,true);if(b.min.z>1)G1.union(b)}});out.growthLength=G1.max.z-G1.min.z;out.nearestToGround=G1.min.y-f.GY;
f.stage(7,{cut:true});g.updateMatrixWorld(true);const cv=box("COVER",true);out.coverTop=cv.max.y-(f.G.AXIS+f.G.R);out.coverSide=(4.35-3.85)-cv.min.x;out.coverEnd=cv.max.z-G1.max.z;return out}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--allow-file-access-from-files"]); pg=await b.new_page(viewport={"width":900,"height":600})
        await pg.goto(f"file://{sys.argv[1]}/base.html?place=build&shot=1&detail=high"); await pg.wait_for_function("window.__fpf&&__fpf.ready",timeout=240000); r=await pg.evaluate(JS); await b.close()
    A=json.load(open("/home/claude/e484/results_E484_A4.json")); R={i:(s,e) for i,s,e in A["rows_middle"]}
    X=14; want=[R["K2"][1],R["P3"][1]+X,R["S2"][1]+X,None,R["G1c"][1]+X,R["T1"][1]+X,R["U7"][1]+X,R["T3"][1]+X]
    s=r["stages"]; ck={"every part is in the model":all(x[1] for x in r["parts"]),"days match the schedule":all(w is None or w==a[0] for w,a in zip(want,s)) and R["C1b"][0]+X<s[3][0]<R["C1b"][1]+X,
     "corridor belly 2.13 m up":abs(r["belly"]-2.13)<.08,"corridor 17.4 m":abs(r["corridor"]-17.4)<.2,"growth room 17.52 m":abs(r["growthLength"]-17.52)<.1,"commons 16.52 m":abs(r["commonsLength"]-16.52)<.1,"7.7 m across":abs(r["across"]-7.7)<.1,"rooms touch the ground line":abs(r["nearestToGround"])<.05,
     "cover at least 0.5 m on top, side and end":min(r["coverTop"],r["coverSide"],r["coverEnd"])>=.5,"cover under 0.75 m":max(r["coverTop"],r["coverSide"],r["coverEnd"])<=.75,"soil two thirds done at day 243":.6<s[6][2]/s[7][2]<.72,"no soil before the insulation":all("COVER" not in x[1] for x in s[:6]),"no crane once covered":"CRANE" not in s[7][1]}
    r["checks"]=ck; r["verdict"]="PASS" if all(ck.values()) else "FAIL"; json.dump(r,open(sys.argv[2],"w"),indent=1); print(json.dumps({k:v for k,v in r.items() if k!="stages"},indent=1)); print([(a[0],a[2]) for a in s])
asyncio.run(main())
