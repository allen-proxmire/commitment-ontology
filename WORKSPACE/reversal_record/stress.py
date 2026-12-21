"""Break the paired comparison. No data are fitted. Times in microseconds."""
from schedules import paired,profile,tail
from echoes import factors,ou_matrix,tc,sigma,trap,mean_n,k,mass
import numpy as np
from scipy.constants import hbar
from scipy.special import comb


def triple(a):
    t,n=profile(a)
    return np.diff(t)@comb(n[:-1],3)


def nonstationary(a):
    # One random phase fluctuation, same on all marked recipients, confined
    # to a known short time window. Integral gives .30 rad SD per active site.
    count=((a[:,0]<=34)&(a[:,1]>34)).sum()
    return np.exp(-(.30*count)**2)


def jitter(a,sig,draws,rng):
    # Symmetric kick timing jitter, in us. Other noise terms are held
    # fixed here to isolate sensitivity of the recoil cancellation.
    z=a[:,:2]+rng.normal(0,sig,(draws,len(a),2))
    om=2*np.pi*trap
    eta2=hbar*k**2*(2*mean_n+1)/(2*mass*om*1e6)
    q=np.exp(-eta2*(2-2*np.cos(om*(z[:,:,1]-z[:,:,0]))).sum(axis=1))
    return q.mean(),q.std(ddof=1)/np.sqrt(draws)


def direct_ou(a,step):
    # Independent integral using the sampled correlation matrix on a grid.
    u=np.arange(step/2,a[:,1].max(),step)
    n=((u>=a[:,0,None])&(u<a[:,1,None])).sum(axis=0)
    c=np.correlate(n,n,mode='full')[len(n)-1:]
    return step**2*(2*c@np.exp(-np.arange(len(n))*step/tc)-c[0])


if __name__=='__main__':
    print('interval width (us), A triple duration, B triple duration, A/B for rate .2/us, A/B for g=pi/8 per us')
    for w in (3.875,4.125,4.25,4.5,4.75,4.875):
        a,b=paired(w).values()
        x,y=triple(a),triple(b)
        assert np.isclose(x,max(0,8*(w-4))) and np.isclose(y,0)
        print(8*w,x,y,f'{np.exp(-.2*x):.7f}',f'{np.cos(np.pi*x/8):.7f}')
    rng=np.random.default_rng(1729)
    for name,a in paired().items():
        K=ou_matrix(a)
        assert np.isclose(direct_ou(a,.05),K.sum(),rtol=2.e-6)
        z=rng.multivariate_normal(np.zeros(len(a)),2*sigma**2*K,size=100000)
        sample=np.cos(z.sum(axis=1))
        err=sample.std(ddof=1)/np.sqrt(len(sample))
        assert abs(sample.mean()-factors(a)[3])<5*err
        print(name,'common phase simulation, SE',round(sample.mean(),6),round(err,6))
        print(name,'nonstationary factor at 34 us',round(nonstationary(a),6))
        print(name,'recoil with 50 ns rms jitter: mean and SE',*np.round(jitter(a,.05,100000,rng),7))
    s,_,_,_,_,v,*_=factors(paired()['A'])
    # Bright/dark test assuming phase calibrated, two independent schedules.
    for shots in (1000,10000):
        se=np.sqrt(2*(1-v*v)/(shots*s))
        print('trials per schedule, expected accepted, approximate SE of visibility difference',
              shots,round(shots*s),round(se,6))
