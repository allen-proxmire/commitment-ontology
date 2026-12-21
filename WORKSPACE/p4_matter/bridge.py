"""Two explicit comparisons: transverse edge averaging, and a delayed Green kernel."""
from functools import lru_cache
from math import ceil,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
from curvature import advance,C,read


def edge_sum(u,r):
    total=np.zeros_like(u)
    for i in range(3):
        j,k=[x for x in range(3) if x!=i]
        d=np.roll(u,-1,i)-u
        flow=(1/3+r/2)*d+(C(d,j)+C(d,k))/6+(1/3-r/2)*C(C(d,j),k)
        total+=np.roll(flow,1,i)-flow
    return total


@lru_cache(None)
def green(key):
    a,b,c=key
    def f(x):
        if x==0:
            return 0.
        u=2*x*x
        return 2*x*ive(a,u)*ive(b,u)*ive(c,u)
    # t=x^2 turns the large-t integrand into a regular x^-2 tail.
    val,err=quad(f,0,np.inf,epsabs=1e-12,epsrel=1e-11,limit=200)
    assert np.isfinite(val) and err<2e-11
    return val


def G(p):
    return green(tuple(sorted(abs(int(x)) for x in p)))


def delay(p):
    return max(1,ceil(sqrt(sum(int(x)**2 for x in p))))


def check():
    rng=np.random.default_rng(333)
    y=rng.normal(size=(12,12,12))
    for r in (.1,.25,.45):
        err=np.max(abs(edge_sum(y,r)-(2*y-advance(y,r))))
        assert err<1e-12
        print('r, edge factorization residual',r,'%.2g'%err)
    sites=[(0,0,0),(1,0,0),(2,1,0),(3,3,3),(5,0,1),(8,8,8),(16,0,0),(32,0,0)]
    for p in sites:
        res=6*G(p)-sum(G(p+s) for e in np.eye(3,dtype=int) for s in (e,-e))
        assert abs(res-int(p==(0,0,0)))<5e-11
        print('site',p,'arrival',delay(p),'4pi*r*G=%.9f'% (4*pi*np.linalg.norm(p)*G(p)))
    # A compact stress impulse with the same spatial differences as the
    # staggered curvature test. Compute exact delayed arrival on a patch.
    m=8
    R=3
    records={}
    for i in range(-R,R+1):
        for j in range(-R,R+1):
            p=(m+i,m+j,m)
            t=delay(p)
            records.setdefault(t,np.zeros((7,7,7)))[R+i,R+j,R]=G(p)
    signal={t:read(y)[R,R,R] for t,y in sorted(records.items())}
    assert all(a==0 for t,a in signal.items() if t<np.sqrt(3)*m-2)
    first=min(t for t,a in signal.items() if a!=0)
    assert first==13 and abs(signal[first])>1.e-10
    print('delayed Rxyxy at (8,8,8) first response',first)


if __name__=='__main__':
    check()
