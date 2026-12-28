"""Pixel comparison of built sheets with published PDFs. Usage: pixdiff.py BUILT_DIR PUBLISHED_DIR [dpi]"""
import sys,os,glob,subprocess,tempfile,json
import numpy as np
from PIL import Image
TOL=int(os.environ.get('TOL','0'))   # grey levels ignored; 0 = none
B,P=sys.argv[1:3]; dpi=sys.argv[3] if len(sys.argv)>3 else '110'; out={}
def img(f):
    t=tempfile.mktemp(); subprocess.run(['pdftoppm','-r',dpi,'-gray','-singlefile',f,t],check=True); a=np.asarray(Image.open(t+'.pgm')).astype(int); os.remove(t+'.pgm'); return a
for f in sorted(glob.glob(P+'/D-*.pdf')):
    s=os.path.basename(f)[:5]; g=[x for x in glob.glob(f'{B}/{s}_*.pdf')]
    if len(g)!=1: out[s]='files '+str(len(g)); continue
    a,b=img(f),img(g[0])
    if a.shape!=b.shape: out[s]='size'; continue
    d=np.abs(a-b)>TOL; n=int(d.sum())
    if n: ys,xs=np.where(d); out[s]=(n,[round(float(v)/float(dpi),2) for v in(xs.min(),a.shape[0]-ys.max(),xs.max(),a.shape[0]-ys.min())])
print('sheets',len(glob.glob(P+'/D-*.pdf')),'different',len(out)); print(json.dumps(out,indent=0))
