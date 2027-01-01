"""E-563: can a person on the floor bring a pole to a light head up high? The pole (4.5 cm, head 11 cm wide, 30 degrees at most from upright) must go free from two hands to the head. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np
def pole(T,body,B,CL,t,I):
    R={}; t=np.array(t,float); V=lambda k:I[k]["v"]; r=V("pole_r_m"); hr=V("pole_head_r_m"); hl=V("pole_head_len_m"); amax=np.radians(V("pole_angle_deg")); hand=V("pole_hand_y_m")
    tip=t-[0,V("pole_under_m"),0]; m=np.tan(amax)*(tip[1]-hand)
    G=np.array([(x,z) for x in np.arange(t[0]-m,t[0]+m+.01,.05) for z in np.arange(t[2]-m,t[2]+m+.01,.05)]); G=G[np.hypot(G[:,0]-t[0],G[:,1]-t[2])<=m]; G=G[np.argsort(np.hypot(G[:,0]-t[0],G[:,1]-t[2]))]
    for k,b in B.items():
        R[k]=None; ok={}
        for x,z in G:
            s=np.array([x,hand,z]); v=tip-s; L=np.linalg.norm(v); d=np.arange(0,L,.03); q=s+np.outer(d/L,v); need=np.where(d>L-hl,hr,r); 
            if (T.query(q,distance_upper_bound=.3)[0]<need+.005).any(): continue
            # the person stands 0.30 to 0.45 m beside the lower end of the pole
            for a in np.arange(0,2*np.pi,np.pi/6):
                X=np.array([[x+.38*np.cos(a),z+.38*np.sin(a)]])
                if body(T,X,0.,b)[0]: R[k]=dict(way="pole",hand=[round(float(x),2),hand,round(float(z),2)],at=[round(float(u),2) for u in X[0]],angle=round(float(np.degrees(np.arccos(v[1]/L))),1),length=round(float(L),2)); break
            if R[k]: break
    return R
if __name__=="__main__":
    import sys,json
    sys.argv=["x","try1.json","o"]+sys.argv[1:]; exec(open("reach563_A7.py").read().split("def main")[0]); I.update({"pole_r_m":{"v":.023},"pole_head_r_m":{"v":.055},"pole_head_len_m":{"v":.34},"pole_angle_deg":{"v":30},"pole_hand_y_m":{"v":1.25},"pole_under_m":{"v":.06}})
    for g in sys.argv[3:]:
        P,N=cloud(g); T=cKDTree(P); low=cKDTree(P[~((N=="TEL-Gn")&(P[:,1]>2.5)&(np.abs(np.abs(P[:,0])-1.105)>.05))])
        for n,t in {"air R":(.95,3.94,-.39),"air L":(-.95,3.94,-.39),"smoke ceiling":(.75,4.58,.9),"smoke 2":(-1.11,4.2,3.3),"gas":(1.5,2.72,7.74)}.items(): print(g,n,pole(T,body,B,CL,t,I),"| lifts down:",pole(low,body,B,CL,t,I))
