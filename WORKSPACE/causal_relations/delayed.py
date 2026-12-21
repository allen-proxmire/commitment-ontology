"""Heat-distance comparison. Retarded tensor response at a local patch."""
from functools import lru_cache
from math import ceil,sqrt
import numpy as np
from geometry import G

@lru_cache(None)
def field(p,t):
    # rho, j_x on the half-link, Sxx. Shift impulse response identically
    # on each staggered sublattice. Time index of j means t+1/2.
    out=np.zeros(3)
    for u in range(t):
        def response(x):
            a=(p[0]-x,*p[1:])
            d=sqrt(sum(z*z for z in a))  # proven cubic heat limit
            return G(a) if t-u==max(1,ceil(d)) else 0.
        f,b=response(u),response(-u)
        out+=np.array([.5*(f+b)-response(0),.5*(f-response(-u-1)),
                       .5*(f+b) if u else .5*f])
    return out

def check(m=8):
    p=(m,m,m)
    def shift(i,n):
        return tuple(m+n*int(j==i) for j in range(3))
    def h00(p,t):
        f=field(p,t)
        return .5*(f[0]+f[2])
    rows=[]
    for t in range(20):
        f=field(p,t)
        a=field(p,t+1)-f
        b=f-field(p,t-1)
        x=shift(0,-1)
        hdd=a-b
        assert abs(a[0]+f[1]-field(x,t)[1])<1.e-12
        assert abs(b[1]+field(shift(0,1),t)[2]-f[2])<1.e-12
        def D(i):
            return h00(shift(i,1),t)+h00(shift(i,-1),t)-2*h00(p,t)
        rx=-(b[1]-field(x,t)[1]+field(x,t-1)[1])-.5*(D(0)+.5*(hdd[0]+hdd[2]))
        ry=-.5*(D(1)+.5*(hdd[0]-hdd[2]))
        if abs(rx-ry)>1e-13:
            rows.append((t,t+1,rx-ry))
    assert rows[0][1]>=np.sqrt(3)*m-1
    return rows[0]

if __name__=='__main__':
    for m in (8,9,10):
        t,seen,delta=check(m)
        print('m, curvature time, latest sample, contrast',m,t,seen,f'{delta:+.9e}')
