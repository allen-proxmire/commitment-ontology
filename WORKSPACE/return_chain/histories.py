"""Successful-port amplitudes of three closed routes. Failures are kept apart."""
import numpy as np
from chain import gate,tail


def orders(n):
    j=list(range(n))
    return {'nested':j+j[::-1], 'serial':[i for i in j for _ in range(2)],
            'repeat':[0]*(2*n)}


def successful(route,w,k=1.):
    # The routing at each stage is fixed before the shot, even or odd
    # address visits determine its prescribed input/output channel pair.
    count=np.zeros(max(route)+1,dtype=int)
    u=gate(2*w/k)
    z=1.+0j
    lost=0.
    trajectory=[0]
    for i in route:
        incoming=3*(count[i]%2)
        lost+=abs(z*u[incoming,incoming])**2
        z*=u[3-incoming,incoming]
        count[i]+=1
        trajectory.append(int((count%2).sum()))
    assert not np.any(count%2)
    assert np.isclose(lost+abs(z)**2,1)
    return z,max(trajectory),len(set(route))


def ports(n,visibility):
    # Two balanced, otherwise identical copies share one initial photon.
    # Both rail success amplitudes are multiplied by the same filter.
    return tail(2*n)*np.array([1+visibility,1-visibility])/2


if __name__=='__main__':
    for n in (1,2,4,8,16):
        print('n=',n,'peak and ever',[(name,*successful(o,0)[1:]) for name,o in orders(n).items()])
        for w in (0,.05,-.25,.5,1):
            for o in orders(n).values():
                z=successful(o,w)[0]
                assert np.allclose(z,(-1/(1+2j*w))**(2*n),rtol=1e-10,atol=1e-13)
        print('ordinary, and hypothetical full rail dephasing: bright, dark')
        print(ports(n,1.),ports(n,0.))
    print('n=8 imperfect erasure. Per-pair independent overlap r, rail visibility, bright, dark')
    for r in (1,.99,.95,.9,.5,0):
        print(r,round(r**8,7),ports(8,r**8))
    # Independent static residual phases per recipient and per rail.
    # A matched pair of opposite phase errors is a different noise model.
    for name,o in orders(8).items():
        print(name,'visibility at sigma=.1 per completed pair',np.exp(-.1**2*np.sum((np.bincount(o)/2)**2)))
