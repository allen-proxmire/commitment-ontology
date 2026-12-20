"""Charge-twist test for the unmodified spacetime overlap determinant."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def momenta(n,kind,alpha=1.,mass=.5):
    # antiperiodic x if alpha=1. Continuous time, periodic y,z.
    p=(np.indices((n,)*3).reshape(3,-1).T+np.array([alpha/2,0.,0.]))*2*np.pi/n
    s=np.linalg.norm(np.sin(p),axis=1)
    t=1-np.cos(p)
    b=np.sum(t/2 if kind=='C' else 2*t*t/9,axis=1)
    return s,b-mass


def logs(n,kind,beta,theta=np.pi,alpha=1.,mass=.5,nodes=96):
    s,w=momenta(n,kind,alpha,mass)
    x,wt=leggauss(nodes)
    # Average over y with density 2|w|/(pi*(w^2+y^2)).
    omega=np.hypot(s,w)
    def ell(e):
        z=np.exp(-beta*e)
        return np.log1p(-4*np.sin(theta/2)**2*z/(1+z)**2)
    heavy=np.hypot(omega[:,None],abs(w[:,None])*np.tan(np.pi/4*(1+x)))
    pieces=2*(w<0)*ell(np.where(w<0,s,1.))-ell(omega)+np.sign(w)*(ell(heavy)@(wt/2))
    pieces[abs(w)<1e-13]=0
    return pieces


def coefficients(n,kind,beta,N=128,**kwargs):
    angles=2*np.pi*np.arange(N)/N
    vals=np.exp([logs(n,kind,beta,t,**kwargs).sum() for t in angles])
    return np.fft.fft(vals).real/N


def lattice(n,kind,beta,nt,theta=np.pi,mass=.5):
    # Direct finite-time Wilson regulator determinant, no spectral reduction.
    s,w=momenta(n,kind,mass=mass)
    def terms(angle):
        k=(2*np.pi*(np.arange(nt)+.5)+angle)/nt
        m=w[:,None]+2*nt/beta*np.sin(k/2)**2
        d=s[:,None]**2+(nt/beta*np.sin(k))**2
        r=np.sqrt(m*m+d)
        return np.sum(2*np.log1p(m/r),axis=1)
    return np.sum(terms(theta)-terms(0.))


if __name__=='__main__':
    for k in 'CQ':
        print(k,'size beta log ratio at pi, partition Fourier coefficients q=0,1,2')
        for n,b in ((3,12),(5,12),(5,24),(5,32),(7,24)):
            row=logs(n,k,b)
            p=coefficients(n,k,b)
            print(n,b,'%.11g'%row.sum(),*['%.11g'%x for x in p[:3]],flush=True)
        # Positive control: two spin states for every free ordinary particle,
        # both signs of charge, no normalization by a charged determinant.
        s,w=momenta(5,k)
        e=np.hypot(s,w+.5)
        r=np.exp(-24*e)
        control=2*np.sum(np.log1p(-4*r/(1+r)**2))
        print(k,'ordinary trace log at pi',control)
        assert control<0
        # Same sign across an open interval of spatial boundary phases.
        for a in (.95,1.,1.05):
            v=logs(5,k,24,alpha=a).sum()
            print(k,'spatial phase / pi',a,'log at pi',v)
        beta=24
        for nt in (48,96,192,384,768,1536,3072,6144):
            print(k,'Nt',nt,'%.10g'%lattice(5,k,beta,nt))
        z=logs(5,k,beta).sum()
        assert z>0 and coefficients(5,k,beta)[1]<0
        assert abs(z-logs(5,k,beta,nodes=144).sum())<1e-12
        assert abs(z-lattice(5,k,beta,6144))<.05*z
