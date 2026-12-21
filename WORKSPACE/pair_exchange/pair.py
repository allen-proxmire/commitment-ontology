"""One spin block of the C6 bond in its neutral, antisymmetric sector."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'link_cycle'))
from motion import bond,D
from itertools import combinations
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

def build():
    H=bond()[0]
    w,V=np.linalg.eigh(H)
    ij=list(combinations(range(4),2))
    W=np.stack([(np.kron(V[:,i],V[:,j])-np.kron(V[:,j],V[:,i]))/np.sqrt(2)
                for i,j in ij],axis=1)
    assert np.allclose(W.conj().T@W,np.eye(6))
    def lift(O):return W.conj().T@(np.kron(O,np.eye(4))+np.kron(np.eye(4),O))@W
    K=lift(H)
    Q=lift(D/2)
    assert np.allclose(K,np.diag([w[i]+w[j] for i,j in ij]))
    assert np.allclose(Q@Q@Q,Q)
    # Fix relative phases. Sector indices 1,4 are occupied levels (0,2),(1,3).
    R=Q@Q
    W[:,4]*=-np.exp(-1j*np.angle(R[1,4]))
    K=lift(H);Q=lift(D/2);R=Q@Q
    idx=[1,4]
    assert np.allclose(Q[np.ix_(idx,idx)],0)
    assert np.allclose(R[np.ix_(idx,idx)],[[.5,-.5],[-.5,.5]])
    assert np.allclose(R[np.ix_(idx,[0,2,3,5])],0)
    assert np.allclose(K[np.ix_(idx,idx)],np.diag([-.5,.5]))
    assert np.max(abs(R.imag))<1e-12
    return np.diag([-np.sqrt(2),-.5,0.,0.,.5,np.sqrt(2)]),np.round(R.real,12),Q
K,R,Q=build()
ix=np.ix_([1,4],[1,4])
k=K[ix]; r=R[ix]
def expect(v,O):return np.vdot(v,O@v).real

def ops(L,g):
    H=K/L+g*L*R
    F=-K/L**2+g*R # positive inward
    e,V=np.linalg.eigh(H)
    assert e[1]>e[0]
    vacuum=expect(V[:,0],F)
    return H[ix],F[ix],e[0],vacuum

def static(g,phase=np.pi/2):
    H,F,E0,f0=ops(1.,g)
    v=np.array([1,np.exp(1j*phase)])/np.sqrt(2)
    a,U=np.linalg.eigh(H)
    c=U.conj().T@v
    h=U.conj().T@F@U
    avg=np.dot(abs(c)**2,h.diagonal())-f0
    amp=2*abs(c[0]*c[1]*h[0,1])
    return np.array([avg-amp,avg+amp,np.linalg.eigvalsh(F)[-1]-f0,expect(v,F)-f0])
def moving(g=2.,phase=-np.pi/2,mass=20.,timespan=6.,tight=False):
    def rhs(t,y):
        L,p=y[:2]
        v=y[2:4]+1j*y[4:]
        H,F,_,f0=ops(L,g)
        u=-1j*(H@v)
        return np.r_[p/mass,f0-expect(v,F),u.real,u.imag]
    v=np.array([1,np.exp(1j*phase)])/np.sqrt(2)
    sample=np.linspace(0,timespan,601)
    out=solve_ivp(rhs,[0,timespan],np.r_[1,0,v.real,v.imag],method='DOP853',t_eval=sample,
                  max_step=.03 if tight else .12,rtol=2e-12 if tight else 2e-10,atol=1.e-13)
    assert out.success
    rows=[]
    for t,y in zip(out.t,out.y.T):
        L,p=y[:2]; v=y[2:4]+1j*y[4:]
        H,F,E0,f0=ops(L,g)
        assert abs(expect(v,np.eye(2))-1)<1.e-8
        rows.append([t,L,p,expect(v,F)-f0,expect(v,r),p*p/(2*mass),expect(v,H)-E0])
    A=np.array(rows)
    assert np.ptp(A[:,5]+A[:,6])<1.e-8
    return A

def main():
    print('electric projector, all six antisymmetric states in lexicographic order')
    print(R)
    print('g, min/max inward force over time at quadrature phase, max over states, initial')
    for g in (0.,.01,2*np.pi/137,.1,.5,1.,1.5,2.,5.):
        print(g,*np.round(static(g),9))
        eps=1.e-5
        diff=(ops(1+eps,g)[2]-ops(1-eps,g)[2])/(2*eps)
        assert abs(diff-ops(1,g)[3])<1e-8
    print('first numerical sign thresholds in these brackets for best state and quarter-phase input',
          brentq(lambda g:static(g)[2],1,2),brentq(lambda g:static(g)[1],1,2))
    for g in (.1,2.):
        H,F,E0,f0=ops(1.,g)
        for phase in (0,np.pi/2,-np.pi/2,np.pi):
            v=np.array([1,np.exp(1j*phase)])/np.sqrt(2)
            u=np.zeros(6,dtype=complex); u[[1,4]]=v
            assert abs(expect(u,Q))<1e-13
            print('g, phase/pi, Q, Q^2, excess energy, inward force',
                  g,round(phase/np.pi,3),0,round(expect(u,R),7),round(expect(v,H)-E0,7),round(expect(v,F)-f0,7))
        # q^2 = .5(1-X). For initial Y=1, X(t)=sin(omega*t)/omega.
        omega=np.hypot(1,g); v=np.array([1,1j])/np.sqrt(2)
        for t in np.linspace(0,2*np.pi/omega,81):
            w=expm(-1j*t*H)@v
            assert abs(expect(w,r)-(.5-.5*np.sin(omega*t)/omega))<1.e-12
    print('dynamic g=2. phase/pi, min L, time at min, L at 6, peak kinetic, max energy spread, step refinement error')
    for phase in (np.pi/2,-np.pi/2,0.,np.pi):
        a=moving(phase=phase)
        b=moving(phase=phase,tight=True)
        err=np.max(abs(a-b))
        assert err<1.e-7
        print(phase/np.pi,*np.round([min(a[:,1]),a[a[:,1].argmin(),0],a[-1,1],max(a[:,5])],9),
              '%.3g'%np.ptp(a[:,5]+a[:,6]),'%.3g'%err)
    from scipy.optimize import minimize_scalar
    for g in (2*np.pi/137,2.):
        def branch(L):
            H,F,E0,f0=ops(L,g)
            return np.linalg.eigvalsh(H)[1]-E0
        res=minimize_scalar(branch,bounds=(.1,20),method='bounded',options={'xatol':1e-11})
        print('upper branch, g, numerical minimum L, energy, scaled gL^2',
              g,res.x,res.fun,g*res.x**2)
    for phase in (np.pi,-np.pi/2):
        a=moving(phase=phase,timespan=80)
        turns=np.flatnonzero(a[1:,2]*a[:-1,2]<0)
        print('80 time units, phase/pi, min/max sampled L, sampled reversals, energy spread',
              phase/np.pi,a[:,1].min(),a[:,1].max(),len(turns),np.ptp(a[:,5]+a[:,6]))
    print('fixed-area electric scaling and geometrically similar scaling at length 1, max inward force')
    for g in (.1,1.,2.,5.):
        H,F,e0,f0=ops(1,g)
        print(g,np.linalg.eigvalsh(F)[-1]-f0,e0-np.linalg.eigvalsh(H)[0])
if __name__=='__main__':main()
