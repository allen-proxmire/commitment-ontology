"""Leading small-momentum Wilson response compared with radial grid error."""
from binding import R,exact,mesh,read
import numpy as np

def curvature(M,W,k):
    # p is proper momentum in inverse reference lattice units.
    p=k/W
    kinetic=(np.sin(k)/W)**2
    turn=R*(1-np.cos(k))/W
    delta=(kinetic+turn*(2*M+turn))/(np.sqrt(kinetic+(M+turn)**2)+M)
    return 2*M*delta/(p*p)

def local(M,N,dx=None,fixed=False):
    W=1/N
    f=exact if dx is None else lambda n,w,z,m:read(mesh(dx),n,w,z,m,mid=False)
    def change(m):
        return f(N,W,1.,m/W if fixed else m)/f(1.,1.,1.,m)
    a,b=change(M),change(2*M)
    return np.r_[a[0],b[0],a/b,a[2],b[2]]

if __name__=='__main__':
    print('mass W k/m | C6 curvature target residual')
    for M in (.01,.02):
        for W in (1.,1/.9):
            for rel in (.1,.01,.001):
                z=curvature(M,W,M*rel)
                target=1+R*M*W
                print(M,W,rel,z,target,f'{z-target:.4g}')
            assert abs(z-target)<3e-7
    print('M | freq A, freq B, local A/B freq, A/B width, A/B light, light A, light B')
    for M in (.05,.01,.005,.001,.0001,0.):
        z=local(M,.9)
        print(M,*np.round(z,10))
        assert abs(z[2]*z[3]-1)<1e-13
        assert np.allclose(z[4:],1,rtol=0,atol=2e-15)
        assert abs(local(M,.9,fixed=True)[2]-1)<1e-13
    print('dx | M=.01 numerical A/B frequency, A/B width, max difference from continuum radial values')
    for dx in (.08,.04,.02,.01,.005,.0025):
        z=local(.01,.9,dx)
        err=max(abs(z-local(.01,.9)))
        print(dx,z[2],z[3],f'{err:.4g}')
    assert err<1e-6
    for M in (.01,.001):
        def derivative(h):
            return (np.log(local(M,1-h)[2])-np.log(local(M,1+h)[2]))/(2*h)
        exact_slope=R*2*M/(1+R*2*M)-R*M/(1+R*M)
        print('M slope predicted, numerical',M,exact_slope,derivative(.0001))
        assert abs(derivative(.0001)-exact_slope)<1e-9
