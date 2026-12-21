"""One bright mode, two lossless external channels. H=0, V=1.
Order: recipient, photon. No postselection or measurement in the scattering.
"""
import numpy as np
from reflection import r,average,v


def gate(x,b=.5):
    bright=np.sqrt([b,0,0,1-b])
    return np.eye(4)+(r(x)-1)*np.outer(bright,bright)


def dwell(x,b=.5):
    # In receiver linewidth units, for |0,H> incident.
    return 4*b/(1+x*x)


def hit(k,b=.5):
    return average(lambda w:abs(gate(2*w/k,b)[3,0])**2)


def closed(k):
    s=k/2
    d=s*(s+.5)+v*v
    return 1-v*v/d,2*v*v*s*(2*s+.5)/d**2


def twice(k):
    return average(lambda w:abs(np.linalg.matrix_power(gate(2*w/k),2)[3,0])**2)


if __name__=='__main__':
    for b in (.1,.25,.5,.8):
        for x in np.linspace(-5,5,81):
            s=gate(x,b)
            assert np.allclose(s.conj().T@s,np.eye(4))
            assert np.allclose(s[:,2],np.eye(4)[:,2])
            assert np.isclose(abs(s[3,0])**2,(1-b)*dwell(x,b))
            assert np.allclose(gate(-x,b)@s,np.eye(4))
    print('kappa/Gamma  mark after one   after two H inputs   same output back   kappa*dwell before repeat')
    for k in (.05,.1,.25,.5,1,2,5,10,50):
        p=hit(k)
        d=average(lambda w:dwell(2*w/k))
        assert np.allclose([p,twice(k)],closed(k),rtol=0,atol=1e-10)
        assert abs(d-2*p)<1e-11
        print(f'{k:7g} {p:.9f} {1-(1-p)**2:.9f} {twice(k):.9f} {d:.9f}')
    print('kappa=Gamma. branching, mark, kappa*dwell, ratio')
    for b in (.1,.25,.5,.75,.9):
        d=average(lambda w:dwell(2*w,b))
        assert np.isclose(hit(1,b),(1-b)*d)
        print(f'{b:.2f} {hit(1,b):.8f} {d:.8f} {hit(1,b)/d:.3f}')
    assert np.allclose(gate(0)@gate(0),np.eye(4))
