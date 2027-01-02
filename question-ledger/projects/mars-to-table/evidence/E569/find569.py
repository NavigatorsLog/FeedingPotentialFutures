"""E-569: finder of free places. from find569 import *; free(size,(x0,x1),(y0,y1),(z0,z1),clear=.02) gives centres where a box stands free in all four rooms and inside the liner. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np
C=.02; LO=np.array([-3.64,-2.40,-8.7]); N=(364,370,870); O=np.unpackbits(np.load("/home/claude/e569w/occ_all.npz")["o"])[:np.prod(N)].reshape(N).astype(bool)
g=[LO[i]+C*np.arange(N[i]) for i in range(3)]; X,Y,Z=g
def dome(z): d=np.clip((np.abs(z)-13.667/2)/(1.925-.1),0,1); return 3.699*np.sqrt(1-d*d)
RZ=dome(Z); r2=(X[:,None]**2+(Y[None,:]-1.275)**2); IN=np.zeros(N,bool)
for k in range(N[2]): IN[:,:,k]=np.sqrt(r2)<RZ[k]-.03
B=O|~IN; S=np.zeros((N[0]+1,N[1]+1,N[2]+1),np.int32); S[1:,1:,1:]=B.cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32).cumsum(2,dtype=np.int32)
def count(lo,hi):
    a=np.maximum(0,np.floor((np.array(lo)-LO)/C).astype(int)); b=np.minimum(N,np.ceil((np.array(hi)-LO)/C).astype(int)+1); x0,y0,z0=a; x1,y1,z1=b
    return S[x1,y1,z1]-S[x0,y1,z1]-S[x1,y0,z1]-S[x1,y1,z0]+S[x0,y0,z1]+S[x0,y1,z0]+S[x1,y0,z0]-S[x0,y0,z0]
def free(size,xr,yr,zr,clear=.02,step=.04,tol=0,top=12,key=None):
    s=np.array(size)/2+clear; out=[]
    for x in np.arange(xr[0]+s[0],xr[1]-s[0]+1e-6,step):
        for y in np.arange(yr[0]+s[1],yr[1]-s[1]+1e-6,step):
            for z in np.arange(zr[0]+s[2],zr[1]-s[2]+1e-6,step):
                c=np.array([x,y,z]); 
                if count(c-s,c+s)<=tol: out.append((round(x,2),round(y,2),round(z,2)))
    if key: out.sort(key=key)
    return out[:top] if top else out
def isfree(c,size,clear=.01): s=np.array(size)/2+clear; c=np.array(c); return int(count(c-s,c+s))
