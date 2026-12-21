"""One-link feasibility, comparing deterministic current, a one-hop mean,
and a commitment holding an additional quantum. No random sampling."""
from math import log
from fractions import Fraction as Q

def bounds(a,b):
    # Trial: A--B--C, A has free stock a, B has b, C stays supplied.
    # No holds. Only outcomes -1,0,+1 at unit conductance and step.
    # A's last link closes with a complete export if a=1. Otherwise its half stays.
    j=log(a/b)
    plus=a==1 or a>=1.5
    minus=b>=2
    # p_plus - p_minus = j. p_zero = 1 - 2*p_plus + j.
    lo=max(0.,j)
    hi=(1+j)/2
    if not plus: hi=min(hi,0.)
    if not minus: hi=min(hi,j)
    if hi<lo-1.e-13: return j,None
    for p in (lo,hi):
        q=p-j
        z=1-p-q
        assert min(p,q,z)>=-1.e-12
        assert abs(p-q-j)<1.e-12
        if q>1e-12: assert b-1>=1
        if p>1e-12: assert a==1 or a-1>=.5
    return j,(lo,hi) if a==1 else (0.,0.)

def main():
    print('A B mean outward, feasible minimum and maximum extinction probability')
    for a,b in [(1,1),(1,1.5),(1,2),(1,2.5),(1,3),(.98,4.45),(.5,1),(1.5,2),(2,2)]:
        j,out=bounds(a,b)
        print(a,b,round(j,9),[round(z,9) for z in out] if out else 'no admissible law')
    assert bounds(1,1)[1]==(0.,0.)
    assert abs(bounds(1,2)[1][1]-(1-log(2))/2)<1.e-14
    # Two distinct rules, identical P1 mean, different outcomes.
    for p in [0.,(1-log(2))/2]:
        q=p+log(2)
        print('A=1 B=2: outward, inward, idle',*[round(z,9) for z in (p,q,1-p-q)])
    # Prior last step. Evaluate outward deterministic transfer and availability
    # on the recorded balances, then the most favorable case with B at its floor.
    for a,b in [(.98,4.45),(.5,1),(1,1),(2,1)]:
        wanted=a-.015
        print('A B, deterministic need, positive part of P1',
              a,b,round(wanted,7),round(max(0,log(a/b)),7))
        assert max(0,log(a/b))<wanted
    # P3 and C3: one held quantum, released on completion. No simultaneous
    # draw from elsewhere. Compare cash endpoints, excluding the next engagement.
    delta=Q(1,100)
    for free in (Q(1,2),Q(1)):
        for local in (True,False):
            A=free+(1-delta)*local
            received=(1-delta)*(not local)
            assert A+received+delta==free+1 and A>=Q(1,2)
            print('free before, local release, A after, received elsewhere, added R',
                  float(free),local,float(A),float(received),float(delta))
    # A separate event: B takes a whole quantum from A on a retiring link.
    # B keeps one held quantum and releases its previous one, locally.
    # Before: A free 1, B free 2 plus 1 held. After: A 0, B free 2.99 plus 1 held.
    new_free=2+1-delta
    assert new_free+1+delta==4
    print('simultaneous B renewal with A as donor: B free and held, R; A free',
          float(new_free),1,float(delta),0)
    print('without borrowing feed, maximum transferable from A=1',.5)
if __name__=='__main__':
    main()
