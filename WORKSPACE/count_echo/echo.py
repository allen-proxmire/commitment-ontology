"""Two symmetric rails, a broad source and a radiative ladder.
Time is in first linewidth units. Output time bins are retained in the dilation.
"""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

budget=.9573775377643681
coupling=2.e-8*np.sqrt(2)*.904  # common effective matrix element, both rails

def model(m):
    gaps=budget/m*np.linspace(1.2,.8,m)
    width=.05*gaps**3
    v=coupling/width[0]
    assert v<.25 and abs(gaps.sum()-budget)<1e-14
    return gaps,width[0],width/width[0],v

def overlap(gaps,d):
    mu,w=leggauss(64)
    return np.cos(np.outer(gaps*d,mu))@(w*3*(1+mu**2)/8)

def count(m,t,dt=0,opening=None):
    # Coordinates S, C, Im(rho_SC), p1,...,p_m. S,C have no escaped photon.
    gaps,width,gamma,v=model(m)
    if opening is not None:
        v=opening
    if not dt:
        L=np.zeros((m+3,m+3))
        L[:3,:3]=[[0,0,-2*v],[0,-1,2*v],[v,-v,-.5]]
        L[3,1]=1
        for j in range(1,m):
            L[2+j,2+j]=-gamma[j]
            L[3+j,2+j]=gamma[j]
        a=expm(L*t)[:,0]
    else:
        steps=round(t/dt)
        assert abs(steps*dt-t)<1e-8
        # Source rotation, followed by the emission isometry in a fresh bin.
        c,s=np.cos(v*dt),np.sin(v*dt)
        U=np.eye(m+3)
        U[:3,:3]=[[c*c,s*s,-2*c*s],[s*s,c*c,2*c*s],[c*s,-c*s,c*c-s*s]]
        B=np.eye(m+3)
        B[2,2]=np.exp(-dt/2)
        for j,g in enumerate(gamma):
            i=1 if j==0 else j+2
            B[i,i]=np.exp(-dt*g)
            B[j+3,i]=-np.expm1(-dt*g)
        a=np.linalg.matrix_power(B@U,steps)[:,0]
    p=np.r_[a[0]+a[1],a[3:]]
    assert np.min(p)>-1e-12 and abs(p.sum()-1)<1e-10
    return p

def visibility(p,s,limit=None):
    # Direction correction performed on retained photons. s_j is residual
    # overlap. A hypothetical rail selection deletes only reached coherences.
    weights=p*np.r_[1.,np.cumprod(s)]
    return weights[:limit].sum()

if __name__=='__main__':
    m=60
    N=50
    gaps,width,g,v=model(m)
    print('m, first width, coupling/width, two opening exponents',
          m,width,v,-.25+np.sqrt(.0625-v*v),-.25-np.sqrt(.0625-v*v))
    print('T in first lifetimes, mean count, Pr(reach 50), zero-error coherence, rail-selection coherence, joint-return after coarse projection')
    for t in (60,100,150,200,300,500,1000):
        p=count(m,t)
        f=p[N:].sum()
        s=np.ones(m)
        print(t,*['%.10g'%x for x in (p@np.arange(m+1),f,visibility(p,s),visibility(p,s,N),(1-f)**2+f*f/2)])
    target=count(m,150)
    for dt in (1.,.25,.0625,.015625,.00390625,.0009765625):
        test=count(m,150,dt)
        print('bin size, total variation distance from rate limit',dt,sum(abs(target-test))/2)
    assert sum(abs(target-test))/2<.001
    for d in (6,18,30):
        s=overlap(gaps,d)
        p=count(m,200)
        for loss in (0.,.01,.1,1.):
            residual=1-loss+loss*s
            print('d, uncorrected fraction, unitary and selection contrast at 200',
                  d,loss,visibility(p,residual),visibility(p,residual,N))
    print('fixed energy and matched radiation overlap, T=500+6 per squared scaled coupling')
    target=np.prod(overlap(model(50)[0],6))
    print('m, d, coupling/width, finished fraction, overlap, direction success, phase-corrected contrast without/with selection')
    for m in (25,40,49,50,51,60,75):
        gaps,width,_,v=model(m)
        d=brentq(lambda x:np.prod(overlap(gaps,x))-target,0,12)
        p=count(m,500+6/v**2)
        z=np.prod(overlap(gaps,d))
        assert abs(z-target)<1e-10 and p[-1]>.9999
        print(m,*['%.10g'%x for x in (d,v,p[-1],z,(1+np.sqrt(1-z*z))/2,visibility(p,np.ones(m)),visibility(p,np.ones(m),N))])
    print('fixed count 50, d, angular overlap, distinguishability, optimal arm success')
    for d in (3,6,18,30):
        z=np.prod(overlap(model(50)[0],d))
        print(d,z,np.sqrt(1-z*z),(1+np.sqrt(1-z*z))/2)
