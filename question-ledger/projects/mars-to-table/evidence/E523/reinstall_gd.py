"""E-523: put the rebuilt Rev GD over the first Rev GD, which was never published. From the repository root. AI safety gate not yet passed; human review required (DR-25)."""
import glob, hashlib, io, json, os, subprocess
from PIL import Image
B="/home/claude/draw_build/out_GD2"; ED="question-ledger/projects/mars-to-table/evidence/drawings"; SD="site/drawings"; K=("sheet","title","title_block","texts","symbols","lines","holds","hold_refs")
r=json.load(open("site/release.json",encoding="utf-8")); assert r["drawing_revision"]=="GD"; pub=json.loads(subprocess.run(["git","show","HEAD:site/release.json"],capture_output=True,check=True).stdout); assert pub["drawing_revision"]=="GC", "GD is already published"
S=sorted(os.path.basename(p)[:-5] for p in glob.glob(f"{ED}/D-*.json")); pages={}; ch=[]
for s in S:
    m=json.load(open(f"{B}/manifest_{s}.json")); assert m["title_block"]["rev"]=="GD" and not any("[?" in t["text"] for t in m["texts"]),s
    old=open(f"{ED}/{s}.json",encoding="utf-8").read(); new=json.dumps({k:m[k] for k in K},indent=1,ensure_ascii=json.dumps(json.loads(old),indent=1)==old); pdf=glob.glob(f"{SD}/{s}_*.pdf"); nw=glob.glob(f"{B}/{s}_*.pdf"); assert len(pdf)==1==len(nw) and os.path.basename(pdf[0])==os.path.basename(nw[0]),s
    pages[m["title_block"]["sheet"].split()[0]]=pdf[0]; ot={t["text"] for t in json.loads(old)["texts"]}; nt={t["text"] for t in m["texts"]}
    if len(ot^nt)>2: ch.append((s,len(ot^nt)))
    open(f"{ED}/{s}.json","w",encoding="utf-8").write(new); open(pdf[0],"wb").write(open(nw[0],"rb").read()); stem=pdf[0][:-4]
    im=Image.open(io.BytesIO(subprocess.run(["pdftoppm","-r","150","-png","-singlefile",pdf[0]],capture_output=True,check=True).stdout)).convert("RGB"); assert im.size==(2550,1650)
    im.save(stem+"_full.webp",quality=82,method=6); im.resize((900,582),Image.LANCZOS).save(stem+"_thumb.webp",quality=80,method=6)
b=f"site/files/{r['package_pdf']}"; subprocess.run(["pdfunite"]+[pages[str(i)] for i in range(1,len(S)+1)]+[b],check=True); r["package_sha256"]=hashlib.sha256(open(b,"rb").read()).hexdigest(); open("site/release.json","w",encoding="utf-8").write(json.dumps(r,indent=1,ensure_ascii=False)); print(len(S),"sheets; text changed beyond the title block on",ch)
