"""Static and linearized consequences of a positive logarithmic conductance."""
import numpy as np
from scipy.optimize import root
from scipy.special import lambertw


def graph():
    L=np.eye(7)
    L[:6,6]=L[6,:6]=-1
    L[6,6]=12   # also six links to a maintained boundary
    return L


if __name__=='__main__':
    L=graph()
    inv=np.linalg.inv(L)
    assert np.allclose(inv[:6,:6],np.eye(6)+1/6)
    print('pinned L eigenvalues',np.linalg.eigvalsh(L))
    for scale in (1.e-6,.01,.1,1,5):
        a=scale*np.arange(1,8)/7
        def residual(u):
            return L@u-a*np.exp(-u)
        sol=root(residual,np.zeros(7),tol=1e-11)
        u=sol.x
        assert max(abs(residual(u)))<1.e-10 and min(u)>0
        low=np.linalg.eigvalsh(L+np.diag(a*np.exp(-u)))[0]
        print(f'load {scale:g} max U {max(u):.9g} minimum curvature {low:.9g}')
    print('one edge: load, fixed-draw free fraction, clock-weighted free fraction')
    for a in (.001,.1,1,10):
        u=lambertw(a).real
        assert np.isclose(u,a*np.exp(-u))
        print(a, np.exp(-a), np.exp(-u))
    # In the closed, no-sink case the log law smooths positive stock.
    rng=np.random.default_rng(17)
    for _ in range(100):
        F=np.exp(rng.normal(size=7))
        b=np.log(F[:6]/F[6])
        rate=np.r_[-b,b.sum()]
        assert np.isclose(rate.sum(),0)
        assert np.isclose(np.log(F)@rate,-b@b)
    # For one link, h1 < h2 yet the stock ratio can reverse the current.
    for p in (100,99.99,99.98):
        h2=1.e-4
        print(f'P1={p:g}, P2=100, h1=0 h2={h2}, J12/g={np.log(p/(100*(1-h2))):+.9g}')
    # Nonzero transient ambiguity: the static limit of a damped wave
    # and of diffusion can agree even though the responses differ.
    print('frequency, unit relaxation, damped oscillator, response magnitudes')
    for w in (0,.1,1,10):
        print(w,abs(1/(1+1j*w)),abs(1/(1-w*w+1j*w)))
