"""Whole local shipments. Deterministic score variant and finite comparisons."""
from math import log
from itertools import product
from fractions import Fraction as Q

def cube(d,L,beats,limit=True):
    n=L**d
    center=n//2
    edges=[(i,i+s) for i in range(n) for s in [L**r for r in range(d)] if i//s%L<L-1]
    # Store stocks in halves. Deliveries written at end of round are
    # available only at next beat. No second hop consumes them this beat.
    a=[7]*n
    progress=0.
    counts=wait=0
    z=[0.]*len(edges)
    volume=0
    peak=max(a)
    for t in range(1,beats+1):
        if progress<1-1e-10: progress+=a[center]/(2+a[center])
        if progress>=1-1e-10:
            if a[center]>=2:
                counts+=1
                progress-=1
                a[center]-=1
            else: wait+=1
        logs=[log(x/2) for x in a]
        pending=[]
        for j,(u,v) in enumerate(edges):
            z[j]+=.25*(logs[u]-logs[v])
            if abs(z[j])<1-1e-12: continue
            if z[j]<0: u,v=v,u
            if limit and a[u]<=a[v]: continue
            pending.append((-abs(z[j]),j,u,v))
        busy=set()
        flights=[]
        for _,j,u,v in sorted(pending):
            if a[u]<=2 or (limit and (u in busy or v in busy)):continue
            busy.update([u,v])
            a[u]-=2
            flights.append(v)
            z[j]+=1 if z[j]<0 else -1
        for v in flights:a[v]+=2
        volume+=len(flights)
        peak=max(peak,max(a))
        assert min(a)>=1 and sum(a)+counts==7*n
        if counts==6*n: break
    print("d,side,limited,beats,renewals,waits,hops,peak",d,L,limit,t,counts,wait,volume,peak/2)
    return counts

def checks():
    # Once the clock stops at 1/2, all other balances are half-integers
    # with an odd numerator. Verify the positive-deficit inequality.
    cases=0
    for u,v in product(range(1,42,2),repeat=2):
        if u>v:
            short=lambda x:max(0,7-x)
            assert short(u-2)+short(v+2)<=short(u)+short(v)
            cases+=1
    print("deficit comparisons",cases)
    # Consequences of a full or empty centre at the start of a transport
    # round. The interval argument in METHODS covers arbitrary progress.
    for mode,b in [('linear',3),('curved',4)]:
        outcomes=set()
        for f,x in product([Q(1,2),Q(3,2)],(Q(i,120) for i in range(241))):
            pre=f
            paid=0
            for _ in range(b):
                if x<1:x+=f/Q(3,2) if mode=='linear' else f/(1+f)
                if x>=1 and f>=1:
                    paid+=1
                    x-=1
                    f-=Q(1,2)
            assert f==Q(1,2) and paid==(2 if pre>1 else 0)
            outcomes.add((float(pre),paid))
        print("block,beats,(start,paid)",mode,b,sorted(outcomes))
    # Two simultaneous deliveries to a common short neighbour would
    # create an extra short site. The matching proof cannot use that case.
    for before,after in [([3.5,2.5,3.5],[2.5,4.5,2.5])]:
        print("unrestricted deficits before/after",*[sum(max(0,3.5-v) for v in a) for a in (before,after)])
    for limited in [False,True]:
        for d,L in [(1,125),(2,11),(3,5)]:
            count=cube(d,L,600,limited)
            if not limited:assert count=={1:134,2:378,3:403}[d]
    for d,L in [(1,9),(2,5),(3,5)]:
        assert cube(d,L,12000)==6*L**d

if __name__=='__main__':checks()
