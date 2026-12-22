"""Recheck previous pair using exact rational progress and ratio products."""
from fractions import Fraction as Q
from itertools import product
from math import log2
from collections import Counter
from decimal import Decimal,getcontext
getcontext().prec=45

def pair(start,N=128):
    # The previous link adds (1/2) log(F0/F1) to its score.
    # Store exp(2*score) as a rational product times exp(-2*net).
    x=[start,Q(1,8)]
    f=[Q(9,2),Q(3,2)]
    c=[0,0]
    fee=Q(1,8)
    airborne=-1
    net=cost=0
    ratio=Q(1)
    rows=[]
    for t in range(1,N+1):
        if airborne>=0:f[airborne]+=1
        airborne=-1
        for i in (0,1):
            if x[i]<1:x[i]+=f[i]/(5 if not i else 20)
            if x[i]>=1 and f[i]>=1:
                c[i]+=1
                x[i]-=1
                f[i]-=Q(1,2)
        ratio*=f[0]/f[1]
        z=(Decimal(ratio.numerator)/Decimal(ratio.denominator)).ln()/2-net
        assert abs(abs(z)-1)>Decimal('1e-8')
        u=int(z<0)
        if abs(z)>=1 and f[u]>1+fee:
            f[u]-=1+fee
            cost+=fee
            net+=1-2*u
            airborne=1-u
        assert sum(f)+int(airborne>=0)+cost+Q(sum(c),2)==6
        rows.append((t,tuple(f),tuple(c),airborne,x[0],x[1],z))
    return rows

def entropy(c):
    return -sum(v/c.total()*log2(v/c.total()) for v in c.values())
a,b=pair(Q(5,100)),pair(Q(88,100))
print("beat, right counts, right progress, same balances/counts/cargo")
for t in [3,7,8,9,19,26,27,30,31,128]:
    u,v=a[t-1],b[t-1]
    print(t,u[2][1],v[2][1],str(u[5]),str(v[5]),u[1:4]==v[1:4])
assert a[6][1:4]==b[6][1:4] and (a[6][5],b[6][5])==(Q(9,10),Q(17,20))
assert all(u[5]!=v[5] for u,v in zip(a[2:30],b[2:30]))
assert all(u[5]==v[5]==1 for u,v in zip(a[30:],b[30:]))
assert a[30][4]!=b[30][4] and a[30][6]!=b[30][6]
print("final left progress",str(a[-1][4]),str(b[-1][4]))
print("final link scores",*[round(float(v[-1][6]),8) for v in (a,b)])

# Passive local comparison through seven pre-renewal samples, with last
# stock matched. Start at zero. No claim about upstream preparation.
for future in [Q(3,2),Q(5,2)]:
    counts=Counter()
    dates=Counter()
    for history in product((Q(3,2),Q(5,2)),repeat=6):
        x=(sum(history)+Q(5,2))/20
        assert x<1
        counts[x]+=1
        dt=0
        while x<1:
            x+=future/20
            dt+=1
        dates[dt]+=1
    print("future",str(future),"progress multiplicities",[(str(k),counts[k]) for k in sorted(counts)])
    print("wait multiplicities",sorted(dates.items()),"bits from progress / wait",
          round(entropy(counts),8),round(entropy(dates),8))
    assert len(counts)==7 and counts[Q(29,40)]==20
# Same total but different order when a clock can wait while unfunded.
# Both start ready. One scarce and one ample check.
for seq in [(Q(3,4),Q(5,2)),(Q(5,2),Q(3,4))]:
    x=Q(1)
    for f in seq:
        if x<1:x+=f/20
        if x>=1 and f>=1:x-=1
    print("order",*[str(q) for q in seq],"final phase",str(x))
