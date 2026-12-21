"""Closed resonant two-mode frequency conversion in the complete E=74 sector."""
import numpy as np
from scipy.linalg import expm
from light import E, N

m = np.arange(E//2,E+1)
low, high = 2*m-E,E-m
edge = np.sqrt((low[:-1]+1)*(low[:-1]+2)*high[:-1])
H = np.diag(edge,1)+np.diag(edge,-1)
basis = np.eye(len(m))
x,y = [basis[:,k-E//2] for k in (N-1,N)]
inputs = np.stack([x,(x+1j*y)/np.sqrt(2),(x-1j*y)/np.sqrt(2)],axis=1)


def outputs(s):
    u = expm(-1j*s*H)
    z = u @ inputs
    assert np.allclose(u.conj().T @ z,inputs,atol=1e-12,rtol=0)
    assert np.allclose(np.sum(abs(z)**2,axis=0),1)
    assert np.allclose((low+2*high) @ abs(z)**2,E)
    assert np.allclose(np.diag(z.conj().T @ H @ z),0)
    return (m>=N) @ abs(z)**2, low @ abs(z)**2, high @ abs(z)**2


if __name__=='__main__':
    print('s=chi*t   each triplet in order: 49, plus i, minus i')
    print('          probability m>=50                mean energy in low line           mean energy in high line')
    for s in [0,.001,.002,.004,.006,.01,.02]:
        p,a,b=outputs(s)
        print(f'{s:.4f}',*(np.array2string(v,precision=6,floatmode="fixed") for v in (p,a,2*b)))
    # Bypass the converter. One correlated marker can distinguish two
    # orthogonal phase states but leaves an independent spatial qubit intact.
    memory=inputs[:,1:]
    assert np.allclose(memory.conj().T@memory,np.eye(2))
    for k in [0,1]:
        z=np.kron(np.ones(2)/np.sqrt(2),memory[:,k]).reshape(2,-1)
        assert np.allclose(z@z.conj().T,.5)
    assert np.allclose(memory.T@memory.conj()/2,np.eye(2)/2)
    print('Return, normalization, energy and independent vs correlated path checks passed.')


def sorted_light(s):
    from light import sectors
    u=expm(-1j*s*H)
    probs=abs(u)**2
    return np.array([sum(float(w)*(low @ probs[:,k-E//2]) for k,_,w in sectors()[i::2])
                     for i in (0,1)])


if __name__=='__main__':
    print('d=5 mixtures, sorted low-mode energies and signed difference')
    for s in (0,.01,.05,.1,.2,.3,.5,1):
        a,b=sorted_light(s)
        print(f'{s:4.2f} {a:.8f} {b:.8f} {a-b:+.8f}')
