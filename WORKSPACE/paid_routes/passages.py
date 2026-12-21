"""Actual serial histories on a single link. The clock counts trips."""
from math import comb,log2
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random
import numpy as np

S=12  # common trial capacity m <= S
def visit(a,b,word):
    # One proposed traveler is held out. The others change sides exactly once,
    # then retrace their steps in reverse order. Arrivals are marked unavailable.
    left,right=a,b
    p=F(1);rank=0;stock=[a,b];hold=[0,0]
    for s in word:
        assert stock[s]>0
        p*=F(stock[s],sum(stock))
        if s and stock[0]:rank+=comb(sum(stock)-1,stock[0]-1)
        stock[s]-=1;hold[1-s]+=1
        assert sum(stock)+sum(hold)==a+b
    assert stock==[0,0]
    for s in reversed(word):
        hold[1-s]-=1;stock[s]+=1
        assert min(hold)>=0
    assert stock==[left,right] and hold==[0,0]
    return p,rank

def bit_count(W,z):
    # Partition equally likely ranks into power-of-two groups, largest first.
    for k in range(W.bit_length()-1,-1,-1):
        if W & (1<<k):
            if z<(1<<k):return k,z
            z-=1<<k
    raise ValueError

def yield_bits(W,b):
    v=W**b
    return F(sum(k*(1<<k) for k in range(v.bit_length()) if v & (1<<k)),v*b)

def estimate(A,B,b):
    m=A+B-1
    assert m<=S
    x,y=[yield_bits(comb(m,j),b) for j in (A-1,A)]
    d=(x-y)/(2*S)
    accept=(x+y)/(2*S)
    # For a serial gate send the proposed unit. Undo it on a rejection.
    duration=2*m*b+2-accept
    # A separate pre-sized clock: add neutral sweeps of pairs, two-way
    # simultaneous exchange on rejection in the last slot.
    return np.array(list(map(float,[x-y,d,accept,duration,d/duration,d/(2*S*b+1)])))

def enumerate_small():
    for m in range(1,12):
        counts=Counter()
        for w in product((0,1),repeat=m):
            a=w.count(0);W=comb(m,a)
            p,rank=visit(a,m-a,w)
            assert p==F(1,W)
            k,z=bit_count(W,rank)
            counts[a,k,z]+=1
        assert set(counts.values())=={1}
        for a in range(m+1):
            assert F(sum(k for j,k,z in counts if j==a),comb(m,a))==yield_bits(comb(m,a),1)
    print('all forward and reverse schedules for m=1..11',2**12-2)
def simulate(A,B,blocks=30000):
    # Sample actual proposals including rejected crossings, resetting between
    # trials. The reserve is a separate operation wallet. Recycling is ideal.
    rng=Random(287421+A)
    m=A+B-1; net=0; hops=0; sq=0
    for _ in range(blocks):
        s=rng.randrange(2);l=A-(s==0);r=B-(s==1)
        word=[];a,b=l,r
        for i in range(m):
            j=int(rng.randrange(a+b)>=a);word.append(j);a-=1-j;b-=j
        p,z=visit(l,r,word)
        k,_=bit_count(p.denominator,z)
        ok=rng.randrange(S)<k
        # Candidate moves last, and is returned immediately on rejection.
        step=(1-2*s)*int(ok)
        assert min(A-step,B+step)>=1
        net+=step;sq+=step**2;hops+=2*m+2-int(ok)
    err=(sq/blocks-(net/blocks)**2)**.5/blocks**.5
    assert abs(net/blocks-estimate(A,B,1)[1])<6*err
    print('direct simulation',A,B,blocks,'net, actual hops, net per trial, SE, rate per hop',net,hops,net/blocks,err,net/hops)

def main():
    enumerate_small()
    for b in (1,4,16,64,256):
        print('blocks',b,'A B, scaled bits, net/trial, accept, mean serial trips, net/trip, padded net/slot')
        for a,c in [(2,1),(4,2),(8,4),(5,1),(3,3)]:
            row=estimate(a,c,b)
            print(a,c,*(f'{x:.9g}' for x in row))
            assert abs(row[0]-log2(a/c))<2/b
            if a==2*c:assert row[0]==1
    for a,b in ((2,1),(4,2),(8,4),(5,1)):simulate(a,b)
    a,b=estimate(8,4,1),estimate(4,2,1)
    print('8-4-2, separate reset gates, inflow minus outflow at middle per trip time',a[4]-b[4])
    assert a[1]==b[1] and a[4]<b[4]
    print('alternate one reset proposal per edge, net on each per trip time',a[1]/(a[3]+b[3]))
    print('8-2 direct control, scaled bits, net per trip',estimate(8,2,1)[[0,4]])
    print('common initial wallet 4 at .03 per crossing. serial guaranteed full trials, worst-case charge per trial, incl paid timer padding')
    for a,b in ((2,1),(4,2),(8,4),(5,1)):
        for n in (1,4,16):
            m=a+b-1
            print(a,b,n,400//(3*(2*m*n+2)),.03*(2*m*n+2),.03*(2*S*n+2))
    print('if there are no fresh/used labels: counts of length m walks from each start, permitting repeated units while nonnegative')
    for A,B in ((2,1),(4,2),(8,4),(5,1)):
        m=A+B-1
        def raw(a):
            legal=0
            for w in product((-1,1),repeat=m):
                j=a
                for s in w:
                    j+=s
                    if j<0 or j>m:break
                else:legal+=1
            return legal
        s,t=raw(A-1),raw(A)
        print(A,B,s,t,log2(s/t))
if __name__=='__main__':main()
