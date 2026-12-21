"""Resonant junction. Units hbar=1. D=(d,0), F=(a,b)."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov
from scipy.integrate import quad_vec
from scipy.optimize import minimize_scalar
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'relational_reversal'))
from fork import make,coupling

def G(j):
    return np.array([[0,-1j*j],[-1j*j,-.5]])

def amplitudes(t,j):
    t=np.asarray(t)
    z=np.sqrt(.0625-j*j+0j)
    # valid on both sides of critical damping, including the double root
    if abs(z)==0:
        c,b=np.exp(-t/4),t*np.exp(-t/4)
    else:
        plus=np.exp((-.25+z)*t)
        minus=np.exp((-.25-z)*t)
        c,b=(plus+minus)/2,(plus-minus)/(2*z)
    return c[...,None,None]*np.eye(2)+b[...,None,None]*(G(j)+np.eye(2)/4)

def local():
    e,a,b=make(54)
    A,B=sum(a),sum(b)
    # Bare A levels 0,a,d,p. B levels 0,b. Photon head is a separate line.
    H0=np.kron(np.diag([0,A,A+B,A+B+e]),np.eye(2))+np.kron(np.eye(4),np.diag([0,B]))
    Aop=np.zeros((4,4)); Aop[1,2]=1
    Bop=np.array([[0.,0.],[1.,0.]])
    K=np.kron(Aop,Bop)
    J=K+K.T
    D,F=4,3
    assert J[D,F]==1 and np.allclose(J@H0,H0@J)
    # One-site operators alone cannot change both subsystems at once.
    assert np.kron(np.ones((4,4)),np.eye(2))[D,F]==0
    assert np.kron(np.eye(4),np.ones((2,2)))[D,F]==0
    head=.05*e**3
    wa,wb=.05*a[0]**3,.05*b[0]**3
    print('E head, A, B, total',e,A,B,e+A+B)
    print('V/head width, A and B widths, first-A fraction',coupling/head,wa,wb,wa/(wa+wb))
    print('reverse gate from F at fixed delay 1/Gamma with no prior photon')
    for j in (.1,.25,.5,1.):
        m=amplitudes(1.,j)
        print(j,abs(m[0,1])**2)
    return wa/(wa+wb)

def evaluate(j):
    g=G(j)
    for t in (.2,2.,7.):
        assert np.linalg.norm(amplitudes(t,j)-expm(t*g))<1e-12
    def integrand(t):
        m=amplitudes(t,j)
        f=m[1]
        pi=abs(f)**2
        return np.r_[np.outer(f.conj(),f).ravel(),t*pi,abs(pi[0]-pi[1]),abs(m[0,1])**2]
    end=1200 if j<=.1 else 160
    out,err=quad_vec(integrand,0.,end,epsabs=1e-10,epsrel=1e-10,limit=3000)
    gram=out[:4].reshape(2,2)
    assert np.max(abs(gram-np.eye(2)))<1e-8
    mean=solve_continuous_lyapunov(g.conj().T,-np.eye(2))
    assert np.max(abs(out[4:6]-mean.diagonal()))<1e-7
    assert np.allclose(out[4:6],[2+1/(4*j*j),2])
    assert abs(out[7]-1)<1e-8
    first=np.pi/np.sqrt(j*j-.0625) if j>.25 else 12
    peak=minimize_scalar(lambda t:-abs(amplitudes(t,j)[0,1])**2,bounds=(0,first),method='bounded')
    print('j, reverse peak, time, means D/F, arrival-only success, Gram error')
    print(j,-peak.fun,peak.x,*out[4:6].real,.5+out[6].real/4,np.max(abs(gram-np.eye(2))))
    # D +/- F have equal bare populations, but different exchange energies.
    M=amplitudes(np.linspace(0,50,2001),j)
    x=np.array([[1,1],[1,-1]])/np.sqrt(2)
    q=abs(M@x)**2
    assert np.max(abs(q[:,:,0]-q[:,:,1]))<1e-13

if __name__=='__main__':
    local()
    for j in (.1,.25,.5,1.):
        evaluate(j)
