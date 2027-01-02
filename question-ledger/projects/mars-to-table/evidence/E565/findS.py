"""E-565: new places for the corridor's lamps. python3 findS.py DUMP LAMPSPOTS.js SPACE  AI safety gate not yet passed; human review required (DR-25)."""
import sys; A_=sys.argv[:]; exec(open("find565.py").read().split('if __name__')[0].replace("ar = sys.argv","ar=['x']"))
g=A_[3]; S,W,T=scene(A_[1],g); q,b=points(PP,g); L=[l for l in lamps(A_[2]) if l[0]==g]; B=light(S,L,q,b)
for l,r in zip(L,B): print(l,'alone covers',int((r>0).sum()),'of',len(q))
print('now',verdict(B)); lo,hi=q[:,0].min()-.4,q[:,0].max()+.4
X,Z=[a.ravel() for a in np.meshgrid(np.arange(lo,hi,.08),np.arange(-1.0,1.01,.08))]; up=np.tile([0.,1,0],(len(X),1)); H=[];who=None
for a,c in ((0,0),(HX,HZ),(HX,-HZ),(-HX,HZ),(-HX,-HZ)):
    t,d=cast(S,np.c_[X+a,np.full(len(X),b+1.95),Z+c],up); n=np.array([W[i].split('|')[0] if i>=0 else '' for i in t]); H.append(b+1.95+d); who=n if who is None else np.where(who==n,who,'*')
H=np.array(H).T; C=[]
for i in range(len(X)):
    h=H[i]
    if who[i] in('','*') or h.max()>b+2.75 or np.ptp(h)>.004 or h.min()-HY<b+I["head_room_m"]: continue
    c=np.array([X[i],h.min(),Z[i]])
    if box_free(c,T,W,who[i]): C.append([g,round(float(X[i]),3),round(float(h.min()),3),round(float(Z[i]),3),'on',who[i]])
import collections; print(len(C),'places on',collections.Counter(c[5] for c in C)); AC=light(S,C,q,b); res=[]
for i in range(len(L)):
    K=np.delete(B,i,0)
    for j in range(len(C)):
        if min(np.hypot(C[j][1]-L[k][1],C[j][3]-L[k][3]) for k in range(len(L)) if k!=i)<.3: continue
        v=verdict(np.concatenate([K,AC[j:j+1]])); res.append((v['ok'],v['one_dead'],v['least'],i,C[j],v))
res.sort(key=lambda r:(-r[0],-min(r[1]/.55,r[2]/1.1)))
for r in res[:6]: print('move',L[r[3]][1:4],'to',r[4][1:],r[5])
add=sorted(((verdict(np.concatenate([B,AC[j:j+1]])),C[j]) for j in range(len(C))),key=lambda r:(-r[0]['ok'],-min(r[0]['one_dead']/.55,r[0]['least']/1.1)))
for r in add[:4]: print('add',r[1][1:],r[0])
