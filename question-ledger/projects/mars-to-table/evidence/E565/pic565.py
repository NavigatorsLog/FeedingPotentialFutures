"""E-565: picture, the least light on the ways of the growth rooms before and after. AI safety gate not yet passed; human review required (DR-25)."""
import sys; sys.argv=["x"]; exec(open("fine.py").read().split('if __name__')[0]); import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
R={}
for tag,dl,f in (("old","/tmp/dl_564","/home/claude/e502_walk/src_before_E565/lampspots.js"),("new","/tmp/dl_565","lampspots_final.js")):
    L0=lamps(f)
    for g in ("G1","G2","G3","G4"):
        shapes(g); SF,T,W=fixed(dl,g); SL=small(np.concatenate([T,PO["rest lifts"]])); q,b=points(PP,g); L=[l for l in L0 if l[0]==g]; E,M=full(SL,L,q,b); U=under(q,b); D=np.where(U,99,E-M).min((0,1,2)); E=np.where(U,99,E).min((0,1,2)); R[tag,g]=(q,E,D,L); print(tag,g,(E<1.1).sum(),(D<.55).sum(),len(q))
fig,ax=plt.subplots(2,4,figsize=(7.6,11.2),facecolor="#fcfcfb"); cm=ListedColormap(["#c6dbef","#85b7e0","#4a90cf","#1f6bb0","#0b4382"]); nb=BoundaryNorm([1.1,3,6,12,20,45],5)
for r,tag in enumerate(("old","new")):
    for c,g in enumerate(("G1","G2","G3","G4")):
        a=ax[r,c]; q,E,D,L=R[tag,g]; bad=E<1.1; weak=(~bad)&(D<.55); ok=~bad&~weak; a.set_facecolor("#fcfcfb")
        a.scatter(q[ok,0],q[ok,2],c=E[ok],cmap=cm,norm=nb,s=15,marker="s",lw=0); a.scatter(q[weak,0],q[weak,2],s=26,marker="D",c="#eda100",edgecolors="#fcfcfb",lw=.5,zorder=3); a.scatter(q[bad,0],q[bad,2],s=42,marker="X",c="#d03b3b",edgecolors="#fcfcfb",lw=.6,zorder=4)
        a.scatter([l[1] for l in L],[l[3] for l in L],s=34,facecolors="#ffffff",edgecolors="#0b0b0b",lw=1.1,zorder=5); a.set_aspect("equal"); a.set_xlim(-3.9,3.9); a.set_ylim(-8.4,7.4); a.invert_yaxis(); a.axis("off"); a.set_title(f"{g}: {len(L)} lamps",fontsize=11,color="#0b0b0b",pad=2)
        n1,n2=int(bad.sum()),int(weak.sum()); a.text(0,8.0,"every spot lit" if n1+n2==0 else f"{n1} dark, {n2} weak",ha="center",fontsize=9.5,color="#52514e")
fig.text(.04,.967,"Light on the way out when the power fails",fontsize=15,weight="bold",color="#0b0b0b"); fig.text(.04,.945,"Growth rooms from above, hatch at the top. Least light at each spot, wherever the harvest robot stops, with the plants.",fontsize=9,color="#52514e")
fig.text(.04,.918,"Before: 65 lamps in these rooms",fontsize=12,weight="bold",color="#0b0b0b"); fig.text(.04,.497,"Now: 75 lamps",fontsize=12,weight="bold",color="#0b0b0b")
from matplotlib.lines import Line2D as Ln
h=[Ln([],[],marker="s",ls="",c=x,ms=8,label=t) for x,t in zip(cm.colors,("1.1 to 3 lux","3 to 6","6 to 12","12 to 20","over 20"))]+[Ln([],[],marker="X",ls="",c="#d03b3b",ms=9,label="dark: under 1.1 lux"),Ln([],[],marker="D",ls="",c="#eda100",ms=7,label="weak: under 0.55 if one lamp is dead"),Ln([],[],marker="o",ls="",mfc="#fff",mec="#0b0b0b",ms=7,label="lamp")]
fig.legend(handles=h,loc="lower center",ncol=4,fontsize=8.5,frameon=False,bbox_to_anchor=(.5,.022),handletextpad=.2,columnspacing=1.2); fig.text(.5,.010,"E-565, a sum in the 3D model, nobody has measured it. AI safety gate not yet passed; human review required.",ha="center",fontsize=7.5,color="#52514e")
fig.subplots_adjust(left=.02,right=.98,top=.895,bottom=.105,wspace=.02,hspace=.20); fig.savefig("/home/claude/viz/E565_light_before_after.png",dpi=150); print("ok")
