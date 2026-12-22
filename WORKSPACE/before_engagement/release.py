"""A conservation check for holding A's return until a common date."""
from math import pi
from setup_pair import Q,TA,trial,stalled_trial,feed,times
from device import evolve_device
from window import before,fifth
from dataclasses import replace
from itertools import product
from collections import Counter

def hold(d,release):
    # Only the interval following the ninth sample differs from the solver.
    baseline=trial(d)
    a=[e for e in baseline['log'] if e[1]=='beat-A']
    p=evolve_device(d*pi/180,(1,4),13)[0]
    x=a[8][11]
    paid=x>=1
    x-=int(paid)
    # Both starts have a one-unit bank. While retained, the refund is
    # unavailable to both clocks, including A. No dispatch below one.
    def ledger(t):
        done=paid or t>=Q(70,11)
        released=done and t>=release
        left=Q(3,20)+Q(released,2)
        right=Q(17,20)
        bank=int(not done)
        reserve=Q(int(done)-int(released),2)
        record=2+Q(done,2)
        assert left+right+bank+reserve+record==4
        assert 0<left<right<1
        return left
    l4=ledger(Q(68,11))
    b4=before+l4/(1+l4)
    # A samples before its own payment at 10. An earlier refund becomes
    # available only after the sample if the release date is beat 10.
    for t in (10,11,12):
        left=ledger(Q(7*t,11)-Q(1,10**6))
        x+=p[t-1]*float(left/(1+left))+(1-p[t-1])*17/37
        if t==10 and not paid:
            assert x>=1
            x-=1
        elif t<12:
            assert x<1
    assert x>=1 and ledger(Q(77,10))==Q(13,20)
    # A fifth request funded at 7.7, with new reservation as before.
    assert Q(13,20)+2-1+Q(1,2)-1==Q(23,20)
    return float(b4),float(b4+fifth),round(x-1,9)

if __name__=='__main__':
    for t in (Q(63,11),Q(68,11),Q(69,11),Q(70,11)):
        z=[hold(d,t) for d in (81,82)]
        print('earliest release', t, 'B4, B5, A carry after A5',z)
        assert (z[0][1]<1<=z[1][1])==(t<=Q(68,11))
    for step in (.001,.005,.01):
        c=Counter()
        for a,b,j,k,s in product((-1,0,1),repeat=5):
            m=replace(feed,left=1.65+a*step,right=2.35+b*step,
                      tb=17/11+j*.004,k=2+k*.01,delay=.15+s*.001)
            yy=[stalled_trial(d,m) for d in (81,82)]
            c[tuple((round(times(y)[3]/TA),y['count'][1]) for y in yy)]+=1
        print('stock step',step,'(A4, B count) at 81 and 82 degrees',sorted(c.items()))
