"""Runs a Mars to Table drawing program statement by statement. A missing input becomes a marker (value shown as
[?file:key]) instead of stopping the run, so every sheet that can still be drawn is drawn and the gaps are named.
Usage: harness.py PROGRAM.py OUTDIR  (run from the E071 folder)"""
import ast,sys,os,json,builtins,traceback
PROG,OUT=sys.argv[1],sys.argv[2]; sys.argv=[PROG,OUT]; sys.path.insert(0,os.getcwd()); ERR=[]; GAPS={}
class Gap(float):
    def __new__(c,p): o=float.__new__(c,'nan'); o.p=p; return o
    def _n(s,*a,**k): return s
    def __getitem__(s,k): return Gap(f"{s.p}/{k}")
    def get(s,k,d=None): return Gap(f"{s.p}/{k}")
    def __format__(s,f): GAPS[s.p]=GAPS.get(s.p,0)+1; return f"[?{s.p}]"
    def __str__(s): return format(s,'')
    __repr__=__str__
    def __iter__(s): raise ValueError('gap iterated '+s.p)
    def __bool__(s): return True
    def items(s): raise ValueError('gap iterated '+s.p)
    values=keys=items
for op in 'add radd sub rsub mul rmul truediv rtruediv neg abs pow rpow floordiv mod'.split(): setattr(Gap,f'__{op}__',Gap._n)
Gap.__round__=Gap._n
_open=builtins.open; _load=json.load
class NoFile:
    def __init__(s,p): s.p=p
    def __enter__(s): return s
    def __exit__(s,*a): pass
    def read(s,*a): raise FileNotFoundError(s.p)
def op2(p,mode='r',*a,**k):
    try: return _open(p,mode,*a,**k)
    except FileNotFoundError:
        if 'r' in mode and str(p).endswith('.json'): return NoFile(str(p))
        raise
class RD(dict):
    def __missing__(s,k): return Gap(f"{getattr(s,'p','')}/{k}")
def wrap(d,p):
    if isinstance(d,dict): r=RD({k:wrap(v,f"{p}/{k}") for k,v in d.items()}); r.p=p; return r
    return [wrap(v,f"{p}/{i}") for i,v in enumerate(d)] if isinstance(d,list) else d
def ld(f,*a,**k):
    if isinstance(f,NoFile): return Gap(os.path.basename(f.p).replace("results_","").replace(".json",""))
    d=_load(f,*a,**k)
    if isinstance(d,dict) and "_reconstructed" in d: d.pop("_source",None); d.pop("_reconstructed"); return wrap(d,os.path.basename(f.name).replace("results_","").replace(".json",""))
    return d
builtins.open=op2; json.load=ld
PINS=_load(_open(os.environ['M2T_PINS'])) if os.environ.get('M2T_PINS') else {}
import lib_draw as _L
_t0=_L.Sheet.t
def _t(self,x,y,s,*a,**k):
    if '[?' in str(s): s=PINS.get(f"{self.m['sheet']}|{s}|{x:.2f}|{y:.2f}",s)
    return _t0(self,x,y,s,*a,**k)
_L.Sheet.t=_t
def run(path,ns):
    src=_open(path).read(); tree=ast.parse(src)
    for st in tree.body:
        if isinstance(st,ast.Expr) and isinstance(st.value,ast.Call) and getattr(st.value.func,'id','')=='exec':
            f=st.value.args[0].func.value.args[0].value; run(f,ns); continue
        try: exec(compile(ast.Module([st],[]),path,'exec'),ns)
        except Exception as e: ERR.append((path,st.lineno,type(e).__name__,str(e)[:160]))
ns={'__name__':'__main__','__file__':os.path.abspath(PROG)}; run(PROG,ns)
_json=json.dumps(dict(errors=ERR,gaps=GAPS),indent=1); _open(os.path.join(OUT,'harness_log.json'),'w').write(_json)
print('errors',len(ERR),'gaps',len(GAPS)); [print(*e) for e in ERR[:60]]
