"""Stationary C6 control. Mixture of two equal-energy-pair standing waves."""
from matter import analytic,spinors
import numpy as np


def standing(q,m=.3):
    k=q/2
    U,E=spinors(k,m)
    V,_=spinors(-k,m)
    H,J,Q,*_=analytic(-k,k,m)
    def element(M):
        return (np.trace(V.conj().T@M@U)/2).real
    # At zero midpoint momentum the current spin term averages out,
    # and the oscillatory stress is zero.
    assert max(abs(np.trace(V.conj().T@M@U)) for M in (*J,*Q.values()))<1e-12
    _,_,T,*_=analytic(k,k,m)
    dc=E+sum(np.trace(U.conj().T@T[i,i]@U).real/2 for i in range(3))
    return element(H),dc


def evaluate(n,r=.25,a=1.e-6):
    q=4*np.pi/n*np.array([[1,0,0],[1,2,0]])
    c=np.cos(q)
    L=2*(1-c).sum(axis=1)
    K=2*(1-c.prod(axis=1)+r*(1-c[:,0])*(1-c[:,1]))
    lower,upper=K[1]/K[0],L[1]/L[0]
    assert lower<upper
    ratio=(upper+lower)/2
    cross,dc=np.array([standing(v) for v in q]).T
    weights=np.array([1.,ratio])/cross
    weights/=weights.sum()
    source=a*weights*cross*[1,-1]
    mean=a*(weights@dc)
    assert mean>abs(source).sum()
    # Difference from (0,0) to (1,0).
    gradient=c[:,0]-1
    field=(source/K)@gradient
    stock=(source/L)@gradient
    # Physical total stock / P0 is exp(U-Y) if both balances hold.
    assert field>0>stock
    return lower,upper,weights[0],mean,field,stock


if __name__=='__main__':
    print('n, K ratio, L ratio, first mixture weight, mean draw, field step, J/g')
    for n in (16,32,64,128):
        print(n,*(f'{y:.10g}' for y in evaluate(n)))
