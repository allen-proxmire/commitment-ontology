"""One open C6 bond with bulk onsite terms. Positive modes above a fixed sea."""
import numpy as np
from math import hypot,pi,log
from scipy.linalg import expm

I=np.eye(2); X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.]); D=np.kron(Z,I); S=np.kron(X,Z)

def bond(m=0.,r=.5):
    B=-(r*Z+1j*X)/2
    H=np.block([[(m+r)*Z,B],[B.conj().T,(m+r)*Z]])
    assert np.allclose(S@H,H@S)
    E,U=np.linalg.eigh(H)
    U=U[:,2:]
    U[:,1]*=np.exp(-1j*np.angle(np.vdot(U[:,0],D@U[:,1])))
    A=hypot(m+r,.5)
    d=(m+r)/A
    assert np.allclose(E[2:],[A-r/2,A+r/2])
    assert np.allclose(U.conj().T@D@U,d*X)
    assert np.allclose(U.conj().T@S@U,Z)
    return H,U,E[2:],d

def check():
    print('m r E_low E_high contrast, peak probability current, period')
    for m,r in [(0,.5),(.25,.5),(1,.5),(0,1)]:
        H,U,E,d=bond(m,r)
        print(m,r,*np.round([*E,d,d*r/2,2*pi/r],10))
    H,U,E,d=bond()
    psi=U@np.ones(2)/np.sqrt(2)
    J=-.5j*(H@D-D@H)
    print('phase fraction, P_left, P_right, current to right, proxy P1 for (1+P_left,1+P_right), L/L0, conditional work')
    for k in range(9):
        phi=pi*k/4
        state=expm(-1j*H*phi/.5)@psi
        def mean(O):return np.vdot(state,O@state).real
        z=mean(D); j=mean(J)
        a=(1+z)/2; b=1-a
        R=log((1+a)/(1+b))
        assert abs(z-d*np.cos(phi))<1e-12 and abs(j-.25*d*np.sin(phi))<1e-12
        assert abs(mean(H)-E.mean())<1.e-12
        print(k/8,*np.round([a,b,j,R,1/(1-(z/3)**2),R*R/2],10))
    # Symmetric linear force operator on this bond. Check on a spanning set.
    terms=[]
    for a in (I,X,Z,np.array([[0,-1j],[1j,0]])):
        for b in (I,X,Z,np.array([[0,-1j],[1j,0]])):
            O=np.kron(a,b); O=(O+S@O@S)/2
            terms.append(O.flatten())
            assert abs(np.vdot(U[:,0],O@U[:,1]))<1.e-13
    print('dimension of tested even operator space',np.linalg.matrix_rank(terms))
    # Current averaged conditionally on the imbalance is zero for uniform phase.
    theta=2*pi*np.arange(2048)/2048
    z=d*np.cos(theta); j=.25*d*np.sin(theta)
    Jp=np.log((3+z)/(3-z))
    assert np.max(abs(j[1:]+j[:0:-1]))<1.e-12
    print('mean z times current, mean z times proxy P1',round(np.mean(z*j),12),np.mean(z*Jp))
    # Even two-copy signal. Only an added joint term responds to the phase.
    v=np.kron(psi,psi); B=np.kron(D,D)
    G=np.kron(H,np.eye(4))+np.kron(np.eye(4),H)
    vals=[]
    for t in (0,pi,2*pi):
        w=expm(-1j*t*G)@v
        vals.append(np.vdot(w,B@w).real)
    assert np.allclose(vals,[.5,0,.5])
    print('extra two-copy product at times 0, pi, 2pi',np.round(vals,9))
    print('whole-hop control 2-1 -> 1-2, rate and mean wait',log(2),1/log(2))

if __name__=='__main__':check()
