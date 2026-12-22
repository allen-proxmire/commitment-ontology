"""Anisotropic Green integral, and a time-correlated 1D example outside the theorem."""
from math import pi
import numpy as np
from numpy.polynomial.legendre import leggauss

def escape(axes,n):
    # a_i = probability of each of the two directions along axis i
    a=np.array(axes,dtype=float)
    a*=3/(11*a.sum())
    assert abs(a.sum()*2-6/11)<1e-12
    y,w=leggauss(n)
    y=(y+1)/2
    w/=2
    r,u,v=y[:,None,None],y[None,:,None],y[None,None,:]
    G=0
    for i in range(3):
        den=a[i]*np.sinc(r/2)**2+a[(i+1)%3]*(u*np.sinc(r*u/2))**2+a[(i+2)%3]*(v*np.sinc(r*v/2))**2
        G+=np.einsum('ijk,i,j,k->',1/den,w,w,w)/pi**2
    return 1/G

def line(T):
    holes=set()
    units=0
    # Observe signed inward flow on the edge joining 2 to 1, away from home.
    observed=contrast=0
    for t in range(T):
        if 0 not in holes:units+=1
        holes.add(0)
        gap=int(1 in holes)-int(2 in holes)
        contrast+=gap
        if t%2==1:observed+=gap
        holes={x+1 if x%2==t%2 else x-1 for x in holes}
        assert len(holes)==units
    print('line, rounds, units, inward net on 2->1, sum of high-low differences',T,units,observed,contrast)
    assert units==T and observed==T//2 and abs(contrast)<=1

if __name__=='__main__':
    for axes in [(1,1,1),(1,1,.5),(1,1,.1),(1,1,.01),(1,.01,.01)]:
        a,b=escape(axes,48),escape(axes,80)
        assert abs(a-b)<1e-8
        print('axis weights, productive fraction, renewals/100 beats',axes,round(b,8),round(200*b/3,5))
    line(1000)
