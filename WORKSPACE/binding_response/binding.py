"""Coulomb clock from a radial Gauss solve and a fixed-source matter step.

x in reference Bohr radii, energies in m*alpha**2. M=m*l in natural units
is a physical cutoff parameter. dx is only a radial numerical spacing.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal

R=.5

def mesh(dx,outer=64.):
    return dx*np.arange(1,round(outer/dx))

def potential(x,N,W,Z):
    # Unit flux across every sphere, midpoint areas and outer monopole tail.
    # epsilon in reference coordinates. Divide energy by N for local H.
    eps=Z*W/N
    dx=x[1]-x[0]
    drops=dx/(eps*((x[:-1]+x[1:])/2)**2)
    v=np.r_[np.cumsum(drops[::-1])[::-1],0.]+1/(eps*x[-1])
    assert np.max(abs((v[:-1]-v[1:])/drops-1))<2e-10
    return -v/N

def bands(x,N,W,Z=1.,M=0.,mid=True):
    dx=x[1]-x[0]
    hop=(1+R*M*W)/(2*(W*dx)**2)
    v=potential(x,N,W,Z) if mid else -1/(Z*W*x)
    return 2*hop+v,np.full(x.size-1,-hop)

def solve(x,N=1.,W=1.,Z=1.,M=0.,mid=True):
    d,b=bands(x,N,W,Z,M,mid)
    e,u=eigh_tridiagonal(d,b,select='i',select_range=(0,1))
    u*=np.sign(u[0])
    assert e[0]<e[1]<0
    assert np.max(abs(u.T@u-np.eye(2)))<2e-10
    return e,u

def read(x,N,W,Z=1.,M=0.,mid=True):
    e,u=solve(x,N,W,Z,M,mid)
    # Probability inside one flat reference Bohr radius in proper units.
    # Absolute radius choice only sets contrast. No times enter the projector.
    inside=u[W*x<=1.]
    t=np.arange(120)/2
    y=(abs(inside@np.exp(-1j*np.outer(N*e,t)))**2).sum(axis=0)/2
    d=np.diff(y)
    c=(d[1:-1]@(d[:-2]+d[2:]))/(2*(d[1:-1]@d[1:-1]))
    w=2*np.arccos(c)
    assert abs(w-N*(e[1]-e[0]))<2e-10 and np.ptp(y)>.05
    L=W*np.linalg.norm(x*u[:,0])
    return np.array([w,L,w*L/N])

def exact(N,W,Z=1.,M=0.):
    b=1+R*M*W
    w=N*3/(8*b*Z**2)
    L=np.sqrt(3)*b*Z
    return np.array([w,L,w*L/N])

def sweep():
    prev={}
    for dx in (.08,.04,.02,.01,.005,.0025):
        x=mesh(dx)
        flat=read(x,1,1)
        print('dx',dx,'flat angular gap and ground rms',*np.round(flat[:2],9))
        for N,W,Z in [(.9,1/.9,1.),(.9,1/.9,.9),(.95,1.13,1.),(.99,1/.99,1.)]:
            val=read(x,N,W,Z)/flat
            pred=exact(N,W,Z)/exact(1,1)
            err=max(abs(val-pred))
            print('N W Z | rate width light-product | max error',
                  *np.round([N,W,Z,*val],9),f'{err:.3g}')
            assert err<prev.get((N,W,Z),.01)
            prev[N,W,Z]=err
    assert max(prev.values())<2e-5
    # Check the domain and independent point-potential mesh.
    for Z in (1.,.9):
        N=.9
        z=read(mesh(.0025,64),N,1/N,Z)
        box=read(mesh(.0025,96),N,1/N,Z)
        direct=read(mesh(.0025),N,1/N,Z,mid=False)
        print('Z',Z,'relative box and Gauss errors',f'{max(abs(z/box-1)):.3g}',f'{max(abs(z/direct-1)):.3g}')
        assert max(abs(z/box-1))<1e-8 and max(abs(z/direct-1))<.0002
    # A free field speed measurement alone leaves Z arbitrary.
    for Z in (1.,.9,1.1):
        N=.9
        W=1/N
        eps,inv_mu=Z*W/N,Z*N/W
        print('Z speed coupling ratio',Z,np.sqrt(inv_mu/eps),1/Z)
if __name__=='__main__':
    sweep()
