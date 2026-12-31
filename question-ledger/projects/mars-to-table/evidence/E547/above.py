"""What is straight above a point? Triangles from dump_lines. usage: above.py SPACE x:z,x:z y0"""
import json,sys,numpy as np
w,pts,y0=sys.argv[1],[tuple(map(float,p.split(':'))) for p in sys.argv[2].split(',')],float(sys.argv[3]); d=json.load(open(f'/tmp/dl_e547/{w}.json')); a=np.load(f'/tmp/dl_e547/{w}.npy'); own=[]
for m in d['meshes']: own+=[(m['part'],m['mat'])]*m['n']
own=np.array([f'{p}|{q}' for p,q in own])
def up(x,z):
    t=a; A,B,C=t[:,0],t[:,1],t[:,2]; P=np.array([x,z]); a2,b2,c2=A[:,[0,2]],B[:,[0,2]],C[:,[0,2]]
    D=(b2[:,1]-c2[:,1])*(a2[:,0]-c2[:,0])+(c2[:,0]-b2[:,0])*(a2[:,1]-c2[:,1]); ok=np.abs(D)>1e-9; D[~ok]=1
    u=((b2[:,1]-c2[:,1])*(P[0]-c2[:,0])+(c2[:,0]-b2[:,0])*(P[1]-c2[:,1]))/D; v=((c2[:,1]-a2[:,1])*(P[0]-c2[:,0])+(a2[:,0]-c2[:,0])*(P[1]-c2[:,1]))/D; k=ok&(u>=0)&(v>=0)&(u+v<=1); y=u*A[:,1]+v*B[:,1]+(1-u-v)*C[:,1]; k&=y>y0
    i=np.where(k)[0]; i=i[np.argsort(y[i])]; out=[]
    for j in i:
        if own[j].startswith('SIGN') or own[j].startswith('ESCL'): continue
        s=(own[j],round(float(y[j]),3))
        if not out or out[-1][0]!=s[0]: out.append(s)
    return out[:4]
if __name__=='__main__':
    for x,z in pts: print(x,z,up(x,z))
