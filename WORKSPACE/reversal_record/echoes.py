"""Echo factors conditional on a successful photon and no mark expiration."""
from collections import Counter
import numpy as np
from scipy.constants import hbar,atomic_mass
from schedules import standard,paired,summary,tail

mass=87*atomic_mass
k=2*np.pi/780e-9
trap=.1                 # cycles per microsecond
mean_n=.1
T1,Tphi=2000.,1200.    # us, survival and relative coherence times
sigma=2*np.pi*.0005    # radians/us, per rail
tc=25.                  # us, collective detuning correlation time
static=.06              # radians per completed pair, fixed per site per shot


def kick_factor(a,f=trap,shared=False):
    om=2*np.pi*f
    eta2=hbar*k**2*(2*mean_n+1)/(2*mass*om*1e6)
    kicks=np.exp(1j*om*a[:,0])-np.exp(1j*om*a[:,1])
    groups=[np.arange(len(a))] if shared else [np.where(a[:,2]==i)[0] for i in np.unique(a[:,2])]
    return np.exp(-eta2*sum(abs(kicks[g].sum())**2 for g in groups))


def ou_matrix(a,corr=tc):
    # Integral of exp(-abs(t-u)/corr) on every pair of intervals.
    def h(x):
        return corr*abs(x)+corr**2*np.expm1(-abs(x)/corr)
    left,right=a[:,0],a[:,1]
    def d(x,y):
        return h(x[:,None]-y[None,:])
    return d(right,left)+d(left,right)-d(left,left)-d(right,right)


def factors(a):
    exposure=summary(a)[2]
    survival=np.exp(-exposure/T1)
    recoil=kick_factor(a)
    local=np.exp(-exposure/Tphi)
    common=np.exp(-sigma**2*ou_matrix(a).sum())
    fixed=np.exp(-static**2*sum(j*j for j in Counter(a[:,2]).values()))
    contrast=recoil*local*common*fixed
    success=tail(2*len(a))*survival
    return success,recoil,local,common,fixed,contrast,success*(1+contrast)/2,success*(1-contrast)/2


if __name__=='__main__':
    print('schedule success recoil local_phase common_phase static visibility bright dark')
    for label,a in {**standard(),**paired()}.items():
        vals=factors(a)
        print(label,*(f'{x:.7f}' for x in vals))
        assert np.isclose(vals[0],sum(vals[-2:]))
        assert np.min(np.linalg.eigvalsh(ou_matrix(a)))>-1e-9
    a,b=paired().values()
    for f in np.linspace(.01,.5,301):
        for shared in (False,True):
            assert np.isclose(kick_factor(a,f,shared),kick_factor(b,f,shared))
    for corr in np.geomspace(.1,1000,100):
        assert np.isclose(ou_matrix(a,corr).sum(),ou_matrix(b,corr).sum())
    print('trap kHz, nested serial repeated A B recoil factors')
    for f in (.05,.08,.1,.125,.15,.25):
        print(f*1000,*(f'{kick_factor(a,f):.6f}' for a in [*standard().values(),*paired().values()]))
