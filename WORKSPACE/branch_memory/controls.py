"""Time weighting of the previous two-ladder detector and record controls."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import solve_continuous_lyapunov
from junction import make,G

def distribution(j):
    # One matched leading photon has already left. Model two preparations
    # at the junction; do not assume a particular ancestry for the output.
    _,A,B=make(54)
    s=A[0]**3+B[0]**3
    a,b=A**3/s,B**3/s
    states=[(m,n) for m in range(len(a)+1) for n in range(len(b)+1) if m+n]
    idx={p:3+i for i,p in enumerate(states)}
    op=np.zeros((len(states)+3,)*2)
    op[:3,:3]=[[0,0,-2*j],[0,-1,2*j],[j,-j,-.5]]
    op[idx[1,0],1]=a[0]
    op[idx[0,1],1]=b[0]
    for (m,n),k in idx.items():
        if m<len(a):
            op[idx[m+1,n],k]=a[m]
            op[k,k]-=a[m]
        if n<len(b):
            op[idx[m,n+1],k]=b[n]
            op[k,k]-=b[n]
    assert np.linalg.norm(np.r_[1.,1.,0.,np.ones(len(idx))]@op)<1e-12
    init=np.zeros((len(idx)+3,2))
    init[0,0]=init[1,1]=1
    levels=np.r_[1,1,-1,[m+n+1 for m,n in states]]
    print('j, time, mean optical count D/F, chance optical count >=50 D/F')
    for T in (100,125,150,175,200,300,1200):
        end=expm_multiply(T*coo_matrix(op).tocsr(),init)
        assert np.max(abs(end[levels>=1].sum(axis=0)-1))<1e-10
        assert np.min(end[levels>=1])>-1e-11
        reached=end[levels>=50].sum(axis=0)
        print(j,T,*['%.8f'%x for x in np.r_[np.maximum(levels,0)@end,reached]])
    assert np.max(abs(end[-1]-1))<1e-9

def record(j):
    _,A,B=make(54)
    # Extra local excitation energies integrated until the first exit.
    # A holds E_A+E_B on D and E_A on F; B holds E_B on F.
    a,b=sum(A),sum(B)
    g=G(j)
    D=solve_continuous_lyapunov(g.conj().T,-np.diag([1.,0.]))
    F=solve_continuous_lyapunov(g.conj().T,-np.diag([0.,1.]))
    assert np.allclose(F,np.eye(2))
    assert np.allclose(D.diagonal(),[1+1/(4*j*j),1])
    print('j, integrated excess energies on A then B by input (times Gamma)',
          j,*((a+b)*D+a*F).diagonal().real,*(b*F).diagonal().real)

if __name__=='__main__':
    for j in (.1,.25,.5):
        distribution(j)
        record(j)
