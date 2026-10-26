import numpy as np
from scipy.special import ellipk, ellipe
mu0=4e-7*np.pi; a=1.0; I=1.0
def B_loop(R,Z):  # exact field of circular loop radius a in z=0 plane
    k2=4*a*R/((a+R)**2+Z**2); K=ellipk(k2); E=ellipe(k2); pre=mu0*I/(2*np.pi*np.sqrt((a+R)**2+Z**2))
    Bz=pre*(K+(a*a-R*R-Z*Z)/((a-R)**2+Z**2)*E)
    BR=pre*Z/R*(-K+(a*a+R*R+Z*Z)/((a-R)**2+Z**2)*E)
    return BR,Bz
def poly(N):
    t=2*np.pi*np.arange(N+1)/N; return np.stack([a*np.cos(t),a*np.sin(t),0*t],1)
def B_mid(P,x):
    m=0.5*(P[1:]+P[:-1]); dl=P[1:]-P[:-1]; r=x-m; return mu0*I/(4*np.pi)*np.sum(np.cross(dl,r)/np.linalg.norm(r,axis=1)[:,None]**3,0)
def B_exact(P,x):
    a_=P[:-1]; b_=P[1:]; ri=x-a_; rf=x-b_; Ri=np.linalg.norm(ri,axis=1); Rf=np.linalg.norm(rf,axis=1); L=np.linalg.norm(b_-a_,axis=1)
    e=(b_-a_)/L[:,None]; f=2*L*(Ri+Rf)/(Ri*Rf*((Ri+Rf)**2-L*L)); return mu0*I/(4*np.pi)*np.sum(f[:,None]*np.cross(e,ri),0)
rows=[]
for d in [0.02,0.05,0.1,0.3,1.0]:
  for N in [8,16,32,64,128,256,512]:
    em=ee=0
    for phi in np.linspace(0,2*np.pi/N,5):   # observer angle relative to vertices
      x=np.array([(a+d)*np.cos(phi),(a+d)*np.sin(phi),0.0])
      BR,Bz=B_loop(a+d,0.0); Bt=abs(Bz)
      em=max(em,abs(np.linalg.norm(B_mid(poly(N),x))-Bt)/Bt); ee=max(ee,abs(np.linalg.norm(B_exact(poly(N),x))-Bt)/Bt)
    rows.append((d,N,em,ee))
np.savetxt("conv.tsv",rows,header="d N err_mid err_exactpoly",fmt="%.4g")
for r in rows: print("%5.2f %4d mid %.2e  exactpoly %.2e"%r)
