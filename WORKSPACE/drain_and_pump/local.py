"""Replace the outside time coordinate by the right-hand meter's own progress."""
from pump import Clock,simulate,pulse,g
from math import isclose
def crossing(a,p):
    rows=simulate(2.24,(Clock(0,a,2.,.4),))
    for r,s in zip(rows,rows[1:]):
        if r[8]<=p<s[8]:
            t=r[0]+(p-r[8])/g(r[3])
            assert r[0]<=t<s[0]+1e-12
            return t,r[3]
    raise ValueError('outside the comparison')
def bounds(a):
    t,u=pulse(a)
    return t*g(1),t*g(1)+(u-t)*g(2)
if __name__=='__main__':
    for a in (.25,.75):
        lo,hi=bounds(a)
        print('drain date, local progress when pulse begins and ends',a,round(lo,9),round(hi,9))
        for p in (.60,.75,.90,.98,1.):
            t,f=crossing(a,p)
            assert (lo<=p<hi)==(f==2.)
            print('local progress, outside time, free supply, total progress of matched reference',
                  p,round(t,9),f,round(t*g(1)+(g(2)-g(1))*min(max(0.,t-pulse(a)[0]),.425),9))
            assert isclose(p,t*g(1)+(g(2)-g(1))*min(max(0.,t-pulse(a)[0]),.425))
    e,l=bounds(.25),bounds(.75)
    assert l[0]<.75<e[0]<.90<l[1]<.98<1<e[1]
    for p in (.75,.98):
        print('equal-rate pair at',p,'relative reading 0,0; high-supply marker',
              *[int(crossing(a,p)[1]>1) for a in (.25,.75)])
