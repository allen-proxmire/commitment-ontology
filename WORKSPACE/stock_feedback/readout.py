"""Operator consistency for a prior classical record and a delayed probe."""
import numpy as np
from scipy.constants import c, hbar, G
from compare import run


def channel(rho,strength,shares):
    # Prior two-outcome instrument. Output = joint probability of prior mark
    # and later L / R. Retain also the unread prior density matrix.
    probs=[]
    unread=np.zeros_like(rho,dtype=complex)
    for j,sign in enumerate((1,-1)):
        M=np.diag(np.sqrt((1+sign*strength*np.array([1.,-1.]))/2))
        part=M@rho@M.T
        unread+=part
        p=shares[j]
        probs.append(part.trace().real*np.array([p,1-p]))
    return np.array(probs),unread


if __name__=='__main__':
    a=run('A',rate=1600)
    N=np.exp(-a.U[5])
    shares=[N/(1+N),1/(1+N)]
    zero,one=np.eye(2)
    comb=[(zero+one)/np.sqrt(2),(zero-one)/np.sqrt(2)]
    print('strength, prior visibility, later L for pure L, L for maximally mixed, decomposition error')
    for e in (0.,.25,.5,.9,1.):
        def test(v):
            return channel(np.outer(v,v.conj()),e,shares)
        p=test(zero)[0][:,0].sum()
        x=sum(test(v)[0] for v in (zero,one))/2
        y=sum(test(v)[0] for v in comb)/2
        vis=2*abs(test(comb[0])[1][0,1])
        assert np.allclose(x,y) and np.isclose(x.sum(),1)
        assert np.isclose(vis,np.sqrt(1-e**2))
        print(e,*(f'{t:.11g}' for t in (vis,p,x[:,0].sum(),np.max(abs(x-y)))))
    print('common clock factor tests, r=V/(hbar Gamma), rescaled weak rate / unscaled')
    for f in (1.,N,.5,.05):
        v,width=.01*f,f
        print(f,v/width,4*v*v/width/.0004)
        assert np.isclose(v/width,.01) and np.isclose(4*v*v/width,.0004*f)
    # Static unit comparison only. Give a single edge the entire light draw.
    lp=np.sqrt(G*hbar/c**3)
    omega=2*np.pi*c/780e-9
    for delta in (1,1e-4):
        ell=lp*np.sqrt(4*np.pi/delta)
        ratio=2*delta*omega*ell/c
        assert np.isclose(delta*c**3*ell**2/(4*np.pi*hbar),G,rtol=1e-10,atol=0.)
        print(f'delta={delta:g} single-link static log drop={ratio:.6g} carrier shift scale per s={omega*ratio:.6g}')
