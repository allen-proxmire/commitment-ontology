"""Large-domain estimates using separable Gaussian spinors on the original grid."""
import numpy as np
from scipy.linalg import block_diag,eigh
from scipy.special import roots_legendre,ive

def orth(S,tol=1e-10):
    w,U=eigh(S)
    keep=w>tol
    return U[:,keep]/np.sqrt(w[keep])

def forms(extent,widths,Q=160):
    # Build all 3-D matrix elements from one-dimensional sums.
    x=np.arange(-extent,extent+1,dtype=float)
    g=np.exp(-.5*(x/widths[:,None])**2)
    g/=np.linalg.norm(g,axis=1)[:,None]
    h=g*x
    h/=np.linalg.norm(h,axis=1)[:,None]
    A=g@g.T
    B=h@h.T
    def K(f):
        p=f[:,1:]@f[:,:-1].T
        return f@f.T-(p+p.T)/2
    J,L=K(g),K(h)
    S0=A**3
    S1=A*A*B
    T0=1.5*J*A*A
    T1=.5*(L*A*A+2*B*A*J)
    D=np.sqrt(3)*.5*(h[:,:-1]@g[:,1:].T-h[:,1:]@g[:,:-1].T)*A*A
    X=(g*x*x)@g.T
    Y=(h*x*x)@h.T
    R0=3*X*A*A
    R1=Y*A*A+2*B*A*X
    u,w=roots_legendre(Q)
    u=(1+u)/2
    v=u/(1-u)
    t=.5*v*v
    # Fold even products at positive n, avoid Bessel evaluations outside
    # the grid. Rescale the largest Bessel argument for stable tabulation.
    j=np.arange(extent+1)
    kernel=ive(j[:,None],t)
    assert np.isfinite(kernel).all()
    kernel[1:]*=2
    def heat(f):
        z=f[:,extent:]
        return (z[:,None,:]*z[None,:,:])@kernel
    a,b=heat(g),heat(h)
    measure=.25*w*u/(1-u)**3
    V0=4*np.pi*((a**3)@measure)
    V1=4*np.pi*((a*a*b)@measure)
    return S0,S1,T0,T1,D,V0,V1,R0,R1

def pair(a,refine):
    # Same physical reference lattice spacing for both masses and lapses.
    # Range of widths in sites. Enlarge cutoff and add radial functions.
    extent=round((24,32,56)[refine]/a)
    widths=np.geomspace(.28, (7,9,10)[refine]/a, (23,33,41)[refine])
    s,t,A,B,D,V,U,X,Y=forms(extent,widths,(128,192,224)[refine])
    Q=block_diag(orth(s),orth(t))
    R=Q.T@block_diag(X,Y)@Q
    result=[]
    for m in (1.2,1.8):
        readings=[]
        for N in (1.,.9):
            H=np.block([[m*s+N*(A-a*V),N*D.T],[N*D,-m*t-N*(B+a*U)]])
            E,u=eigh(Q.T@H@Q)
            ids=np.flatnonzero((E>0)&(E<m))
            assert len(ids)>=2
            E=E[ids[:2]]
            v=u[:,ids[0]]
            readings.append(np.array([N*(E[1]-E[0]),np.sqrt(v@R@v)/N]))
        result.append(readings[1]/readings[0])
    z,y=result
    return np.r_[z[0],y[0],z/y]

def limit(m,h=.1):
    return (1-h)*(1+.5*m)/(1+.5*m/(1-h))

if __name__=='__main__':
    print('a basis | A rate B rate A/B rate A/B length')
    for a in (.5,.35,.28,.2,.12,.08,.04,.02):
        for fine in range(3):
            val=pair(a,fine)
            print(a,('base','fine','wide')[fine],*np.round(val,9),flush=True)
    r=limit(1.2)/limit(1.8)
    print('kinetic limit',limit(1.2),limit(1.8),r,1/r)
    assert abs(val[2]-r)<.0001
    print('mass scale and limiting local shift in percent')
    for s in (1,.5,.1,.01,.001):
        print(s,100*(limit(1.2*s)/limit(1.8*s)-1))
