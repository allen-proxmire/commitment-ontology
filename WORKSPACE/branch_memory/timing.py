"""Temporal output modes and independent controlled imperfections."""
from junction import G,amplitudes,make
import numpy as np
from scipy.linalg import solve_continuous_lyapunov,expm
from numpy.polynomial.legendre import leggauss

def time_modes(order=240):
    # Damping at the critical point. Integrate the two sides of the intensity crossing separately.
    x,w=leggauss(order)
    t=np.r_[x+1,2+35*(x+1)]
    dt=np.r_[w,35*w]
    a=amplitudes(t,.25)[:,1,:]*np.sqrt(dt[:,None])
    assert np.linalg.norm(a.conj().T@a-np.eye(2))<1e-9
    return t,a

def single(order):
    t,a=time_modes(order)
    e,A,B=make(54)
    w=A[0]**3+B[0]**3
    widths=np.array([A[1]**3+B[0]**3,A[0]**3+B[1]**3])/w
    branches=np.array([A[0]**3,B[0]**3])/w
    d=np.subtract.outer(t,t)
    # Carrier phases have been absorbed in a common unitary basis change.
    diff=a[:,0,None]*a[:,0].conj()-a[:,1,None]*a[:,1].conj()
    gains=[]
    for rate in widths:
        delta=diff.real*np.exp(-rate*abs(d)/2)
        gains.append(np.sum(abs(np.linalg.eigvalsh(delta)))/4)
    return .5+np.diag(abs(diff)).sum()/4,.5+branches@np.array(gains)

def escape(j,loss,detuning=0):
    g=G(j)-np.diag([loss/2+1j*detuning,0])
    def metric(q):
        return solve_continuous_lyapunov(g.conj().T,-np.diag(q))
    good,bad=metric([0.,1.]),metric([loss,0.])
    assert np.linalg.norm(good+bad-np.eye(2))<1e-12
    prob=good.diagonal().real
    # Condition on successful F radiation and omit bypass light.
    s=abs(good[0,1])/np.sqrt(np.prod(prob))
    return (prob[0],prob[1],s)

def feedback(j,phase,at):
    # A relative phase applied to D at a chosen delay after the common start.
    v=expm(G(j)*at)
    state=expm(G(j)*at)@np.diag([np.exp(1j*phase),1.])@v
    return abs(state[1,:])**2

if __name__=='__main__':
    for n in (80,160,320,480):
        z=single(n)
        print('nodes per interval, arrival only, coherent first photon after tracing later lines',n,*z)
        assert abs(z[0]-(.5+1/np.e))<1e-9 and z[0]<z[1]<1
        if n==480: assert abs(z[1]-prev)<1e-5
        prev=z[1]
    for j in (.1,.25,.5):
        for loss in (0.,.001,.01,.1):
            print('J, bypass, paired yield D/F, normalized output overlap',j,loss,*escape(j,loss))
    for j in (.1,.25,.5):
        for det in (0.,.25,1.):
            print('J, detuning, yield D/F and overlap at 1% bypass',j,det,*escape(j,.01,det))
    for phase in (0.,np.pi/2,np.pi):
        print('phase on D at 2, first emission density D/F at 4',phase,*feedback(.25,phase,2.))
