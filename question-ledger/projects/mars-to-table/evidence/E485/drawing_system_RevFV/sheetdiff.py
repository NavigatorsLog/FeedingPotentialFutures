import json,sys,glob,os,collections,subprocess
a,b=sys.argv[1:3]
def texts(p):
    t=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout; return [' '.join(l.split()) for l in t.splitlines() if l.strip()]
import difflib
for p in sorted(glob.glob(a+'/*.pdf')):
    n=os.path.basename(p); q=b+'/'+n
    if not os.path.exists(q): print('missing',n); continue
    x,y=texts(p),texts(q)
    d=[l for l in difflib.unified_diff(x,y,lineterm='',n=0) if l[0] in '+-' and not l.startswith(('+++','---'))]
    if d: print('=====',n,len(d)); [print(l[:230]) for l in d[:int(sys.argv[3]) if len(sys.argv)>3 else 12]]
