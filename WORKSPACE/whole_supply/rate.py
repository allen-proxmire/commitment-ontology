"""Infinite-lattice rate and finite-time forecasts without a spatial cut-off."""
import numpy as np
from math import comb, log
from numpy.polynomial.legendre import leggauss

def green(n):
    # Divide unit cube by largest coordinate. Substitute (r,r*u,r*v).
    # np.sinc(a) = sin(pi*a)/(pi*a). The r^2 cancels the singularity.
    a,w=leggauss(n)
    a=(a+1)/2
    w=w/2
    r,u,v=a[:,None,None],a[None,:,None],a[None,None,:]
    den=np.sinc(r/2)**2+(u*np.sinc(r*u/2))**2+(v*np.sinc(r*v/2))**2
    return 3*np.einsum('ijk,i,j,k->',1/den,w,w,w)/np.pi**2

def returns(d,H):
    # b(n) sums squared multinomial coefficients on d axes.
    # Choose the total j assigned to the first two axes in 3D.
    b=[comb(2*j,j) for j in range(H//2+1)]
    s=np.zeros(H)
    for n in range((H+1)//2):
        m=1 if d==1 else b[n]
        if d==3:
            m=0
            choose=1
            for j in range(n+1):
                m+=choose**2*b[j]
                choose=choose*(n-j)//(j+1)
        s[2*n]=b[n]*m/(2*d)**(2*n)
    # Mix over actual moves of the lazy walk, then invert the
    # last-visit sum. q[t] is no return during t rounds.
    p=2*d/(4*d-1)
    prob=np.zeros(H+1)
    prob[0]=1
    ret=np.zeros(H)
    q=np.zeros(H)
    for t in range(H):
        ret[t]=prob[:t+1]@s[:t+1]
        q[t]=1-ret[1:t+1]@q[:t][::-1]
        prob[1:t+2]=(1-p)*prob[1:t+2]+p*prob[:t+1]
        prob[0]*=1-p
    assert np.all(np.diff(q)<=1e-12) and min(q)>=0
    assert abs(q[1]-p)<1e-14 and abs(q[2]-p*(1-1/(4*d-1)))<1e-12
    return q
if __name__=='__main__':
    for n in [8,16,32,64]:
        G=green(n)
        print('quadrature, G, productive fraction, renewals per linear beat',n,
              *[round(x,11) for x in (G,1/(11*G),2/(33*G))])
    assert abs(green(32)-G)<1e-11
    print('conductance',round(1/(11*log(3)),10))
    print('3D rate lower bound from earlier certificate',round(1/(11*.31),9))
    for d in [1,2,3]:
        q=returns(d,1024)
        for n in [8,32,128,256,512,1024]:
            print('d,rounds,last success chance,expected productive fraction,expected renewals',
                  d,n,*[round(x,8) for x in (q[n-1],np.mean(q[:n]),2*sum(q[:n]))])
        if d==3:assert q[-1]>1/(11*G)
