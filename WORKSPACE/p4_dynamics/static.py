"""Test the Nov 11 W equation against static P1 with a positive rest source."""
from itertools import product
import numpy as np
from scipy.fft import dstn

def symbols(c,r):
    x,y,z=c
    a,b,d=1-x,1-y,1-z
    W=x*y*z-r*(a*b+b*d+d*a-1.5*a*b*d)
    return 2*(a+b+d),2*(1-W)

def solve(n=12,r=.25,scale=1.e-4):
    # Interior 1..n, odd extension through pinned faces at 0 and n+1.
    # Central x edge; the positive fundamental background has zero gradient there.
    t=np.arange(1,n+1)*np.pi/(n+1)
    modes=np.array([[2,1,1],[2,3,1]])
    ell,k=symbols(np.cos(modes.T*np.pi/(n+1)),r)
    i=n//2-1
    x,y,z=np.meshgrid(t,t,t,indexing='ij',sparse=True)
    f=np.sin(2*x)*np.sin(y)*np.sin(z)
    b=np.sin(2*x)*np.sin(3*y)*np.sin(z)
    def diff(a):
        return a[i+1,i,i]-a[i,i,i]
    # Place amplitude between the two exact zero-gradient choices.
    limits=-diff(f)/diff(b)*np.array([ell[1]/ell[0],k[1]/k[0]])
    m=limits.mean()
    source=scale/n**2*(np.sin(x)*np.sin(y)*np.sin(z)+.8*(f+m*b)/(2+6*abs(m)))
    assert source.min()>0
    L,K=symbols([np.cos(t) for t in (x,y,z)],r)
    def F(a):
        return dstn(a,type=1,norm='ortho')
    U=F(F(source)/K)
    Y=F(F(source)/L)
    # Reapply in real space, including diagonal stencil terms.
    def C(a,axis):
        p=np.pad(a,[(1,1) if i==axis else (0,0) for i in range(3)])
        return .5*(np.take(p,range(n),axis)+np.take(p,range(2,n+2),axis))
    def W(a):
        s=sum(C(a,i) for i in range(3))
        pairs=sum(C(C(a,i),j) for i,j in ((0,1),(0,2),(1,2)))
        return (1-1.5*r)*C(C(C(a,0),1),2)+.5*r*(s+pairs)-1.5*r*a
    def lap(a):
        return 2*sum(a-C(a,i) for i in range(3))
    err=max(abs(lap(Y)-source).max(),abs(2*(U-W(U))-source).max())
    assert err/source.max()<1e-10 and diff(Y)*diff(U)<0
    assert U.min()>0
    # Positive physical stock, P0=8, x=U-Y. Direct P1 flux / g.
    P=8*np.exp(U-Y)
    j=-diff(np.log(P*np.exp(-U)/8))
    assert abs(j-diff(Y))<1e-14
    return limits,m,diff(U),diff(Y),U.max(),abs(U-Y).max(),err,abs(lap(U)-source).max()/source.max()

if __name__=='__main__':
    print('n r zero-gradient coefficients L,K; midpoint; deltaU; J/g; max U; max |x|; residual; equal-P relative mismatch')
    for n,r in ((6,.25),(12,.1),(12,.25),(12,.45),(24,.25),(48,.25)):
        limits,*other=solve(n,r)
        print(n,r,*(f'{x:.9g}' for x in [*limits,*other]))
    for r in (.1,.25,.45):
        print('r, 2W body-diagonal coefficient, 2W face-diagonal coefficient',r,(1-1.5*r)/4,r/4)
        for c in product((-1,1),repeat=3):
            assert 0<=symbols(c,r)[1]<=4+1.e-14
