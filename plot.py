import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
d,N,em,ee=np.loadtxt("conv.tsv",unpack=True)
fig,ax=plt.subplots(figsize=(7.5,4.8)); cols={0.02:"#0072B2",0.1:"#D55E00",1.0:"#009E73"}
for dv,c in cols.items():
    s=d==dv
    ax.loglog(N[s],em[s],"--s",color=c,label=f"midpoint rule, d/a = {dv:g}")
    ax.loglog(N[s],ee[s],"-o",color=c,label=f"exact segments, d/a = {dv:g}")
n=np.array([16,512]); ax.loglog(n,2.5e-3*(n/16.)**-2,":",color="grey"); ax.text(300,3e-5,r"$\propto N^{-2}$",color="grey")
ax.axhline(1e-2,color="k",lw=0.6); ax.text(9,1.15e-2,"1 % error",fontsize=9)
ax.set_xlabel("segments N per circular coil of radius a"); ax.set_ylabel(r"max relative error of $|B|$ (vs exact loop)")
ax.set_title("Circular coil: max error of |B| over azimuth vs number of segments",fontsize=10)
ax.legend(fontsize=8,ncol=1,loc="lower left"); ax.grid(True,which="both",alpha=0.3); fig.tight_layout(); fig.savefig("circular_coil_convergence.png",dpi=130)
