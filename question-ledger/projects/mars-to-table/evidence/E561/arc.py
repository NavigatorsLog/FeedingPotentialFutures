import numpy as np, sys
exec(open('route561.py').read().split('if __name__')[0])
from scipy.ndimage import distance_transform_edt as edt
g.e=edt(~g.occ)*C; np.save('occ0.npy',g.occ)
m=np.array([]) 
# liner circle: inner radius at a section
z=-7.0; k=int((z-LO[2])/C); pts2=np.argwhere(g.occ[:,:,k])*C+LO[:2]; pts2=pts2[pts2[:,1]>1.0]; 
best=min(((abs(np.hypot(pts2[:,0],pts2[:,1]-y)-np.median(np.hypot(pts2[:,0],pts2[:,1]-y)))<.03).sum()*-1,y) for y in np.arange(1.0,1.6,.02)); y0=best[1]; r=np.hypot(pts2[:,0],pts2[:,1]-y0); h,e=np.histogram(r,bins=np.arange(2.5,4.0,.03)); print('centre',y0,[(round(a,2),int(b)) for a,b in zip(e,h) if b>20])
f=lambda p: g.e[tuple(np.rint((np.array(p)-LO)/C).astype(int))]
for z in np.arange(-7.9,-6.2,.12):
    o=[]
    for R in (3.60,3.54,3.48,3.42):
        for s in (1,-1):
            t=[]
            for y in np.arange(2.0,4.34,.05):
                x=s*np.sqrt(max(0,R*R-(y-y0)**2)); t.append((f((x,y,z)),round(y,2),round(x,2)))
            o.append((R,s,round(float(min(t)[0]),3),min(t)[1]))
    print(round(z,2),o)
for s in (1,-1):
    for x in (3.58,3.55,3.52,3.49,3.46): print(s,x,round(min(f((s*x,2.0,z)) for z in np.arange(-6.6,6.95,.03)),3),round(min(f((s*x,1.94,z)) for z in np.arange(-6.6,6.95,.03)),3))
