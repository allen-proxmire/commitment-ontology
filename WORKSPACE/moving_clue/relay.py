"""One use per link. Stocks in quarters, progress in sixtieths."""
from dataclasses import dataclass
from fractions import Fraction as Q
from collections import Counter

@dataclass(frozen=True)
class State:
    progress:tuple
    count:tuple
    inputs:tuple
    donors:tuple
    tracks:tuple
    flights:tuple
    cost:tuple

def run(n,fast,periods=None,cut=None,force=None,fee=0,stop=0,delay=0):
    L=n-1
    m=periods or [32]*L
    x=[55 if fast else 53]+[0]*L
    c=[0]*n
    r=[6]+[3]*L
    d=[3]*L
    z=[0]*L
    air=[0]*L
    cost=[0]*L
    start=sum(r)+sum(d)+4*n+4*L
    for t in range(1,(stop or sum(m)+40+delay)+1):
        for j in range(L):
            r[j+1]+=air[j]
            air[j]=0
        for i in range(n):
            if x[i]<60:x[i]+=r[i]
            if x[i]>=60 and r[i]>=4:
                assert c[i]==0
                x[i]-=60
                r[i]-=4
                c[i]+=1
                if i<L:d[i]+=2
                # Last return sits in its own isolated tray, accounted below.
        for j in range(L):
            if j==cut or (j==0 and t<=delay):continue
            if d[j]>4 and r[j+1]==3:
                z[j]=(z[j]+1)%m[j]
                if z[j]==0 and d[j]>4+fee:
                    d[j]-=4+fee;cost[j]+=fee
                    air[j]=4
            if force and force[0]==t and force[1]==j:z[j]=force[2]
        assert min(d+r)>0
        total=sum(d)+sum(r)+sum(air)+2*c[-1]+sum(cost)+2*sum(c)+4*n+4*L
        assert total==start
        yield State(*map(tuple,[x,c,r,d,z,air,cost]))

def diff(a,b):
    return [(k,j,u,v) for k in a.__dict__ for j,(u,v)
            in enumerate(zip(getattr(a,k),getattr(b,k))) if u!=v]

def dates(n,fast,**opts):
    t0=[None]*n
    for t,r in enumerate(run(n,fast,**opts),1):
        for j,count in enumerate(r.count):
            if count and t0[j] is None:t0[j]=t
    return t0

def audit(n,m,fee=0):
    t=1
    starts=[t]
    cuts={}
    for j,p in enumerate(m):
        assert p>=32
        cuts[t+30]=j
        t+=p
        starts.append(t)
    matches=0
    for k,(a,b) in enumerate(zip(run(n,True,m,fee=fee),run(n,False,m,fee=fee)),1):
        if k in cuts:
            j=cuts[k]
            assert diff(a,b)==[('tracks',j,31,30)]
        if k==t+1:assert diff(a,b)==[('progress',n-1,3,0)]
        if k<t+21:assert a!=b
        if k>=t+21:assert a==b
        if a==b:matches+=1
        assert sum(a.count)==sum(v<=k for v in starts)
        assert sum(b.count)==sum(v+1<=k for v in starts)
    assert matches
    return t
def uncertainty(links):
    # Independent durations 31 or 33 would encode parity. Use adjacent
    # durations 32 or 33, equally likely, and only the final payment date.
    weights=Counter({0:1})
    assert links>0
    for _ in range(links):
        z=Counter()
        for k,v in weights.items():z[k]+=v;z[k+1]+=v
        weights=z
    chance=Q(sum(max(weights[j],weights[j-1]) for j in range(links+2)),2**(links+1))
    print('links, best timing-only success with independent one-beat jitter',links,round(float(chance),8))

if __name__=='__main__':
    n=8
    print('early, late renewal beats',dates(n,True),dates(n,False))
    for k,(a,b) in enumerate(zip(run(n,True),run(n,False)),1):
        if k in (1,2,30,31,32,33,34,63,95,127,159,191,223,225,226,245,246):
            print('beat, differences (zero based, early, late)',k,diff(a,b))
    print('final permanent renewal record, link units',sum(a.count)/2,len(a.tracks))
    for n in [2,8,32,128]:
        t=audit(n,[32]*(n-1))
        print('clocks, last renewals, complete match',n,t,t+1,t+21)
        uncertainty(n-1)
    n=8
    for j in range(n-1):
        k=31+32*j
        u,v=[dates(n,start,force=(k,j,z))[-1] for start,z in [(True,30),(False,31)]]
        assert (u,v)==(226,225)
        blocked=dates(n,True,cut=j)
        assert all(b is None for b in blocked[j+1:])
        print('link, reversed final dates, renewals with cut',j+1,u,v,sum(b is not None for b in blocked))
    for fee in [Q(1,8),Q(1,2),Q(7,8)]: # quarter units
        t=audit(n,[32,44,37,39,59,32,46],fee)
        print('nonuniform periods, fee in whole units, dates',str(fee/4),t,t+1)
    assert dates(n,True,fee=1)[-1] is None
    assert list(run(n,True,delay=2))[30:]==list(run(n,False,delay=2))[30:]
    print('no launch for fee 1/4; no clue if first two link samples are skipped')
