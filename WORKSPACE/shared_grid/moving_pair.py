"""Carry both clock modes. The endpoint projections are tests only."""
import numpy as np
from move import axial,diags,eigsh,LinearOperator

def prepare(R):
    H,(v0,v1),x,bx,c=axial(R)
    A=H+diags(v0)
    rng=np.random.default_rng(8)
    E,u=eigsh(LinearOperator(H.shape,matvec=lambda y:A@(A@y),dtype=float),
              k=2,which='SA',tol=1e-12,v0=rng.normal(size=len(x)))
    E=np.sqrt(E)
    u*=np.sign(u[c])
    target=u.reshape(2*R+2,-1,2)[::-1].reshape(-1,2)*(-1)**bx[:,None]
    assert np.linalg.norm(A@u-u*E)<1e-9
    assert np.linalg.norm((H+diags(v1))@target-target*E)<1e-9
    assert min(u[c])>.1 and E[1]<1.8
    print('R E1 E2, upper amplitudes at source',R,*np.round(np.r_[E,u[c]],8),flush=True)
    return A,v1-v0,u,target,E

def evolve(data,T,dt):
    A,dv,initial,target,E=data
    steps=round(T/dt)
    # Propagate each state separately. No projection during the trip.
    P=np.zeros((2,2),complex)
    for i in range(2):
        y=initial[:,i].astype(complex)
        for j in range(steps):
            s=(j+.5)/steps
            v=(s-np.sin(2*np.pi*s)/(2*np.pi))*dv
            term=y
            y=y.copy()
            for k in range(1,19):
                term=(-1j*dt/k)*(A@term+v*term)
                y+=term
        assert abs(np.linalg.norm(y)-1)<1e-8
        P[:,i]=target.T@y
    q=P@np.array([1.,1.])/np.sqrt(2)
    phase=np.angle(q[1]*q[0].conj()*np.exp(1j*(E[1]-E[0])*T))
    print(T,dt,*(f'{v:.8f}' for v in (abs(P[0,0])**2,abs(P[1,1])**2,
          np.linalg.norm(q)**2,2*abs(q[0]*q[1]),phase)),flush=True)

if __name__=='__main__':
    print('T dt | ground to ground, excited to excited, equal pair retained, relative beat amplitude, phase from stationary')
    for R in (9,12):
        d=prepare(R)
        for T in (8,32,128,512):
            evolve(d,T,.25)
        if R==9:
            evolve(d,32,.125)
