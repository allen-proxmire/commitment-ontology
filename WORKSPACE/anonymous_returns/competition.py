"""Timing witness, event-by-event interventions and sensitivity."""
from live import E,L,simulate,compare,payments,feed,B5
from dataclasses import replace
from itertools import product
from math import log
from collections import Counter

probe=replace(feed,feed=feed.feed+((8.3,1,1.),))
def packet(h):
    return next(r[0] for r in h if r[0]>=8.3 and r[1]=='arrive-L')

def trace(h):
    return [(r[0],r[1],r[2:4],r[4],r[6]) for r in h if r[0]>=8.2]

def at(h,time):
    return next(r for r in reversed(h) if r[0]<=time)

if __name__=='__main__':
    for mat in (0,L):
        for d in (81,82,171,172):
            h=simulate(d,6.,m=probe,end=8.6,maturity=mat)
            print('maturity, angle, B and C payments, L arrival',mat,d,payments(h,'B'),payments(h,'C'),packet(h))
            assert (packet(h)<8.5)==(mat==0 and d!=81)
            assert at(h,8.28)[4]==(5,1,1)
            if d<90 and not mat:
                print(trace(h))
    a,b=compare(6.,m=probe,end=8.6)
    u,v=at(a,8.28),at(b,8.28)
    assert u[2:5]==v[2:5] and u[7:]==v[7:]
    assert u[6]!=v[6]
    k=2.
    z=min(1,-1+k*(8.2-7.7)*log(1.15/.85))
    z=max(-1,z+k*(8.3-8.2)*log(.65/.85))
    exact=8.3+(z+1)/(k*log(1.85/.65))+.15
    assert abs(exact-packet(a))<1e-9 and packet(b)==8.45
    print('analytic late arrival',exact)
    for start in [2.,4.]:
        p=2. if start==2. else 1.
        y=compare(start,phase=0.,period=p,m=probe,end=8.6)
        print('zero initial progress, entry and period',start,p,
              [(payments(h,'C'),packet(h),h[-1][4]) for h in y])
        assert packet(y[0])!=packet(y[1])
    print('scan at B5, 100 slots in each of 3 equal adjacent intervals, 100 carries each')
    for side,mat in product((0,1),(0,L)):
        result=Counter()
        for j in range(-100,200):
            t=E+(j+.5)*(L-E)/100
            for i in range(100):
                phase=(i+.5)/100
                pair=compare(t,phase=phase,period=3.,side=side,maturity=mat,end=B5)
                bc=tuple(h[-1][4][1:] for h in pair)
                result[(j//100,bc[0]!=bc[1])]+=1
                if side==0:
                    early=phase+(13/33 if (not mat and t>=E) or t>=L else 3/23)>=1
                    late=phase+(13/33 if t>=L else 3/23)>=1
                    assert bc==((1,int(late)),(int(mat==0 and not early)+1,int(early)))
                else:
                    assert bc==((1,0),(2-int(bool(mat)),0))
        print('side, maturity, (interval, different B or C count): cases',side,round(mat,5),sorted(result.items()))
    print('common release test with a later refill on R')
    m=replace(feed,feed=feed.feed+((12.,1,1.),(12.,1,1.)))
    for tail in [None,81,82]:
        for d in (81,82):
            y=simulate(d,6.,phase=.4,maturity=L,m=m,end=18,tail=tail)
            print('tail from A11, angle, A7, final counts, sends after 12 inclusive',
                  tail,d,payments(y,'A')[6],y[-1][4],sum(r[1].startswith('send') and r[0]>=12 for r in y))
    # Same wave and hardware, independent initial carry shift.
    for initial in (0,.003,.005):
        y=simulate(81,6.,phase=.4,maturity=L,m=m,end=18,initial=initial)
        print('initial offset',initial,'A4 and A7, counts',payments(y,'A')[3],payments(y,'A')[6],y[-1][4])
    # Let C take priority over A's waiting fifth payment, after A's standing reservation.
    for order in [(0,1,2),(2,0,1)]:
        h=compare(6.,m=probe,end=8.6,order=order)
        print('tie order, arrival times',order,[packet(y) for y in h])
