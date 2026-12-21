"""Reabsorb the outgoing field of a two-state junction using every time bin."""
import numpy as np
from scipy.linalg import expm
from junction import G,make

def check(j,T,dt):
    n=round(T/dt)
    _,a,b=make(54)
    p=a[0]**3/(a[0]**3+b[0]**3)
    # In the single-exit sector an occupied radiation bin includes its
    # matching post-emission matter state. Later transitions must be undone first.
    c,s=np.exp(-dt/2),np.sqrt(-np.expm1(-dt))
    X=np.array([[0.,1.],[1.,0.]])
    v=expm(-1j*j*X*dt/2)
    w=np.eye(4,dtype=complex)
    w[:2,:2]=v
    u=np.array([np.sqrt(p),np.sqrt(1-p)])
    L=np.eye(4,dtype=complex)
    L[1,1]=c
    L[1,2:]=-s*u
    L[2:,1]=s*u
    L[2:,2:]+=(c-1)*np.outer(u,u)
    gate=w@L@w
    assert np.linalg.norm(gate.conj().T@gate-np.eye(4))<1e-13
    def forward():
        z=np.zeros((2+2*n,2),complex)
        z[:2]=np.eye(2)
        for i in range(n):
            k=[0,1,2*i+2,2*i+3]
            z[k]=gate@z[k]
        return z
    def inverse(z):
        z=z.copy()
        for i in reversed(range(n)):
            k=[0,1,2*i+2,2*i+3]
            z[k]=gate.conj().T@z[k]
        return z
    z=forward()
    assert np.linalg.norm(z.conj().T@z-np.eye(2))<1e-10
    a=z[:2]
    left=np.sum(abs(a)**2,axis=0)
    assert np.max(left)<1e-10
    gen=np.linalg.norm(a-expm(G(j)*T))
    full=inverse(z)
    err=np.linalg.norm(full[:2]-np.eye(2))+np.linalg.norm(full[2:])
    stripped=z.copy()
    stripped[2:]=0
    lost=inverse(stripped)
    wrong=inverse(z*np.r_[1.,1.,np.tile([1.,-1.],n)][:,None])
    assert err<1e-10 and np.linalg.norm(lost[:2])<1e-9
    print('j, steps, no exit max, endpoint error, inverse error, wrong-phase return D/F',
          j,n,max(left),gen,err,*abs(wrong.diagonal())**2)

if __name__=='__main__':
    check(.25,100.,.02)
    check(.5,100.,.02)
