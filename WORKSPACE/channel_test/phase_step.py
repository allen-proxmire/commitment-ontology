"""Discrete-time comparison. Fill negative principal quasienergies."""
import numpy as np
from scipy.optimize import brentq
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
sigma=np.array([X,Y,Z])
I=np.eye(2)

def W(p):
    s=np.sin(p)
    a=np.cos(p).sum()-2
    r=np.sqrt(a*a+s@s)
    return (a*I-1j*np.einsum('i,ijk->jk',s,sigma))/r

def theta(p):
    return np.arctan2(np.linalg.norm(np.sin(p)),np.cos(p).sum()-2)

def driven(n,omega,steps,amp):
    # All corners with n pi components are equivalent under cubic rotation.
    p=np.r_[np.full(n,np.pi),np.zeros(3-n)]
    q=brentq(lambda x: min(theta(p+[0,0,x]),np.pi-theta(p+[0,0,x]))-omega/2,0,.6)
    p=p+[0,0,q]
    u=W(p)
    assert np.max(abs(u.conj().T@u-I))<1e-12
    # sin(p) dot sigma <0 is the occupied branch, positive is empty.
    _,vec=np.linalg.eigh(np.einsum('i,ijk->jk',np.sin(p),sigma))
    vac,empty=vec.T
    state=vac.copy()
    for j in range(steps):
        state=W(p+[amp*np.cos(omega*j),0.,0.])@state
    assert abs(np.vdot(state,state)-1)<1e-11
    prob=abs(np.vdot(empty,state))**2
    r2=(np.cos(p).sum()-2)**2+np.sin(p)@np.sin(p)
    return q,theta(p),4*prob/(amp*steps)**2,1/r2

def position_test(n):
    # Momentum-space normalized quaternion on a 3D torus.
    grid=2*np.pi*np.arange(n)/n
    p=np.stack(np.meshgrid(grid,grid,grid,indexing='ij'),axis=-1)
    t=1-np.cos(p)
    a=1-t.sum(axis=-1)
    s=np.sin(p)
    r=np.sqrt(a*a+(s*s).sum(axis=-1))
    assert r.min()>=1-1e-12
    kernel=np.fft.ifftn(np.concatenate([a[...,None],s],axis=-1)/r[...,None],axes=(0,1,2))
    density=(abs(kernel)**2).sum(axis=-1)
    xyz=np.minimum(np.arange(n),n-np.arange(n))
    dist=np.maximum.reduce(np.meshgrid(xyz,xyz,xyz,indexing='ij'))
    assert abs(density.sum()-1)<1e-12
    print('free side',n,'step probability outside cube radii 4,8,12',
          *[density[dist>j].sum() for j in (4,8,12)])
    # Normalized volume of S^3 pullback with ordered coordinates (a,sx,sy,sz).
    c=np.cos(p)
    jac=a*c.prod(axis=-1)
    for j in range(3):
        jac+=s[...,j]**2*c[...,(j+1)%3]*c[...,(j+2)%3]
    degree=(2*np.pi)**3*np.mean(jac/r**4)/(2*np.pi**2)
    print('signed degree',degree)
    assert abs(degree-1)<1e-7

if __name__=='__main__':
    for n in (40,64):
        position_test(n)
    print('drive period, pi components, displacement, positive phase, normalized response, analytic weak limit')
    for period in (64,128,256):
        for k in range(4):
            a=driven(k,2*np.pi/period,4*period,1.e-6)
            print(period,k,*['%.10g'%v for v in a])
            assert abs(a[2]-a[3])<1e-6
