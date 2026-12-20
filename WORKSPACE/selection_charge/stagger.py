"""Positive Hamiltonian control on even lattices, with external U(1) links."""
import numpy as np
from itertools import product

def lattice(n,m,random=True):
    # staggered phases eta_j and site parity
    x=np.indices((n,)*3).reshape(3,-1).T
    N=len(x)
    eps=(-1.)**x.sum(axis=1)
    link=np.random.default_rng(21).normal(size=(3,N)) if random else np.zeros((3,N))
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    beta=np.kron(Z,np.eye(2))
    naive=m*np.kron(np.eye(N),beta)
    stag=np.diag(eps*m).astype(complex)
    for j,a in enumerate((X,Y,Z)):
        u=np.zeros_like(stag)
        y=(x+np.eye(3,dtype=int)[j])%n
        u[np.arange(N),np.ravel_multi_index(y.T,(n,)*3)]=np.exp(1j*link[j])
        v=(u-u.conj().T)/(2j)
        stag+=((-1.)**x[:,:j].sum(axis=1))[:,None]*v
        naive=naive+np.kron(v,np.kron(X,a))
    return stag,naive,eps

def thermal(n,m,beta):
    # Translation by two sites commutes with the staggered walk.
    # n is the number of two-site cells along each direction.
    k=np.indices((n,)*3).reshape(3,-1).T
    p=(k+[.5,0,0])*np.pi/n
    e=np.sqrt(m*m+(np.sin(p)**2).sum(axis=1))
    y=np.exp(-beta*e)
    # Four particles and four holes of opposite charge and momentum per cell momentum.
    # Direct thermal convolution of normalized occupation probabilities.
    N=64
    weights=np.zeros((N,n))
    weights[0,0]=1
    for r,px in zip(y,k[:,0]):
        for sign in (1,-1):
            for _ in range(4):
                weights=(weights+r*np.roll(weights,(sign,sign*px),axis=(0,1)))/(1+r)
    assert weights.min()>=0 and abs(weights.sum()-1)<1e-12
    # Independent determinant evaluated at phase theta and cell translation l.
    # Remove half a momentum spacing per unit charge for the x boundary phase.
    theta=2*np.pi*np.arange(N)/N
    a=theta[:,None,None]+(2*np.pi/n)*np.arange(n)[None,:,None]*k[:,0]
    f=np.prod(((1+2*y*np.cos(a)+y*y)/(1+y)**2)**4,axis=-1)
    inv=np.fft.fft2(f)/f.size
    error=np.max(abs(inv-weights))
    assert error<1e-12
    print('cells',n,'sites per side',2*n,'log R(pi)',np.log(f[N//2,0]),
          'charge one',weights[1].sum(),'smallest q=1 translation bin',weights[1].min(),
          'maximum DFT error',error)

if __name__=='__main__':
    for rand,m in ((True,.0),(True,.17),(False,0.)):
        h,a,eps=lattice(4,m,rand)
        v=np.linalg.eigvalsh(h)
        diff=max(abs(np.repeat(v,4)-np.linalg.eigvalsh(a)))
        print('random',rand,'mass',m,'fourfold error',diff,'zero modes',sum(abs(v)<1e-10))
        assert diff<1e-12 and np.allclose(h,h.conj().T)
        if not rand:
            assert sum(abs(v)<1e-10)==8
        if m==0:
            assert np.max(abs((eps[:,None]+eps)*h))<1e-12
    for n in (3,5,7):
        thermal(n,.02,12.)
