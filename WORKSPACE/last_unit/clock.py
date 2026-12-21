"""First completion of a trial counter. Transport between two beat samples."""
import numpy as np
from scipy.linalg import expm
from local import law,models

def read(M,m,H,t,protect=True):
    k,p,Q=law(M,m)
    f=k/(k+H)
    due=f[:,None]+f[None,:]>=1-1e-13
    assert np.all(due==(k[:,None]*k[None,:]>=H**2-1e-12))
    allowed=(M-k>=2) if protect else np.ones_like(k,dtype=bool)
    T=expm(t*Q)
    assert np.allclose(T.sum(axis=1),1.)
    return (T*due*allowed[None,:]).sum(axis=1)
def main():
    for m in models:
        k,p,Q=law(6,m)
        print(m,'t, tick if protected, if last unit accessible, blocked probability')
        for t in (0,.05,.25,1.,4.,30.):
            a=read(6,m,3.75,t)[3]
            b=read(6,m,3.75,t,False)[3]
            T=expm(t*Q)
            assert np.allclose([a,b-a],[T[3,3],T[3,4]])
            if t==30.: assert np.isclose(a,p[3])
            print(t,*np.round([a,b,b-a],9))
        # First beat observes k=4. H in (sqrt(12),4] has the same decision threshold.
        for h in (3.47,3.6,3.75,4):
            assert np.isclose(read(6,m,h,1.)[3],read(6,m,3.75,1.)[3])
        print('H = 1, 3.4, 3.75, 4.1. protected at t=1',
              *np.round([read(6,m,h,1.)[3] for h in (1,3.4,3.75,4.1)],9))
        assert np.allclose(read(6,m,1.,1.,False),1)
        print('change of transport speed by factor 0.9, 1.0, 1.1',
              *np.round([read(6,m,3.75,t)[3] for t in (.9,1.,1.1)],9))
        # H=1 and open gate gives no signal. A fixed h gives the same due
        # decision everywhere, with a gate alone it can still reveal eligibility.
        # A paid tick in the trial returns at A, takes from B, transferring its
        # chain to B. No continuation of the rates after this change is inferred.
        delta=.01
        a,b=4.,2.
        after=np.array([a+1-delta,b-1])
        assert min(after)>=.5 and np.isclose(sum(after)+delta,a+b)
        print('tick at 4,2: post free, retained',*after,delta)
        print('expected new record, t=1',round(read(6,m,3.75,1.)[3]*delta,9))
if __name__=='__main__': main()
