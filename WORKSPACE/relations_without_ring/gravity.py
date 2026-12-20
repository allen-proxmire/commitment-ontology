"""Weak static varying fields. Coherent scattering and conserved sources."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import bmat,eye,kron,diags
from scipy.sparse.linalg import eigsh
from scipy.special import roots_hermite
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'wall_comparison'))
from walls import ring,light,lift
from fields import massive


def grating(kind,n,L=8,m=.04,site=True,wrong=False):
    # A real representation after a constant relative spin phase.
    a,f,w,contact=massive(L,kind,m,site)
    p=2*np.pi/n
    b=lift(1-np.cos(p),kind)
    val,u=light(a+b*f,w)
    e=np.hypot(np.sin(p),val)
    j=a-contact if wrong else np.zeros_like(a)
    target=u@(a+2*b*f+j)@u
    sh=diags([np.ones(n-1),1.],[1,1-n],shape=(n,n))
    d=(sh-sh.T)/2
    t=eye(n)-(sh+sh.T)/2
    bw=t/2 if kind=='C' else (2/9)*t@t
    profile=np.cos(2*p*np.arange(n))
    def observed(eps):
        phi=diags(eps*profile)
        speed=eye(n)+2*phi
        kin=kron((speed@d+d@speed)/2,eye(2*L))
        mass=(kron(eye(n)+phi,a)+kron(phi,j)+
              kron((speed@bw+bw@speed)/2,f))
        h=bmat([[mass,kin],[kin.T,-mass]],format='csc')
        vals=eigsh(h,k=2,sigma=e,return_eigenvectors=False,
                   tol=1e-12,v0=np.random.default_rng(901).normal(size=h.shape[0]))
        return np.ptp(vals)/eps
    exact=(4*observed(.0002)-observed(.0004))/3
    assert abs(exact-abs(target))<2e-8
    print(kind,n,site,wrong,'%.7g %.9f %.9f %.9f'%(
        p,target/m,exact/m,1+w@j@w/m))


def body():
    # A family of stationary stress tensors. Unit mass, unit width.
    # rho=normalized exp(-r^2/2), f=normalized exp(-r^2).
    # Tij=a eps_i,k,z eps_j,l,z d_k d_l f. Stress only in the x,y plane.
    a=.04
    x,w=roots_hermite(36)
    def average(fun):
        return np.einsum('i,j,k,ijk',w,w,w,
                         fun(x[:,None,None],x[None,:,None],x[None,None,:]))/np.pi**1.5
    def response(shape):
        def rest(x,y,z):
            return shape(np.sqrt(2)*x,np.sqrt(2)*y,np.sqrt(2)*z)
        def stress(x,y,z):
            return a*(4*(x*x+y*y)-4)*shape(x,y,z)
        return average(rest),average(stress)
    for q in (0.,.05,.1,.2,.4,.8,1.6):
        e,s=response(lambda x,y,z:np.cos(q*x)+0*z)
        assert abs(e-np.exp(-q*q/2))+abs(s+a*q*q*np.exp(-q*q/4))<2e-12
        print('cosine',q,'energy %.9f stress % .9f total %.9f'%(e,s,e+s))
    for name,fn,expected in [('linear',lambda x,y,z:x+0*z,0.),
                             ('saddle',lambda x,y,z:x*x-z*z,2*a)]:
        e,s=response(fn)
        print(name,'energy %.9f stress % .9f'%(e,s))
        assert abs(e)+abs(s-expected)<1.e-12
    # Largest stress eigenvalue magnitude divided by rho is bounded by
    # a*2^(3/2) max_{u>=0} (2+4u)exp(-u/2), u=r^2.
    bound=a*2**1.5*8*np.exp(-.75)
    print('max stress/energy upper bound',bound)
    assert bound<1


if __name__=='__main__':
    print('kind n contact scale_ring p predicted/m measured/m long-wave limit')
    for kind in 'CQ':
        for n in (32,64,128,256,512):
            for wrong in (False,True):
                grating(kind,n,wrong=wrong)
        grating(kind,128,site=False)
    body()
