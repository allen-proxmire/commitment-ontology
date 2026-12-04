# A second multi-PeV direction: LHAASO J1849-0002 (arXiv:2603.15537), 2.02 +- 0.36 PeV, about 7 kpc.
# What it adds to the bound from Cygnus X-3 (3.08 +- 0.34 and 3.73 +- 0.41 PeV), over orientations of the cube.
import numpy as np
from scipy.spatial.transform import Rotation as Rot
r=0.5; xs=np.linspace(0.02,0.5,241)
def C(n):
    n=np.asarray(n)/np.linalg.norm(n); c2=abs(3*(r*r/8-np.sum(n**4)/6)); g=xs**3+(1-xs)**3
    a=c2/3*g; b=r/2; c=1/(2*xs*(1-xs)); return np.sqrt(((b+np.sqrt(b*b+4*a*c))/(2*a)).min())
def unit(ra,dec):
    ra,dec=np.radians(ra),np.radians(dec); return np.array([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
hc=1.97327e-7; me=0.511e6
lb=lambda Cv,E: hc*me*Cv**2/E**2
cyg=unit(308.107,40.958); j=unit(282.24,-0.04)
print(f"angle Cyg X-3 to J1849-0002: {np.degrees(np.arccos(cyg@j)):.1f} deg")
rots=Rot.random(200000,random_state=1)
c1=np.array([C(v) for v in rots.apply(cyg)]); c2=np.array([C(v) for v in rots.apply(j)])
print(f"smallest C(J1849)/C(Cyg) over orientations: {(c2/c1).min():.3f}")
for E1,lab1 in ((3.32e15,"Cyg 3.32 (1 sigma low of 3.73)"),(3.73e15,"Cyg 3.73 (central)")):
    b1=lb(c1,E1); print(f"{lab1}: second photon adds only above {E1*(c2/c1).min()/1e15:.2f} PeV from this direction")
    for E2,lab2 in ((1.66e15,"1.66 (1 sigma low)"),(2.02e15,"2.02 (central)"),(2.38e15,"2.38 (1 sigma high)")):
        b=np.minimum(b1,lb(c2,E2))
        print(f"   J1849 at {lab2}: worst-case bound {b.max():.3e} m (from {b1.max():.3e}); median {np.median(b):.3e} (from {np.median(b1):.3e}); orientations tightened {np.mean(lb(c2,E2)<b1)*100:.2f}%")
# one ceiling for the whole sky (axes wander over regions small beside the distances): C = axis value for every photon
print(f"one ceiling for the whole sky: bound from Cyg 3.32 PeV {lb(C((1,0,0)),3.32e15):.2e} m; from J1849 1.66 PeV {lb(C((1,0,0)),1.66e15):.2e} m (adds nothing)")
