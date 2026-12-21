"""Conditional consistency check for readable location counts, not a CO prediction."""
import numpy as np
from math import comb, log
from scipy.linalg import expm
from exchange import law,models

def mixture(components,n):
    rho=sum(np.outer(v,v.conj()) for v in components)/len(components)
    probs=np.zeros(n+1)
    for v in components:
        p=abs(v[0])**2
        # The trial records are sampled repeatedly from the same unchanged pure input.
        probs+=np.array([comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)])/len(components)
    return rho,probs

def main():
    Z=np.eye(2)
    X=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    print('draws, distance between location-count laws, common mean A count')
    for n in [1,2,4,8]:
        rz,z=mixture(Z,n)
        rx,x=mixture(X,n)
        assert np.allclose(rz,rx) and np.allclose(rz,np.eye(2)/2)
        assert np.isclose(z@np.arange(n+1),x@np.arange(n+1))
        tv=np.linalg.norm(z-x,1)/2
        assert np.isclose(tv,1-2**(1-n))
        print(n,round(tv,9),n/2)
    _,z=mixture(Z,2)
    _,x=mixture(X,2)
    print('two draws A count 0,1,2: Z, X',z,x)
    # Local-state control: feed the same unconditioned density operator to the
    # trial sampler; both remote choices now give the same distribution.
    control=lambda rho: np.array([(1-rho[0,0])**2,2*rho[0,0]*rho[1,1],rho[0,0]**2])
    assert np.allclose(control(rz),control(rx))
    print('control, unconditioned local state only',control(rz))
    # Notation: 3 free units per end before debits. No transport until both draws end.
    # Isolate the candidate delta debit; ignore all equal holds and readout costs.
    for delta in [1.,.1,.01,.001]:
        k=np.arange(3)
        J=np.log((3-delta*k)/(3-delta*(2-k)))
        assert np.isclose(z@J,0) and np.isclose(x@J,0)
        gap=(z-x)@J**2
        assert np.isclose(gap,.5*log(3/(3-2*delta))**2)
        print('delta and gap in mean squared initial current',delta,f'{gap:.8g}')
    # delta=1 is an algebraic example that lands exactly on the integer four-unit grid.
    # Evolution during the two debits is deliberately disabled. Reverse k order for A stock.
    for m in models:
        k,p,Q=law(4,m)
        gap=[]
        for t in (0,.25,1):
            diff=((x-z)[::-1]@expm(t*Q))[1]
            assert np.isclose(diff,.5*np.exp(-t*log(3)/p[1]))
            gap.append(diff)
        print(m,'excess balance probability X vs Z at scaled times 0,.25,1',*np.round(gap,8))

if __name__=='__main__':
    main()
