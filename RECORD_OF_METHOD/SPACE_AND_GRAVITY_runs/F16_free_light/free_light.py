import numpy as np
from scipy.integrate import quad
h=0.674; H0=100*h; c=299792.458
wm=0.1430; wg=2.47e-5; wn=0.2271*3.044*wg; wr=wg+wn
om=wm/h**2; og=wg/h**2; on=wn/h**2; ol=1-om-og-on
zs=1089.9
def E(z,photons_after=True):
    g = og if (photons_after or z>zs) else 0.0
    return np.sqrt(om*(1+z)**3+(g+on)*(1+z)**4+ol)
def DM(pa):
    return c/H0*quad(lambda z:1/E(z,pa),0,zs,limit=500)[0]
d1=DM(True); d0=DM(False)
print("D_M with free photons gravitating %.2f Mpc, without %.2f Mpc, shift %.3f%%"%(d1,d0,100*(d0/d1-1)))
for z in [1089,500,200,50]:
    print(z,"H change %.2f%%"%(100*(E(z,False)/E(z,True)-1)))
# sigma vs theta* precision 0.03%
print("theta* precision 0.03%% -> shift in sigmas: %.0f"%(abs(d0/d1-1)/3e-4))
