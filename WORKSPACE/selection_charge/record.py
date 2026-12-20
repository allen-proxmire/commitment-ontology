"""Direction information in the emitted light after tracing out the collector."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from collector import device,asymptote,dipole

def coherence(gaps,separation,nodes=64):
    mu,w=leggauss(nodes)
    # Propagation along y relative to a dipole parallel to x.
    angular=w*3*(1+mu**2)/8
    assert abs(angular.sum()-1)<1e-13
    return np.prod(np.cos(np.outer(gaps*separation,mu))@angular)

if __name__=='__main__':
    for k in 'CQ':
        v,g=device(k)
        p=asymptote(v,g)
        print(k,'N d overlap success_for_arm success_for_input')
        for n in (25,50,75,100):
            v,g=device(k,n)
            gaps=(g/dipole)**(1/3)
            for d in ([6,18,30,42,54] if n==50 else [6]):
                s=coherence(gaps,d)
                assert abs(s-coherence(gaps,d,96))<1e-12
                a=np.sqrt(1-s*s)
                print(n,d,'%.9g %.9g'%(s,(1+a)/2),
                      '%.9g'%(.5+(p-.5)*a) if n==50 else '---')
            if n==50:
                for d in (6,18,30,42,54):
                    assert np.allclose(device(k,n,dist=d)[0],v,atol=1e-20)
                # Check angular approximation independently by series and closed form.
                z=gaps*6
                exact=np.prod(1.5*(np.sin(z)/z+np.cos(z)/z**2-np.sin(z)/z**3))
                assert abs(exact-coherence(gaps,6))<1e-10
                print('small angular separation estimate',np.exp(-np.sum(z*z)/5))
