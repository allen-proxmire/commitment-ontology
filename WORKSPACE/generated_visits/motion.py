"""Wilson-Dirac flow. A single site input, never interrogated before readout."""
from math import pi,sin,cos
import numpy as np
from scipy.linalg import expm

TA=7/11
R=.5
M=1/TA
X=np.array([[0.,1],[1,0]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
B=np.kron(Z,np.eye(2))
A=[np.kron(X,q) for q in (X,Y,Z)]

def ring(t,m=M):
    return (
        cos(R*t)*np.kron(np.eye(2),expm(-1j*(m+R)*B*t))+
        1j*sin(R*t)*np.kron(X,B@expm(-1j*(m+R)*B*t)))

def bond(periodic,m=M):
    base=(m+R)*np.kron(np.eye(2),B)
    if periodic:
        return base-R*np.kron(X,B)
    return base-R/2*np.kron(X,B)+.5*np.kron(Y,A[0])

def leakage(U):
    # Range over every normalized spinor initially on the left.
    w=np.linalg.svd(U[4:,:4],compute_uv=False)**2
    return min(w),max(w)

def grid(n,dim,m,ts):
    # The scalar part of U(k)^dagger U(k+Q). The odd vector terms
    # cancel for the site input under k -> -k.
    x=2*pi*np.arange(n)/n
    c=np.meshgrid(*([np.cos(x)]*dim),indexing='ij',sparse=True)
    mass=m+R*sum(1-z for z in c)
    s=sum(1-z*z for z in c)
    E=np.sqrt(mass**2+s)
    out=[]
    for t in ts:
        row=[]
        for q in sorted({1,dim}):
            mq=mass+2*R*sum(c[:q])
            eq=np.sqrt(mq**2+s)
            inner=mass*mq+s-2*sum(1-z*z for z in c[:q])
            p=np.cos(E*t)*np.cos(eq*t)+inner/(E*eq)*np.sin(E*t)*np.sin(eq*t)
            row.append((1-p.mean())/2)
        # On the infinite lattice check the exact adjacent site, not only parity.
        # At x=1 the alpha term is real and anticommutes with beta.
        h=np.sin(E*t)/E
        a=np.mean(c[0]*np.cos(E*t))
        b=np.mean(c[0]*mass*h)
        z=np.mean((1-c[0]**2)*h)
        # Opposite x neighbors cancel the spin-dependent term proportional to a*z.
        row.append(2*(a*a+b*b+z*z))
        out.append(row)
    return np.array(out)

def sites(n,m,t):
    # Independent FFT of the spinor at each site of a finite 3D torus.
    x=2*pi*np.arange(n)/n
    p=np.stack(np.meshgrid(x,x,x,indexing='ij'))
    b=m+R*(1-np.cos(p)).sum(axis=0)
    e=np.sqrt(b*b+(np.sin(p)**2).sum(axis=0))
    spin=np.array([1+1j,2-1j,3,1j])/np.sqrt(17)
    assert abs(np.linalg.norm(spin)-1)<1e-12
    H=b[...,None]*(B@spin)+sum(np.sin(p[j])[...,None]*(A[j]@spin) for j in range(3))
    y=np.cos(t*e)[...,None]*spin-1j*(np.sin(t*e)/e)[...,None]*H
    f=np.sum(abs(np.fft.ifftn(y,axes=(0,1,2)))**2,axis=-1)
    assert abs(f.sum()-1)<1.e-11
    return [f[1::2].sum(),f[np.indices(f.shape).sum(axis=0)%2==1].sum(),f[1,0,0]+f[-1,0,0]]

if __name__=='__main__':
    print('mass, nominal interval, periodic opposite site, open lower/upper over spinors, extended 1D odd, 3D x odd, 3D checkerboard odd, 3D adjacent +/-x')
    for m in (M,1.,.5,1/pi,.25,.125):
        t=1/m
        W=ring(t,m)
        assert np.allclose(W,expm(-1j*t*bond(True,m)),atol=1e-12)
        assert np.allclose(leakage(W),sin(R*t)**2)
        a=grid(48,3,m,[t])[0]
        b=grid(64,3,m,[t])[0]
        fft=sites(32,m,t)
        assert np.max(abs(a-b))<1.e-10 and np.max(abs(fft-grid(32,3,m,[t])[0]))<1.e-12
        print(*np.round([m,t,sin(R*t)**2,*leakage(expm(-1j*t*bond(False,m))),
                         grid(128,1,m,[t])[0,0],*b],9))
    print('unobserved evolution from L. intervals, periodic R, x odd, checkerboard odd, adjacent +/-x')
    for j,row in enumerate(grid(48,3,M,[TA*i for i in range(1,7)]),1):
        print(j,*np.round([sin(R*j*TA)**2,*row],9))
    print('two-site extra controls, fresh C10-style independent draws at fixed times')
    p=[sin(R*j*TA)**2 for j in range(1,7)]
    print('P(R) for j=1..6',*p)
    print('3 opposite pairs, independent draws at those beat times',
          np.prod([u*(1-v)+(1-u)*v for u,v in zip(p[::2],p[1::2])]))
    print('3 opposite pairs and 5 consecutive switches, repeated site measurement',
          sin(R*TA)**6,sin(R*TA)**10)
    print('3 opposite pairs uniform independent draws',1/8)
