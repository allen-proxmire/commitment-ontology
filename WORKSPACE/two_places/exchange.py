"""Two live places. Continuous-time row generators in units with kappa=1."""
from math import comb, log
import numpy as np

models=('sender','uniform','mobile')
def law(M,model):
    k=np.arange(1,M,dtype=float)
    drift=np.log((M-k)/k)
    if model=='sender':
        # One unit is protected. A site holding k sends at log(k).
        left=np.log(k)
        right=np.log(M-k)
        w=np.r_[1.,1./np.cumprod(np.log(np.arange(2,M,dtype=float)))]
        pi=w*w[::-1]
        pi/=pi.sum()
    else:
        if model=='mobile':
            pi=np.array([comb(M-2,i) for i in range(M-1)],float)
        elif model=='uniform':
            pi=np.ones(M-1)
        else:
            raise ValueError(model)
        pi/=pi.sum()
        # Sum from the nearer boundary to avoid cancellation in the tails.
        flow=np.cumsum(pi*drift)
        c=np.array([flow[min(i,M-3-i)] for i in range(M-2)])
        left=np.r_[0.,c/pi[1:]]
        right=np.r_[c/pi[:-1],0.]
    Q=np.diag(-left-right)+np.diag(left[1:],-1)+np.diag(right[:-1],1)
    assert np.allclose(Q@k,drift,atol=1e-12,rtol=0)
    assert np.allclose(Q,Q[::-1,::-1],atol=1e-12)
    assert np.allclose(Q.sum(axis=1),0,atol=1e-12)
    assert np.allclose(pi@Q,0,atol=1e-12)
    assert np.allclose(pi[:,None]*Q,(pi[:,None]*Q).T,atol=1e-12)
    assert min(pi)>0 and np.all(right[:-1]>0) and np.all(left[1:]>0)
    # Test the stationary second-moment identity.
    activity=-pi@Q.diagonal()
    assert abs(activity+2*pi@((k-M/2)*drift))<1.e-11
    return k,pi,Q

def main():
    print('total model | central probability | central departure rate | average activity | variance')
    worst=0.
    for M in range(2,33):
        for model in models:
            k,p,Q=law(M,model)
            worst=max(worst,max(abs(Q@k-np.log((M-k)/k))))
            if M==3:
                assert np.isclose(Q[0,1],log(2))
            if M in (2,3,4,6,8):
                middle=abs(k-M/2)<=.5
                print(M,model,*np.round([p[middle].sum(),-Q.diagonal()[middle][0],
                     -p@Q.diagonal(),p@(k-M/2)**2],8))
            if M==4:
                print('  rates from states 1, 2, 3 to A holding one fewer:',*np.round(np.r_[0,np.diag(Q,-1)],9))
    print('93 generators; largest drift residual',f'{worst:.3g}')
    print('physical transfer boundary controls (kappa=1)')
    for a,b in [(1.,2.),(1.2,1.3),(1.49,.75),(1.,1.),(2.,4.)]:
        print('stocks',a,b,'can send whole unit without dropping below half',
              a>=1.5,b>=1.5,'outward net required',round(log(a/b),8))
if __name__=='__main__':
    main()
