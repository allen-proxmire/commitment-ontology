"""One broad opening. Compare direct wiring, channel swaps and success-only routing."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'participation'))
from reflection import v,density,average
from exchange import gate,closed


def prob(w,k):
    return 1/(1+(2*w/k)**2)


def tail(m,k=1.):
    if m==0:
        return 1.
    return average(lambda w:prob(w,k)**m)


def law(m,p,mode):
    # For fixed frequency, fresh recipient states distinguish each history.
    # A direct V traverses a blank unchanged. For 'swap' exchange H and V
    # after every encounter. For 'stop' only the converted branch propagates.
    h,d=np.zeros(m+1),np.zeros(m+1)
    h[0]=1
    for j in range(m):
        miss=h*(1-p)
        hit=p*np.roll(h,1)
        if mode=='swap':
            h,d=d+hit,miss
        elif mode=='stop':
            h,d=hit,d+miss
        elif mode=='direct':
            h,d=miss,d+hit
        else:
            raise ValueError(mode)
    return h+d


def moments(m,k):
    # Mean marks for the swap network via the active input probability.
    # a_{i+1}=1-(1-p)*a_i, a_1=1
    def fixed(w):
        p=prob(w,k)
        a=1/(2-p)
        return p*(m*a+(1-a)*(1-(p-1)**m)/(2-p))
    return (average(lambda w:1-(1-prob(w,k))**m),average(fixed),
            sum(tail(j,k) for j in range(1,m+1)))


if __name__=='__main__':
    for k in (.25,1,5):
        assert np.isclose(tail(1,k),closed(k)[0])
        for n in (1,2,5):
            means=[]
            for mode in ('direct','swap','stop'):
                z=np.array([average(lambda w:law(n,prob(w,k),mode)[j]) for j in range(n+1)])
                assert np.isclose(z.sum(),1)
                means.append(np.arange(n+1)@z)
                if mode!='direct':
                    assert np.isclose(z[-1],tail(n,k))
                if mode=='stop':
                    assert np.allclose(z[:-1],[tail(j,k)-tail(j+1,k) for j in range(n)])
            assert np.allclose(means,moments(n,k))
    print('kappa/Gamma n   all converted   independent estimate    mean direct, swap, stop')
    for k in (.25,1,5):
        for n in (2,4,8,16,32,64):
            print(f'{k:g} {n:2d}',*(f'{y:.8f}' for y in (tail(n,k),tail(1,k)**n,*moments(n,k))))
    # Conditional no-conversion vs all-conversion comparisons need the
    # same photon spectrum across all receivers, not independently redrawn w.
    print('fixed width k=1, sqrt(n)*tail and predicted large-n coefficient')
    for n in (256,1024,4096,16384):
        print(n, round(np.sqrt(n)*tail(n),7),round(density(0)*np.sqrt(np.pi)/2,7))
