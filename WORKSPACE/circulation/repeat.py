"""Replenished three-clock model. Cycle detection on the internal state only."""
from typing import NamedTuple
from collections import Counter
from itertools import product
from visits import cases, test
class State(NamedTuple):
    a:int
    c:int
    b:int
    pool:int
    da:int
    dc:int
    phase:int

def start(a=107,c=107,b=2,p=0):return State(a,c,b,7,3,3,p)
def advance(x,g,t,q):
    if x>=q:return x
    return x+g*min(t,(q-x+g-1)//g)
def balance(s):
    # Stroboscopic state at release. 3 permanent held units and 3 carriers.
    return s.pool+s.da+s.dc+3+24
def step(s,m=3,early=0,legs=(32,33),q=114,block=True):
    x=list(s[:2]);z=s.b;pool=s.pool;donor=list(s[4:6])
    # First eligible source beat n+alpha. Offsets matter only for equal n.
    n,i=min((max(0,(q-1-x[i])//pool),int(i!=early)) for i in (0,1))
    i^=early
    x=[advance(v,pool,n,q) for v in x]
    for j in (early,1-early):
        x[j]=advance(x[j],pool,1,q)
        if j==i:
            assert x[j]>=q
            x[j]-=q;pool-=4;donor[j]+=2
            refill=int(donor[j]<5);donor[j]+=4*refill-4
    low=n+legs[i]
    z=advance(z,3,low,108)
    high=1
    while True:
        z=advance(z,7,1,108)
        if z>=108:break
        high+=1
    z-=108
    d=(-s.phase-low-(0 if block else high))%m
    T=low+high+d
    z=advance(z,3,d,108)
    x=[advance(v,pool,T-n-1,q) for v in x]
    pool+=2
    if pool<4:pool+=4;refill+=1
    u=State(*x,z,pool,*donor,0)
    assert balance(s)+4*refill==balance(u)+4
    return u,i,T,low,high,d,refill

def brute(s,m=3,early=0,legs=(32,33),q=114,block=True):
    x=list(s[:2]);z=s.b;pool=s.pool;donor=list(s[4:6]);phase=s.phase
    shipment=-1;B=3;held=rec=refill=0;low=high=wait=0
    for t in range(500):
        if t:
            if shipment==t:B+=4;shipment=-1
            if B==3 or not block:phase=(phase+1)%m
            if held:wait+=1
            elif B==7:high+=1
            else:low+=1
            if z<108:z+=B
            if z>=108 and B>=4:
                z-=108;B-=4;rec+=2;held+=2
            if held and phase==0:
                pool+=held;held=0
                if pool<4:refill+=1;pool+=4
                u=State(*x,z,pool,*donor,phase)
                assert balance(s)+4*refill==balance(u)+rec
                return u,winner,t,low,high,wait,refill
        for j in (early,1-early):
            if x[j]<q:x[j]+=pool
            if x[j]>=q and pool>=4:
                winner=j
                x[j]-=q;pool-=4;donor[j]+=2;rec+=2
                if donor[j]<5:refill+=1;donor[j]+=4
                donor[j]-=4;shipment=t+legs[j]+1
        assert balance(s)+4*refill==pool+sum(donor)+B+24+held+4*(shipment>=0)+rec
    raise AssertionError

def orbit(s,**kw):
    seen={};out=[]
    while s not in seen:
        seen[s]=len(out)
        r=step(s,**kw)
        out.append(r);s=r[0]
        assert len(out)<10000
    k=seen[s]
    return out[:k],out[k:]

def period(seq):
    return next(i for i in range(1,len(seq)+1) if len(seq)%i==0 and seq[:i]*(len(seq)//i)==seq)

if __name__=='__main__':
    import random
    rng=random.Random(304)
    for _ in range(20000):
        m=rng.randrange(1,36)
        q=rng.choice([108,112,114,120,130])
        s=State(rng.randrange(q+7),rng.randrange(q+7),rng.randrange(108),rng.choice([5,7]),
                rng.choice([1,3]),rng.choice([1,3]),rng.randrange(m))
        opts=(m,rng.randrange(2),(rng.randrange(31,36),rng.randrange(31,36)),q,rng.randrange(2))
        assert step(s,*opts)==brute(s,*opts)
    print('independent beat-by-beat checks',20000)
    for i,j,k in cases:
        legs=(32+j,33+k) if i==0 else (32+k,33+j)
        r=step(start(),3,i,legs)
        t=step(r[0],3,i,legs)
        assert (r[1],t[1])==(i,1-i)
        assert r[5]==test(3)[4*i+2*j+k][-1]
        # Compare progress at payment, before the next return moves.
        assert t[0].b-3*t[5]==test(3)[4*i+2*j+k][2]
    for m in [1,2,3,4,6,11,33]:
        pre,cyc=orbit(start(),m=m)
        word=''.join('AC'[v[1]] for v in cyc)
        print('m, transient, internal period, winner period, winner sequence prefix, mean duration',
              m,len(pre),len(cyc),period(word),word[:32],sum(t[2] for t in cyc)/len(cyc))
        assert sum(r[-1] for r in cyc)==len(cyc)
    s=start();charge=0;dates=0
    for n in range(4096):
        t=brute(s)
        assert t==step(s)
        s=t[0];charge+=t[-1];dates+=t[2]
    print('4096 rounds, elapsed beats, reserve draws, units in record, terminal state',dates,charge,n+1,s)
