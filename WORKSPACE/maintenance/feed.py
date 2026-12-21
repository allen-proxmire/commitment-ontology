"""Stocks in units of one quantum. Mean rates per reference tick, not integer trajectories."""
from math import log
from fractions import Fraction as Q
from scipy.integrate import quad
import numpy as np

def stress(n, leaf, floor):
    # y is total P sent per core site. Core edges cancel by symmetry.
    f = lambda y: (3.6-n*y, 2+leaf*y)
    current = lambda y: log(f(y)[0]/f(y)[1])
    y = (3.6-floor)/n
    assert current(y)>0
    t = quad(lambda u: 1/current(u),0,y,epsabs=1e-12)[0]
    a,b = f(y)
    assert abs(a/n+b/leaf-3.6/n-2/leaf)<1e-12
    # Compare no reserve, blocked export, and reallocation of a whole spoke to its leaf.
    # With the whole spoke paid by the leaf, the clique needs exactly 3 per place.
    print(n,leaf,floor,*np.round([t,b,current(y),a*b/25],7))
    # A second trial applies a one-unit throughput cap, then protects the chosen floor.
    rate = lambda u: min(current(u),np.prod(f(u))/25)
    limited = quad(lambda u: 1/rate(u),0,y,epsabs=1e-10)[0]
    assert limited>t
    print('  capped hit time and blocked rate at floor',*np.round([limited,rate(y)],7))
    return t

def cycles():
    # Uniform degree six. Each unordered relation renews once per successful meeting.
    # Debit 'loss' per completed exchange, divided equally between the two ends.
    # A regular site has 3 edge equivalents. With fixed N=1 the free stock equals P.
    loss=Q(1,100)
    p,r=Q(5),Q(0)
    for k in range(1,68):
        p -= 3*loss
        r += 3*loss
        assert p+r==5
        if k in (66,67):
            print('uniform paid rounds',k,float(p),float(r))
    assert p<3<=p+3*loss
    # dP/dt = -3*loss*(P/5)^2, compared with exact reciprocal return.
    t=Q(25,3)/loss*(Q(1,3)-Q(1,5))
    assert 1/(Q(1,5)+3*loss*t/25)==3
    print('mean time to feed floor',float(t))
    # At a fully stocked floor at A, debit one, refund it at B.
    p=np.array([3.,5.])
    moved=p+[-1,1]
    assert moved.sum()==p.sum() and moved[0]<3
    print('local budgets before and after remote refund',p,moved)
    # Which place made the record? Swapping identical tokens vs changing occupancy.
    r=np.array([1,0])
    print('A and B history counts',r,r[::-1],'equal totals',r.sum()==r[::-1].sum())

def test():
    print('Ncore Nleaf floor first hit leafF requested_J meeting_rate')
    for n,b in ((.98,.99),(.99,.98),(.72,.40)):
        assert stress(n,b,3.5)<stress(n,b,3.)
    # Equal stocks, different lapse, and equal free amounts on different degrees.
    print('clock example N=.8, P=5, d=6: F/P0, (F-3)/P0, (F-3)/(P0-3)')
    print(4/5,1/5,1/2)
    print('spurious current if the reserve is subtracted, equal F=4, degrees 6 and 2',
          round(log((4-3)/(4-1)),7))
    print('initial spoke requested J, one-net-quantum capacity',log(3.6/2),3.6*2/25)
    cycles()
if __name__=='__main__':
    test()
