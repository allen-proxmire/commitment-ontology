"""Use the committed controller, two-site Hamiltonian and continuous link."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'paid_echo'))
from readout import feed, rho, ket
from device import pair, D, U, S, TA
from meter import embed, to_site, operators, timing
from supply import run, times
import numpy as np
from fractions import Fraction as Q

def trial(d, m=feed):
    return next(pair(d,13,m))[-1]


def stalled_trial(d,m):
    """The parent adapter expects no stalled beat. Here A may wait on beat 13."""
    from device import evolve_device
    p,_=evolve_device(d*np.pi/180,(1,4),13)
    class Sample:
        def __init__(self):
            self.n=0
        def __le__(self,b):
            return max(p)<=b
        def __ge__(self,b):
            return min(p)>=b
        def __mul__(self,x):
            return x*p[self.n]
        def __rsub__(self,x):
            self.n+=1
            return x-p[self.n-1]
    adapter=Sample()
    y=run('L'*13,m,weight=adapter,detail=True)
    a=[e for e in y['log'] if e[1]=='beat-A']
    assert len(a)==adapter.n
    for i,e in enumerate(a):
        assert abs(e[0]-(i+1)*TA)<1e-9  # only terminal stalls here
        l,r=e[2:4]
        assert abs(y['samples'][i][1]-(p[i]*l/(1+l)+(1-p[i])*r/(1+r)))<1e-12
    return y
