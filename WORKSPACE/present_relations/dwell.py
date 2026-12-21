"""Energy-weighted light dwell at fixed phase. Two distinct timing assumptions."""
import numpy as np
from scipy.special import gammainc,gammaln
from scipy.integrate import quad


def success(m):
    # Shape m versus m+1. Unit scale after dividing by 2 delta hbar Q.
    tv=gammainc(m,m)-gammainc(m+1,m)
    assert np.isclose(tv,np.exp(m*np.log(m)-m-gammaln(m+1)))
    return (1+tv)/2


if __name__=='__main__':
    rng=np.random.default_rng(721)
    w=np.exp(rng.uniform(-2,2,size=50))
    print('Q, sum of draws in units of 2 delta hbar Q, single revisit, Q doubled at fixed Q calibration')
    for q in (1.,2*np.pi,100.,1000.):
        draws=w*(q/w)
        assert np.allclose(draws,q)
        # Integrate smooth exponential energy decay in units of t/Q.
        area=quad(lambda t: np.sum(w*np.exp(-w*t)),0,np.inf)[0]
        assert np.isclose(area,draws.sum()/q)
        print(f'{q:11.6f} {draws.sum()/q:.3f} {(draws.sum()+draws[0])/q:.3f} {2*draws.sum()/q:.3f}')
    print('adjacent counts, optimal single-read success for exponential residence model')
    for m in (1,5,27,49,50,100,1000):
        print(f'{m} vs {m+1}: {success(m):.8f}')
    print('relative per-line error for guaranteed 49 vs 50 separation must be below',1/99)
